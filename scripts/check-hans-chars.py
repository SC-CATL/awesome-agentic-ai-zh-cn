#!/usr/bin/env python3
"""check-hans-chars.py — 检查简体中文文档中残留的繁体字。

原上游项目用本脚本检查 ``*.zh-Hans.md`` 镜像里是否残留繁体字；本仓库是
简体中文单语衍生版，**所有** ``*.md`` 都是简体中文正文，因此检查范围改为
仓库内全部 Markdown 文件。

判定方法不变（不靠人工维护的字表）：

    用 opencc ``t2s`` 转换一个文件，如果转换改变了某个汉字，说明那个字是繁体。

为什么用 ``t2s`` 而不是 ``tw2s``：``tw2s`` 会把「么」映射成「幺」，
把本来正确的简体「什么」改成「什幺」并产生大量误报；``t2s`` 不会。

以下片段刻意排除（每一条都是仓库中真实存在的合法构造）：
  - 围栏代码块与行内 `code` —— 可能合法地展示繁体示例或旧资料
  - Markdown 链接目标 ``](...)`` —— 锚点若必须保持繁体拼写，不能误报
  - shields.io 徽章行
  - 字面名称「繁體中文」（上游语言名，若在译文中被引用）
  - ``resources/style-guide.md`` 的表格行 —— 繁→简对照表的左列刻意保留繁体

用法：
    python scripts/check-hans-chars.py                 # 报告，发现残留时 exit 1
    python scripts/check-hans-chars.py --quiet         # 只输出摘要
    python scripts/check-hans-chars.py --require-opencc  # 缺 opencc 时失败（CI 用）
"""

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from md_fences import strip_code_blocks  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent

INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
LINK_TARGET_RE = re.compile(r"\]\([^)]*\)")
BADGE_MARKER = "img.shields.io/badge"
LOCALE_PROPER_NAME = "繁體中文"
TABLE_ROW_RE = re.compile(r"^\s*\|")

# 单个文件内的局部豁免：只跳过匹配的行，不豁免整份文件。
EXEMPT_FILES = {
    "resources/style-guide.md": TABLE_ROW_RE,
}
SKIP_DIR_PARTS = {
    ".git",
    ".claude",
    "_build",
    "_site",
    "node_modules",
    "book",
    ".ai",
    ".pytest_cache",
    "__pycache__",
}


def iter_markdown(root: Path):
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIR_PARTS for part in path.relative_to(root).parts):
            continue
        yield path


def scrub(line: str) -> str:
    """去掉允许出现繁体字的片段（行内代码、链接目标、语言专名）。"""
    line = LINK_TARGET_RE.sub("]()", line)
    line = INLINE_CODE_RE.sub("", line)
    return line.replace(LOCALE_PROPER_NAME, "")


def residue_in_text(text: str, convert, exempt_line=None) -> list:
    """返回 [(行号, 繁体字集合, 行文本)]；*text* 为整份文件内容。"""
    out = []
    # 围栏代码块用共享解析器整段清空（保留行号），避免把代码注释里的繁体字
    # 误判成正文残留。
    stripped_text = strip_code_blocks(text)
    for i, line in enumerate(stripped_text.split("\n"), 1):
        if BADGE_MARKER in line:
            continue
        if exempt_line is not None and exempt_line.match(line):
            continue
        stripped = scrub(line)
        converted = convert(stripped)
        if converted == stripped:
            continue
        bad = "".join(sorted({a for a, b in zip(stripped, converted) if a != b}))
        if bad:
            out.append((i, bad, line.strip()))
    return out


def residue_in_file(fp: Path, convert, exempt_line=None) -> list:
    return residue_in_text(fp.read_text(encoding="utf-8"), convert, exempt_line)


def scan(root: Path, convert) -> tuple[int, list]:
    """返回 (检查文件数, [(相对路径, 行号, 繁体字, 文本)])。"""
    problems = []
    checked = 0
    for fp in iter_markdown(root):
        rel = fp.relative_to(root).as_posix()
        checked += 1
        for lineno, bad, text in residue_in_file(fp, convert, EXEMPT_FILES.get(rel)):
            problems.append((rel, lineno, bad, text))
    return checked, problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument(
        "--require-opencc",
        action="store_true",
        help="exit 1 if opencc is unavailable (use in CI so the check cannot silently skip)",
    )
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

    try:
        import opencc
    except ImportError:
        msg = (
            "opencc 未安装，无法做字符级繁→简检查。\n"
            "  install: pip install opencc-python-reimplemented"
        )
        if args.require_opencc:
            print(f"❌ {msg}")
            return 1
        print(f"⚠️  skipped: {msg}")
        return 0

    convert = opencc.OpenCC("t2s").convert
    checked, problems = scan(REPO_ROOT, convert)

    if not args.quiet:
        print(f"检查了 {checked} 个简体中文 Markdown 文件是否有繁体字残留")

    if problems:
        for rel, lineno, bad, text in problems:
            print(f"❌ {rel}:{lineno}: 繁体字 [{bad}] → {convert(bad)}")
            print(f"     {text[:120]}")
        print(f"\n发现 {len(problems)} 行含繁体字残留。")
        print("请把这些字改为简体（若为刻意保留的引用/对照表，请更新脚本中的局部豁免）。")
        return 1

    print("\n✓ 简体中文文档中没有发现繁体字残留。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
