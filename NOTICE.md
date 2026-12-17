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

### 一、文档语言整理

1. **删除多语言镜像**：原项目每个页面同时提供繁体中文（`*.md`）、简体中文（`*.zh-Hans.md`）、英文（`*.en.md`）三个版本。本仓库只保留简体中文内容——将原 `*.zh-Hans.md` 的内容提升为主文件名 `*.md`，删除对应的繁体中文版与英文版文件（共删除 152 个 `.md` 镜像）。
2. **繁体中文文档转简体**：原项目只有繁体中文版的文档，使用 OpenCC（`tw2s`）作字符级繁转简，并套用上游 `scripts/zh-hans-localize.py` 的台湾用语→大陆用语词表与引号规范（跳过代码块与行内代码）。
3. **纯英文文档翻译为简体中文**：面向维护者的纯英文文档（如 `docs/plans/`、`.github/outreach/`、`.greptile/rules.md`、`.impeccable.md`、`CLAUDE.md`、`docs/TESTING_PLAN.md` 等）已翻译为简体中文；其中 `CLAUDE.md`、`.impeccable.md`、`resources/style-guide.md`、`CONTRIBUTING.md` 里与「三语镜像」相关的项目规则，已按“简体中文单语衍生版”的实际情况改写。
4. **移除语言切换器与失效的跨语言链接**：删除了文档顶部的 `繁體中文 | 简体中文 | English` 切换块，原本指向 `*.zh-Hans.md` / `*.en.md` 的站内链接改为指向对应的 `*.md`。
5. **README 与站点元数据整理**：`README.md` 顶部新增来源声明；移除了指向上游专属的 Star 历史、赞助入口、GitHub Star 徽章等会让人误以为属于本仓库的内容，改为来源与致谢说明；示例中的仓库克隆地址改为占位符。
6. **许可与来源文件**：新增本 `NOTICE.md`；`LICENSE` 原文未改动。

### 二、单语文档站构建适配

- `mkdocs.yml`：移除 `mkdocs-static-i18n` 三语插件，仅保留简体中文；`theme.language` 改为 `zh`；导航全部为简体中文；`site_name` / `site_description` / `site_url` 改为本衍生项目的说明与占位地址。
- `scripts/build-docs-tree.py`：仅将新增的 `NOTICE.md` 加入根级页面白名单。
- `scripts/mkdocs_hooks.py`：去掉多语言路径前缀与语言元数据分支，统一输出 `lang="zh-Hans"` 与 `zh-Hans` / `x-default` 两种 `hreflang`；保留 README 链接改写、图示增强、语言切换器清理等单语站点所需逻辑。另新增 `on_post_build`：把根目录自动生成的 `sitemap.xml` 复制到每个页面目录，使浏览器扩展/爬虫按页面相对路径请求 `…/页面/sitemap.xml` 时返回 200（消除 `mkdocs serve` 的 404 警告）。

### 三、单语校验脚本适配（2026-12-16 追加）

上游有三支内容校验脚本假定仓库存在三语镜像，本仓库已改写为适用于简体中文单语仓库的检查，并同步改写对应单元测试：

| 脚本 | 上游用途 | 本仓库的新用途 |
|---|---|---|
| `scripts/check-mirror-parity.py` | 比较三语镜像与繁体正本的结构数量差异（依赖 `mirror-parity-baseline.json`） | **单语结构守卫**：扫描全部 Markdown，发现任何 `*.en.md` / `*.zh-Hans.md` 镜像文件即失败（`mirror-parity-baseline.json` 已删除） |
| `scripts/check-locale-links.py` | 把镜像页里的站内链接改指向同语系镜像 | **单语链接守卫**：扫描全部 Markdown（跳过代码块/行内代码/外部 URL），发现 `*.en.md` / `*.zh-Hans.md` 链接或语言切换器（行内或 HTML 块）即失败；`--apply` 可将后缀链接改为 `*.md` 并删除切换器 |
| `scripts/check-hans-chars.py` | 检查 `*.zh-Hans.md` 镜像中残留的繁体字 | **全量简体检查**：用 OpenCC `t2s` 扫描仓库内全部 `*.md` 正文（仅豁免 `resources/style-guide.md` 的繁简对照表行、代码块/行内代码、链接目标与徽章行） |

对应单元测试 `scripts/test_mirror_parity.py`、`scripts/test_hans_chars.py`、`scripts/test_locale_links.py` 已按新语义重写（共 18 个用例）。此外：

- `scripts/check-2026-freshness.py` 的 `_freshness_mirror_paths()` 改为只校验正本 `*.md`（不再查找 `.en.md` / `.zh-Hans.md` 镜像）。
- `scripts/check-image-delivery.py` 的「渲染后站点」期望计数按单语站点调整为上游三语总量的 1/3（`EXPECTED_RENDERED_DIAGRAMS = 28`、`EXPECTED_RENDERED_EAGER = 1`），其余预算不变。
- `docs/plans/2026-08-27-stage00-retrospective-reader-ux.md` 中一处引用官方繁体页面标题链接的显示文字改为简体表述，以通过全量繁体字检查。
- `README.md` 的「来源与许可」列表去掉了重复的上游仓库链接，以通过 `check-duplicate-repos.py`。

### 四、CI 工作流适配

| 工作流 | 处理 |
|---|---|
| `.github/workflows/lint.yml` | 重写为「简体中文单语内容检查」：运行 `check-mirror-parity.py`、`check-locale-links.py`、`check-hans-chars.py --require-opencc`、`check-anchors.py --strict`、`check-duplicate-repos.py --quiet`、`check-workflow-security.py` 及三支单语守卫的 pytest 单测 |
| `.github/workflows/pr-gate.yml` | 保留 `context` / `quality` / `dependency-review` / `required` 结构；`quality` 改为安装 `requirements-docs.txt` 与 opencc/pytest/Pillow，运行上述单语关卡（含 `check-image-delivery.py`）与单语守卫单测，然后 `build-docs-tree.py` → `mkdocs build` → `check-image-delivery.py --site _build/site`。移除了三语专用关卡（`zh-hans-localize --check`、`check-reader-ux`、`check-stage-template`、`check-image-locale`、全量 `pytest scripts`、`check-rendered-site`）、外链/仓库新鲜度网络步骤，以及上游的 PR 评估/评论机器人任务 |
| `.github/workflows/release.yml` | 从「Trilingual Release」重写为「Release（简体中文单语验证）」：手动触发或推送 `v*` 标签时运行单语关卡、单语守卫单测、构建 MkDocs 站点并上传站点产物；不再调用依赖三语页面清单的 `release_manifest.py` 自动发布流程 |
| `.github/workflows/docs.yml` | 站点发布改为纯简体中文 MkDocs：移除 `check-rendered-site.py`（按三语页面校验 hreflang）、mdBook 构建与合并步骤；保留 MkDocs 构建、图片交付检查与 GitHub Pages 部署 |
| `.github/workflows/stage-template-check.yml` | **已删除**：其调用的 `check-reader-ux.py` 与 `check-stage-template.py` 依赖繁体中文标题字面量与三语页面配置，不适用于单语仓库 |
| `.github/workflows/content-health.yml` | 内容本身未改；其中的 `check-2026-freshness.py` 已随上文适配为只检查正本 `*.md` |
| `.github/workflows/anchor-validator.yml` | 未改；`check-anchors.py --strict` 在本仓库直接通过 |

### 五、站点页头（2026-12-17 追加）

- `docs/overrides/partials/source.html`：在页头来源链接行中保留上游作者 Wenyu Chiou 的 GitHub 头像链接，并**同行追加**本衍生项目维护者 SC-CATL 的 GitHub 主页头像链接（`https://github.com/SC-CATL`，头像资源为新增的 `resources/ui/sc-catl.png`，取自其 GitHub 公开头像）。

## 未改动的部分

- `examples/` 下的 Python 源码、测试、依赖清单与数据资源（仅有部分纯英文 Markdown 被翻译，README 等文档整理为简体中文单语）
- 除上述已说明的检查脚本（`check-mirror-parity.py`、`check-locale-links.py`、`check-hans-chars.py`、`check-2026-freshness.py` 最小改动、`check-image-delivery.py` 渲染计数常量）、文档站配置（`mkdocs.yml`、`scripts/build-docs-tree.py`、`scripts/mkdocs_hooks.py`）、三个单语守卫测试文件、文档/工作流外，`scripts/` 下的其余脚本、测试与数据文件保持上游内容（`scripts/mirror-parity-baseline.json` 已随脚本改写删除）
- `.github/` 下的非 Markdown、非工作流配置（Issue/PR 模板、dependabot、FUNDING 等）、`CITATION.cff`、`release/*` 等保持上游内容
- 图片、SVG、图标、字体、JSON 等全部资源文件
- 第三方许可文件（如 `resources/ui/brands/LICENSE-lobe-icons.txt`、`resources/ui/brands/product-icon-sources.txt`）原样保留

> 注意：`CITATION.cff`、`CONTRIBUTORS.md`、`resources/sponsorship.md`、`CHANGELOG.md` 等文件中的仓库地址、作者与赞助信息仍指向**上游原项目**，用于如实记录来源与历史，不代表本衍生仓库的归属或收款渠道。

## 已知局限

- 仓库内仍保留了若干**未适配单语结构的上游脚本与测试**，它们假定存在繁中／英文／简体三套镜像，或依赖繁体中文标题字面量，**未接入本仓库的 CI**，直接运行可能报错或产生无意义的告警，包括但不限于：`check-reader-ux.py`、`check-stage-template.py`、`check-image-locale.py`、`zh-hans-localize.py`（只扫描 `*.zh-Hans.md`，在当前仓库为空操作）、`release_manifest.py`、`build-pdf.sh`、`build-mdbook.sh`（其目录文案仍为繁体中文）、`pr-readiness.py`，以及 `scripts/test_*.py` 中除三支单语守卫测试外的其它上游测试模块。
- `resources/ui/brands/` 下的品牌图标归各自品牌所有，遵循其随附的第三方许可说明；本仓库仅沿用上游的资源引用方式。
- 本衍生仓库的公开地址为 https://github.com/SC-CATL/awesome-agentic-ai-zh-cn（GitHub Pages：https://sc-catl.github.io/awesome-agentic-ai-zh-cn/）。

## 上游致谢

感谢上游作者 **Wenyu Chiou（@WenyuChiou）** 及所有上游贡献者创建并维护了这份学习地图。如果你喜欢这份内容，请前往上游仓库支持原作者：

- 上游仓库：https://github.com/WenyuChiou/awesome-agentic-ai-zh
- 上游贡献者名单：见本仓库 [CONTRIBUTORS.md](CONTRIBUTORS.md)
- 上游在线文档站（繁体中文／English）：https://wenyuchiou.github.io/awesome-agentic-ai-zh/
