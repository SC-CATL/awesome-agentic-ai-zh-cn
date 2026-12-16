#!/usr/bin/env python3
"""check-mirror-parity.py — 单语仓库守卫：禁止重新引入多语言镜像文件。

原上游项目同时维护繁体中文（``*.md``）、简体中文（``*.zh-Hans.md``）与英文
（``*.en.md``）三套镜像，本脚本曾用于比较镜像与正本的结构数量差异。

本仓库是**简体中文单语衍生版**：只有 ``*.md`` 一份正文，不再存在任何镜像。
因此本脚本改为检查单语仓库的核心不变量：

    **仓库里不允许出现 ``*.en.md`` 或 ``*.zh-Hans.md`` 镜像文件。**

如果有人误把上游的英文/简中镜像文件拷回来，或按旧习惯新建镜像，这个 gate 会
直接失败并列出文件，避免三语结构在单语仓库里悄悄复活。

用法：
    python scripts/check-mirror-parity.py            # 有镜像文件时 exit 1
    python scripts/check-mirror-parity.py --quiet    # 只输出摘要
"""

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

# 旧上游遗留的镜像后缀：本仓库中一律不允许存在。
MIRROR_SUFFIXES = (".en.md", ".zh-Hans.md")

# 构建产物 / 虚拟环境 / 缓存目录不参与扫描。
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


def iter_markdown(root: Path):
    """Yield every Markdown file under *root*, skipping build/cache dirs."""
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIR_PARTS for part in path.relative_to(root).parts):
            continue
        yield path


def find_mirror_files(root: Path = REPO_ROOT) -> list[str]:
    """Return repo-relative paths of forbidden locale mirror files."""
    found = []
    for path in iter_markdown(root):
        if path.name.endswith(MIRROR_SUFFIXES):
            found.append(path.relative_to(root).as_posix())
    return sorted(found)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quiet", action="store_true", help="只输出摘要")
    args = ap.parse_args()

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

    total = sum(1 for _ in iter_markdown(REPO_ROOT))
    mirrors = find_mirror_files(REPO_ROOT)

    if not args.quiet:
        print(f"扫描了 {total} 个 Markdown 文件（单语仓库应只有 *.md，不应有镜像文件）")

    if mirrors:
        for rel in mirrors:
            print(f"❌ 发现多语言镜像文件：{rel}")
        print(f"\n发现 {len(mirrors)} 个不应存在的镜像文件（*.en.md / *.zh-Hans.md）。")
        print("本仓库是简体中文单语衍生版：请把需要保留的简体中文内容直接写进 *.md，")
        print("并删除英文 / .zh-Hans 镜像文件。")
        return 1

    print("\n✓ 单语结构正常：没有 *.en.md 或 *.zh-Hans.md 镜像文件。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
