# 来源与修改声明（NOTICE）

本仓库 `awesome-agentic-ai-zh-cn` 是以下开源项目的**非官方简体中文衍生版**：

- **上游项目**：`WenyuChiou/awesome-agentic-ai-zh`
- **上游地址**：https://github.com/WenyuChiou/awesome-agentic-ai-zh
- **上游许可证**：MIT License，`Copyright (c) 2026 Wenyu Chiou`
- **所基于的提交**：`d3439742a85cdb15ca2db57db8113f067e803a2e`（`main` 分支，提交日期 2026-12-14）
- **获取日期**：2026-12-16
- **上游快照来源**：通过 GitHub API 逐文件拉取并校验，与上游该提交内容一致

## 原项目版权与许可

上游项目采用 MIT 许可证。原始 `LICENSE` 文件已**原封不动**保留在本仓库根目录，其中包含原始版权声明与许可条款：

> Copyright (c) 2026 Wenyu Chiou

依据 MIT 许可证，允许对本软件进行使用、复制、修改、合并、发布、分发、再许可及销售，前提是保留上述版权声明与许可声明。本仓库保留上游 `LICENSE` 原文，并在此声明对本项目所做的修改。本项目不是上游官方发布，也未获得上游作者背书。

## 本衍生版做了什么修改

仅对**文档层**做了语言整理，具体如下：

1. **删除多语言镜像**：原项目每个页面同时提供繁体中文（`*.md`）、简体中文（`*.zh-Hans.md`）、英文（`*.en.md`）三个版本。本仓库只保留简体中文内容——将原 `*.zh-Hans.md` 的内容提升为主文件名 `*.md`，删除对应的繁体中文版与英文版文件。
2. **繁体中文文档转简体**：原项目只有繁体中文版的文档，使用 OpenCC（`tw2s`）作字符级繁转简，并套用上游 `scripts/zh-hans-localize.py` 的台湾用语→大陆用语词表与引号规范（跳过代码块与行内代码）。
3. **纯英文文档翻译为简体中文**：面向维护者的纯英文文档（如 `docs/plans/`、`.github/outreach/`、`.greptile/rules.md`、`.impeccable.md`、`CLAUDE.md` 等）已翻译为简体中文；其中 `CLAUDE.md`、`.impeccable.md` 里与「三语镜像」相关的项目规则，已按“简体中文单语衍生版”的实际情况改写。
4. **移除语言切换器与失效的跨语言链接**：删除了文档顶部的 `繁體中文 | 简体中文 | English` 切换块，原本指向 `*.zh-Hans.md` 的站内链接改为指向对应的 `*.md`。
5. **README 与站点元数据整理**：`README.md` 顶部新增来源声明；移除了指向上游专属的 Star 历史、赞助入口、GitHub Star 徽章等会让人误以为属于本仓库的内容，改为来源与致谢说明；示例中的仓库克隆地址改为占位符。
6. **文档站构建适配**：为使单语站点可构建，调整了 `mkdocs.yml`（仅保留简体中文 locale）与 `scripts/mkdocs_hooks.py`（去掉多语言路径前缀与英文/繁中的语言元数据分支）。`scripts/build-docs-tree.py` 无需改动即可工作。
7. **许可与来源文件**：新增本 `NOTICE.md`；`LICENSE` 原文未改动。

## 未改动的部分

以下内容与上游快照保持一致（未修改）：

- `examples/` 下的 Python 源码、测试、依赖清单与数据资源（仅有部分纯英文 Markdown 被翻译，README 等文档的语言镜像被整理为简体中文单语）
- `scripts/` 下的全部脚本与测试（`scripts/mkdocs_hooks.py` 的文档站适配除外，见上）
- `.github/workflows/`、`.github/` 下的非 Markdown 配置、`release/`、`CITATION.cff`、`CONTRIBUTORS.md` 的历史记录等
- 图片、SVG、图标、字体、JSON 等全部资源文件
- 第三方许可文件（如 `resources/ui/brands/LICENSE-lobe-icons.txt`、`resources/ui/brands/product-icon-sources.txt`）原样保留

> 注意：`CITATION.cff`、`CONTRIBUTORS.md`、`resources/sponsorship.md`、`CHANGELOG.md` 等文件中的仓库地址、作者与赞助信息仍指向**上游原项目**，用于如实记录来源与历史，不代表本衍生仓库的归属或收款渠道。

## 已知局限

- 上游的多数自动化校验脚本（`scripts/check-*.py`、`scripts/test_*.py`）与 GitHub Actions 工作流是为**三语仓库**编写的，例如 `check-mirror-parity.py`、`check-hans-chars.py`、`check-locale-links.py`、`check-image-locale.py` 等假定存在繁中／英文／简中三份镜像。本衍生版按「源码保持不变」的原则未修改这些脚本与工作流，因此它们在本仓库中**不适用**，直接运行可能报错。
- `scripts/mkdocs_hooks.py` 中仍保留少量上游多语言标签映射（例如 `zh-Hans` 的图示文案），这是为保持改动最小而保留的；在当前单语站点中只会用到简体中文分支。
- `resources/ui/brands/` 下的品牌图标归各自品牌所有，遵循其随附的第三方许可说明；本仓库仅沿用上游的资源引用方式。

## 上游致谢

感谢上游作者 **Wenyu Chiou（@WenyuChiou）** 及所有上游贡献者创建并维护了这份学习地图。如果你喜欢这份内容，请前往上游仓库支持原作者：

- 上游仓库：https://github.com/WenyuChiou/awesome-agentic-ai-zh
- 上游贡献者名单：见本仓库 [CONTRIBUTORS.md](CONTRIBUTORS.md)
- 上游在线文档站（繁体中文／English）：https://wenyuchiou.github.io/awesome-agentic-ai-zh/
