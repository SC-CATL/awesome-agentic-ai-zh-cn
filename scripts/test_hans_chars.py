"""简体中文字符检查 check-hans-chars.py 的单元测试。

本仓库是简体中文单语衍生版：脚本扫描全部 *.md（不再只扫描 *.zh-Hans.md 镜像）。
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent


def _load():
    spec = importlib.util.spec_from_file_location(
        "check_hans_chars", Path(__file__).with_name("check-hans-chars.py")
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


hans = _load()


@pytest.fixture(scope="module")
def convert():
    opencc = pytest.importorskip("opencc")
    return opencc.OpenCC("t2s").convert


def test_traditional_characters_are_detected(convert):
    text = "# 标题\n\n这是简体中文段落，突然出现繁體字與軟體。\n"
    found = hans.residue_in_text(text, convert)
    assert len(found) == 1
    lineno, bad, _ = found[0]
    assert lineno == 3
    assert "體" in bad and "與" in bad


def test_pure_simplified_text_passes(convert):
    text = "# 标题\n\n这是简体中文，没有问题。\n"
    assert hans.residue_in_text(text, convert) == []


def test_inline_code_and_fenced_blocks_are_ignored(convert):
    text = (
        "# 标题\n"
        "\n"
        "这里的 `繁體中文變數` 是行内代码，不应报错。\n"
        "\n"
        "```python\n"
        "# 註解裡的繁體字不應被檢查\n"
        "print('繁體')\n"
        "```\n"
        "\n"
        "正文保持简体。\n"
    )
    assert hans.residue_in_text(text, convert) == []


def test_link_targets_and_badge_lines_are_ignored(convert):
    text = (
        "参考 [文件](https://example.com/繁體/路徑) 的说明。\n"
        "![badge](https://img.shields.io/badge/語言-繁體中文-red)\n"
    )
    # 链接目标与徽章行被 scrub / 跳过；链接显示文字是简体，整份文本应通过。
    assert hans.residue_in_text(text, convert) == []


def test_exempt_table_rows_skip_only_matching_lines(convert):
    text = (
        "| 禁用（繁） | 改用（简） |\n"
        "|---|---|\n"
        "| 專案 | 项目 |\n"
        "\n"
        "正常正文不会有繁体字。\n"
    )
    # 不豁免时表格会报错
    assert len(hans.residue_in_text(text, convert)) > 0
    # 豁免表格行后，只有表格被跳过
    found = hans.residue_in_text(text, convert, exempt_line=hans.TABLE_ROW_RE)
    assert found == []


def test_scan_reports_relative_paths(tmp_path, convert):
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "a.md").write_text("正常简体。\n", encoding="utf-8")
    (tmp_path / "docs" / "b.md").write_text("这里有繁體字。\n", encoding="utf-8")
    checked, problems = hans.scan(tmp_path, convert)
    assert checked == 2
    assert len(problems) == 1
    assert problems[0][0] == "docs/b.md"


def test_repo_documents_have_no_traditional_residue(convert):
    _checked, problems = hans.scan(REPO_ROOT, convert)
    assert problems == []
