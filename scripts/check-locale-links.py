#!/usr/bin/env python3
"""check-locale-links.py — 单语仓库守卫：禁止残留跨语言后缀链接与语言切换器。

原上游项目用本脚本把 ``.en.md`` / ``.zh-Hans.md`` 镜像里的链接改指向同语系
镜像；本仓库是**简体中文单语衍生版**：所有页面都是 ``*.md``，没有其它语言镜像，
文档里也不应再出现指向 ``*.en.md`` / ``*.zh-Hans.md`` 的链接或三语切换器。

本脚本检查仓库内全部 Markdown 文件（跳过构建目录、代码块与行内代码）：

  1. Markdown 链接 / HTML href / src 指向 ``*.en.md`` 或 ``*.zh-Hans.md``；
  2. 形如 ``繁體中文 | 简体中文 | English`` 的语言切换行（含链接或强调整行）。

发现时 exit 1；传入 ``--apply`` 可就地修复：
  - 链接目标 ``*.zh-Hans.md`` / ``*.en.md`` → ``*.md``；
  - 删除语言切换行。

用法：
    python scripts/check-locale-links.py            # 报告（发现问题 exit 1）
    python scripts/check-locale-links.py --apply    # 就地修复
    python scripts/check-locale-links.py --quiet     # 只输出摘要
"""

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from md_fences import strip_code_blocks  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
SKIP_DIR_PARTS = {
    ".git",
    ".claude",
    ".ai",
    "_build",
    "_site",
    "node_modules",
    "book",
    "archives",
    ".pytest_cache",
    "__pycache__",
}

# Markdown 链接目标或 HTML href/src 里的多语言后缀
LINK_TARGET_LOCALE_RE = re.compile(
    r"(?P<prefix>\]\(|href=(\"|')|src=(\"|'))(?P<path>[^)\]\"'\s]+?)(?P<suffix>\.(?:en|zh-Hans)\.md)",
)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")

TOKEN = r"(?:\[[^\]]+\]\([^)]*\)|\*\*[^*\n]+\*\*|<a\b[^>]*>[^<]*</a>|<strong>[^<]*</strong>|🌐)"
SWITCHER_LINE_RE = re.compile(
    rf"^[ \t]*(?:>[ \t]*)?(?:🌐[ \t]*)?{TOKEN}(?:[ \t]*\|[ \t]*{TOKEN})*[ \t]*$"
)
DIV_OPEN_RE = re.compile(r'<div align="right">')
DIV_CLOSE_RE = re.compile(r"</div>")


def iter_markdown(root: Path):
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIR_PARTS for part in path.relative_to(root).parts):
            continue
        yield path


def _looks_like_switcher(line: str) -> bool:
    if ".md" not in line and "<a " not in line:
        return False
    langs = sum(
        bool(re.search(p, line))
        for p in ("繁體中文|繁体中文|繁體", "简体中文|简体", r"English|\bEN\b")
    )
    return langs >= 2


def find_issues_in_text(text: str) -> list[dict]:
    """Return locale-link / switcher issues found in Markdown *text*.

    Each issue is ``{"lineno": int, "kind": "link"|"switcher"|"switcher_block",
    "detail": str}``. Fenced code blocks are ignored (via md_fences, which keeps
    line numbers stable); inline code spans are ignored for link/switcher scans.
    """
    issues = []
    lines = strip_code_blocks(text).split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = INLINE_CODE_RE.sub("", line)

        # 1) language switcher HTML block: <div align="right"> ... </div>
        if DIV_OPEN_RE.search(stripped):
            block = [line]
            j = i
            while not DIV_CLOSE_RE.search(lines[j]) and j + 1 < len(lines):
                j += 1
                block.append(lines[j])
            joined = INLINE_CODE_RE.sub("", "\n".join(block))
            if _looks_like_switcher(joined):
                issues.append({"lineno": i + 1, "kind": "switcher_block", "detail": joined.strip()[:160]})
                i = j + 1
                continue

        # 2) single-line switcher row (markdown or single HTML line)
        if SWITCHER_LINE_RE.match(stripped) and _looks_like_switcher(stripped):
            issues.append({"lineno": i + 1, "kind": "switcher", "detail": stripped.strip()[:160]})
            i += 1
            continue

        # 3) locale-suffixed links（外部 URL 里的同名后缀不算，如 https://example.com/a.en.md）
        for m in LINK_TARGET_LOCALE_RE.finditer(stripped):
            target = m.group("path")
            if target.startswith(("http://", "https://", "mailto:", "tel:", "//")):
                continue
            issues.append({
                "lineno": i + 1,
                "kind": "link",
                "detail": f"{target}{m.group('suffix')}",
            })
        i += 1
    return issues


def apply_fixes(text: str) -> str:
    """Rewrite locale-suffixed link targets and drop switcher lines/blocks."""
    out_lines = []
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = INLINE_CODE_RE.sub("", line)
        if DIV_OPEN_RE.search(stripped):
            j = i
            while not DIV_CLOSE_RE.search(lines[j]) and j + 1 < len(lines):
                j += 1
            joined = INLINE_CODE_RE.sub("", "\n".join(lines[i : j + 1]))
            if _looks_like_switcher(joined):
                i = j + 1
                # 去掉切换块后紧跟的一个空行（如果原块后面已有空行则保留一个）
                if i < len(lines) and lines[i].strip() == "":
                    i += 1
                continue
        if SWITCHER_LINE_RE.match(stripped) and _looks_like_switcher(stripped):
            i += 1
            continue
        # 仅替换链接目标中的语言后缀，保留行内代码里的示例文字与外部 URL
        def _fix(m: re.Match) -> str:
            target = m.group("path")
            if target.startswith(("http://", "https://", "mailto:", "tel:", "//")):
                return m.group(0)
            return f"{m.group('prefix')}{target}.md"

        parts = re.split(r"(`[^`\n]*`)", line)
        for k in range(0, len(parts), 2):  # 非行内代码段
            parts[k] = LINK_TARGET_LOCALE_RE.sub(_fix, parts[k])
        out_lines.append("".join(parts))
        i += 1
    return "\n".join(out_lines)


def scan(root: Path = REPO_ROOT) -> list[tuple[str, dict]]:
    found = []
    for fp in iter_markdown(root):
        rel = fp.relative_to(root).as_posix()
        for issue in find_issues_in_text(fp.read_text(encoding="utf-8")):
            found.append((rel, issue))
    return found


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--apply", action="store_true", help="就地修复链接与切换器")
    ap.add_argument("--quiet", action="store_true", help="只输出摘要")
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

    total = 0
    files_touched = 0
    for fp in iter_markdown(REPO_ROOT):
        rel = fp.relative_to(REPO_ROOT).as_posix()
        text = fp.read_text(encoding="utf-8")
        issues = find_issues_in_text(text)
        if not issues:
            continue
        total += len(issues)
        files_touched += 1
        if not args.quiet:
            print(f"--- {rel} ({len(issues)})")
            for issue in issues[:4]:
                print(f"    行 {issue['lineno']}: [{issue['kind']}] {issue['detail']}")
            if len(issues) > 4:
                print(f"    ... +{len(issues) - 4} more")
        if args.apply:
            new_text = apply_fixes(text)
            if new_text != text:
                fp.write_text(new_text, encoding="utf-8")

    verb = "已修复" if args.apply else "发现"
    print(f"\n{verb} {total} 处多语言残留（{files_touched} 个文件）。")
    if total and not args.apply:
        print("本仓库是简体中文单语衍生版：请把 *.en.md / *.zh-Hans.md 链接改指向 *.md，并移除语言切换器。")
        print("修复命令：python scripts/check-locale-links.py --apply")
        return 1
    if not total:
        print("✓ 没有发现多语言后缀链接或语言切换器。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
