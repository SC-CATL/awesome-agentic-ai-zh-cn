"""单语守卫 check-mirror-parity.py 的单元测试。

本仓库是简体中文单语衍生版：脚本从上游的「三语镜像结构比对」改写为
「禁止出现 *.en.md / *.zh-Hans.md 镜像文件」。
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def _load():
    spec = importlib.util.spec_from_file_location(
        "check_mirror_parity", Path(__file__).with_name("check-mirror-parity.py")
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cmp = _load()


def test_detects_en_and_zh_hans_mirror_files(tmp_path):
    (tmp_path / "README.md").write_text("# 标题\n", encoding="utf-8")
    (tmp_path / "README.en.md").write_text("# Title\n", encoding="utf-8")
    (tmp_path / "stages").mkdir()
    (tmp_path / "stages" / "01.md").write_text("# 内容\n", encoding="utf-8")
    (tmp_path / "stages" / "01.zh-Hans.md").write_text("# 内容\n", encoding="utf-8")

    found = cmp.find_mirror_files(tmp_path)
    assert found == ["README.en.md", "stages/01.zh-Hans.md"]


def test_clean_single_language_tree_passes(tmp_path):
    (tmp_path / "README.md").write_text("# 标题\n", encoding="utf-8")
    (tmp_path / "resources").mkdir()
    (tmp_path / "resources" / "guide.md").write_text("# 指南\n", encoding="utf-8")
    assert cmp.find_mirror_files(tmp_path) == []


def test_build_and_cache_dirs_are_ignored(tmp_path):
    for d in ("_build", "_site", ".git", "node_modules", ".pytest_cache", "__pycache__"):
        (tmp_path / d).mkdir()
        (tmp_path / d / "leftover.en.md").write_text("x", encoding="utf-8")
    (tmp_path / "README.md").write_text("# 标题\n", encoding="utf-8")
    assert cmp.find_mirror_files(tmp_path) == []


def test_current_repo_has_no_mirror_files():
    assert cmp.find_mirror_files(REPO_ROOT) == []
