"""单语链接守卫 check-locale-links.py 的单元测试。

本仓库是简体中文单语衍生版：脚本从上游的「把镜像链接改指向同语系镜像」
改写为「禁止残留 *.en.md / *.zh-Hans.md 链接与三语切换器」，并支持 --apply 修复。
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def _load():
    spec = importlib.util.spec_from_file_location(
        "check_locale_links", Path(__file__).with_name("check-locale-links.py")
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


loc = _load()


def test_detects_markdown_links_to_locale_suffixes():
    text = "见 [指南](guide.zh-Hans.md) 与 [Guide](guide.en.md#intro)。\n"
    kinds = [i["kind"] for i in loc.find_issues_in_text(text)]
    assert kinds == ["link", "link"]
    details = [i["detail"] for i in loc.find_issues_in_text(text)]
    assert details == ["guide.zh-Hans.md", "guide.en.md"]


def test_detects_html_href_and_src_locale_links():
    text = '<a href="./README.en.md">EN</a>\n<img src="assets/x.zh-Hans.md">\n'
    issues = loc.find_issues_in_text(text)
    assert len(issues) == 2
    assert all(i["kind"] == "link" for i in issues)


def test_detects_switcher_line_and_html_block():
    switcher_line = "> [繁體中文](./a.md) | **简体中文** | [English](./a.en.md)\n\n正文。\n"
    issues = loc.find_issues_in_text(switcher_line)
    assert len(issues) == 1 and issues[0]["kind"] == "switcher"

    block = (
        '<div align="right">\n'
        '  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>\n'
        "</div>\n"
        "\n正文。\n"
    )
    issues = loc.find_issues_in_text(block)
    assert len(issues) == 1 and issues[0]["kind"] == "switcher_block"


def test_code_blocks_and_inline_code_are_ignored():
    text = (
        "历史说明：旧版本曾经使用 `guide.en.md` 后缀，例如 `[x](x.zh-Hans.md)`。\n"
        "\n"
        "```markdown\n"
        "> [繁體中文](./a.md) | **简体中文** | [English](./a.en.md)\n"
        "[x](x.zh-Hans.md)\n"
        "```\n"
        "\n"
        "正文正常，使用 [指南](guide.md)。\n"
    )
    assert loc.find_issues_in_text(text) == []


def test_normal_links_and_plain_prose_pass():
    text = "参考 [Stage 1](stages/01-llm-basics.md#目标) 与 [官网](https://example.com/a.en.md)。\n"
    assert loc.find_issues_in_text(text) == []


def test_apply_fixes_rewrites_links_and_drops_switchers():
    text = (
        '<div align="right">\n'
        '  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>\n'
        "</div>\n"
        "\n"
        "> [繁體中文](./a.md) | **简体中文** | [English](./a.en.md)\n"
        "\n"
        "# 标题\n"
        "\n"
        "见 [指南](guide.zh-Hans.md#目标)、[Guide](guide.en.md)，以及 `keep.md` 与 [正常](ok.md)。\n"
        '<a href="doc.en.md">doc</a>\n'
    )
    fixed = loc.apply_fixes(text)
    assert loc.find_issues_in_text(fixed) == []
    assert "README.en.md" not in fixed
    assert "guide.zh-Hans.md" not in fixed
    assert "guide.en.md" not in fixed
    assert "doc.en.md" not in fixed
    assert "[指南](guide.md#目标)" in fixed
    assert "[Guide](guide.md)" in fixed
    assert '<a href="doc.md">doc</a>' in fixed
    assert "`keep.md`" in fixed
    assert "[正常](ok.md)" in fixed
    assert "# 标题" in fixed


def test_current_repo_has_no_locale_leftovers():
    assert loc.scan(REPO_ROOT) == []
