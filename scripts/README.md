# scripts/

维护用的工具脚本 + distribution build。

> **📌 简体中文单语衍生版说明**
>
> 本仓库是上游 `WenyuChiou/awesome-agentic-ai-zh` 的简体中文单语衍生版：所有文档只有
> `*.md` 一份正文，不再有 `*.en.md` / `*.zh-Hans.md` 镜像。
>
> **已改写为单语检查的脚本**（均已接入本仓库 CI）：
>
> | 脚本 | 单语版本的行为 | 单元测试 |
> |---|---|---|
> | `check-mirror-parity.py` | 扫描全部 Markdown，发现任何 `*.en.md` / `*.zh-Hans.md` 镜像文件即失败（单语结构守卫） | `test_mirror_parity.py` |
> | `check-locale-links.py` | 扫描全部 Markdown（跳过代码块、行内代码与外部 URL），发现 `*.en.md` / `*.zh-Hans.md` 链接或语言切换器即失败；`--apply` 可就地改回 `*.md` 并移除切换器 | `test_locale_links.py` |
> | `check-hans-chars.py` | 用 OpenCC `t2s` 检查**全部** `*.md` 正文是否残留繁体字（豁免 `resources/style-guide.md` 的繁简对照表行、代码块/行内代码、链接目标与徽章行） | `test_hans_chars.py` |
>
> `check-2026-freshness.py` 也已适配：freshness marker 只检查正本 `*.md`（不再查找镜像文件）。
>
> **与语言无关、可直接使用的检查**：`check-anchors.py`、`check-duplicate-repos.py`、
> `check-workflow-security.py`、`check-links.py`、`check-repository-freshness.py`。
> `check-image-delivery.py` 的渲染站点期望计数已按单语站点调整为 `28 / 27 / 1`（图示总数 / lazy / eager）。
>
> **本仓库 CI 实际运行的命令**（见 `.github/workflows/lint.yml`、`pr-gate.yml`、`release.yml`）：
>
> ```bash
> python scripts/check-mirror-parity.py
> python scripts/check-locale-links.py
> python scripts/check-hans-chars.py --require-opencc
> python scripts/check-anchors.py --strict
> python scripts/check-duplicate-repos.py --quiet
> python scripts/check-workflow-security.py
> python scripts/check-image-delivery.py
> python -m pytest -q scripts/test_mirror_parity.py scripts/test_hans_chars.py scripts/test_locale_links.py
> python scripts/build-docs-tree.py && python -m mkdocs build
> python scripts/check-image-delivery.py --site _build/site
> ```
>
> **CI 工作流适配摘要**：`lint.yml` 重写为单语检查；`pr-gate.yml` 保留结构但内容关卡改为单语关卡 + 单语守卫单测 + 单语站点构建；`release.yml` 从三语自动发布改为「Release（简体中文单语验证）」；`docs.yml` 只发布简体中文 MkDocs 站点（移除 `check-rendered-site.py` 与 mdBook 步骤）；`stage-template-check.yml` 已删除；`content-health.yml` 与 `anchor-validator.yml` 保持可用。完整修改记录见 [`NOTICE.md`](../NOTICE.md)。
>
> **以下为上游 `scripts/README.md` 原文（已转简体）**：其中仍按三语描述的段落（`check-reader-ux.py`、
> `test_stage075_content.py` 的“三语”断言、`build-pdf.sh` 三语 PDF、原「Trilingual Release」流程、
> `build-mdbook.sh` 的繁体目录等）仅记录上游做法，**不适用于本单语仓库，也未接入本仓库 CI**；
> 其余脚本清单与用法可作参考。

## `check-links.py` — 检查连结是否失效

扫描所有 markdown 文件中的 URL，回报 4xx / 5xx / timeout。

```bash
# 一次性檢查全部
python scripts/check-links.py

# 只查 GitHub repos（最容易 404 的）
python scripts/check-links.py --fast

# 只印失敗，不印 OK
python scripts/check-links.py --quiet
```

退出 code：失败时 = 1，全部 OK = 0。可以接 CI。

依赖：`pip install requests`

## `refresh-stars.py` — 比对 markdown 内标注的 stars 跟实际

```bash
# 列出所有差距 ≥ 10% 的 entry
python scripts/refresh-stars.py

# 設定門檻（譬如 ≥ 20%）
python scripts/refresh-stars.py --threshold 20

# CI 模式（差距超過門檻就退 code 1）
python scripts/refresh-stars.py --check
```

依赖：`pip install requests` + `gh` CLI（`gh auth login`）

## `check-repository-freshness.py` — 查 repo 状态与文字矛盾

它会把同一个 GitHub repo 的所有引用合并后只查一次；Markdown 连结与分组资源表的 HTML `href` 都会纳入。PR 模式只查本次新增或改写的 Markdown 行；每周模式查完整清单，记录搬家、封存、停用、授权、最后 push 与最新 release。

```bash
# 不連網：確認每個 tracked repo 都在快照裡
python scripts/check-repository-freshness.py verify-snapshot

# 查目前分支改到的 repo；硬矛盾會回傳 exit 1
python scripts/check-repository-freshness.py changed --base origin/main --head HEAD

# 維護者全量重查（需要 GitHub token 或 gh auth login）
python scripts/check-repository-freshness.py full \
  --update-baseline scripts/repository-freshness-snapshot.json \
  --report repository-freshness-report.md
```

`--output-snapshot` 会诚实输出本次扫描（包含 `unverified`），供 CI artifact 使用；`--update-baseline` 只有在全部 API 结果可验证时才会覆盖长期底稿。这个 gate 只验 GitHub 能回答的事。半年没 push 只会提醒，不会自动删除仍然好用的稳定教材；模型价格、API 行为与教学质量仍要靠各章官方来源与人工复查。API 失败或 rate limit 会明确标成 `unverified`，不能当作健康。

## `check-reader-ux.py` — 防止已整理章节重新变成文字墙

它只检查 `reader-ux-pages.yml` 已登记的三语页面。它用保守的 source-level proxy 计算第一次开页可见 Markdown 的非空白字符，也检查预设展开数量、必须留在选单外的精确 heading／anchor，以及合并分类资源表的结构。这个数字可重复比较，但不等于浏览器 DOM 字数。

```bash
python scripts/test_reader_ux.py
python scripts/check-reader-ux.py
```

依赖：`pip install --require-hashes -r scripts/requirements-reader-ux.txt`

完成一章的三语内容与人工复查后，才把它加入设定档。若要调高既有上限或删除可见 heading，先解释读者体验为什么没有倒退；不可只为了让 gate 变绿而放宽。

## `test_stage07_examples.py` — 锁住五组可执行范例

这个 gate 同时检查五个资料夹的三语 README、current-major requirements、固定模型 ID、PowerShell-first 离线入口、预设关闭的补充内容、预算公式、严格 Judge parser、Prompt caching 最低长度、FastAPI 输入上限与非 root Docker。它是结构与安全回归，不取代十个直接执行的 behavior tests，也不会调用 live model。

```powershell
python -m pytest scripts/test_stage07_examples.py -q
```

## `test_stage075_content.py` — 锁住进阶概念 reading-map

这个 gate 检查 Stage 7.5 三语是否保留四个可见粗体进阶概念、五个选修模式、
4 个预设关闭选单、24 笔资源与 `5／5／5／5／4` rowgroups。它也锁住“正文先解释
九个名词，第一张图才出现”的顺序、freshness marker、AutoGen／Agent Framework／
Sandbox Agents／Dynamic Workflows 现行状态、legacy 深连结，以及两组共六张不同的
`1672×941` locale 图。

```powershell
python -m pytest scripts/test_stage075_content.py -q
python scripts/check-reader-ux.py
python scripts/check-2026-freshness.py
```

## 建议的维护节奏

- **每周**：`Content Health` 扫所有外部连结与每个不重复的 GitHub repository，并上传 JSON／Markdown 证据
- **每月**：同一个 `Content Health` 再检查模型、价格、授权、可用状态与官方文件 freshness
- **Release 前**：手动以 `release` 模式重跑完整 Content Health；明确错误会阻挡，403／429／timeout 只列为无法验证
- **推荐度**：正文的 `⭐⭐⭐⭐⭐` 是编辑推荐度，不是 GitHub stars；Action 不会自动改写或合并教材
- **每个 PR**：`Required / pr-gate` 固定出现并汇整所有阻挡关卡；最终是否合并仍由 Maintainer 决定

这些检查已接到 GitHub Actions；本机修改前后仍可用上面的命令做最小验证。

---

## `build-pdf.sh` — 从同一份清单建立三语 PDF

```bash
export RELEASE_VERSION="$(python -c 'import yaml; from pathlib import Path; print(yaml.safe_load(Path("release/notes.yml").read_text(encoding="utf-8"))["release_version"])')"
LANG_VARIANT=zh-TW bash scripts/build-pdf.sh
LANG_VARIANT=zh-Hans bash scripts/build-pdf.sh
LANG_VARIANT=en bash scripts/build-pdf.sh
```

指令从 `release/notes.yml` 读取版本。输出档名中的 `${RELEASE_VERSION}` 会换成该版本：

- `dist/awesome-agentic-ai-zh-${RELEASE_VERSION}-zh-TW.pdf`
- `dist/awesome-agentic-ai-zh-${RELEASE_VERSION}-zh-Hans.pdf`
- `dist/awesome-agentic-ai-zh-${RELEASE_VERSION}-en.pdf`

页面顺序只写在 [`release/pages.yml`](../release/pages.yml) 一次；工具会从同一列推导繁中、简中、英文档名，并阻挡缺页、顺序漂移和外部 URL 漂移。Stage 0–8、Stage 7.5、A1–A3、五条角色路线、walkthrough、Capstone、Setup、Glossary、Resources、Advanced RAG、Agent Memory、CLI 与模型训练选修都在这份清单里。正文里预设收合的补充内容会在 PDF 中展开。

依赖：Python + PyYAML、Pandoc、WeasyPrint、Poppler、Noto CJK 与 DejaVu 字型。Ubuntu 的安装方式与正式 workflow 相同：

```bash
sudo apt-get install pandoc weasyprint poppler-utils \
  fonts-dejavu-core fonts-noto-cjk fonts-noto-color-emoji
```

建立后必须抽出文字再验证，不能只看“有三个文件”：

```bash
python scripts/release_manifest.py validate-pdfs \
  --version "$RELEASE_VERSION" --dist dist --json dist/pdf-validation.json
```

[`release/notes.yml`](../release/notes.yml) 也只写一次。`release_manifest.py render-notes` 会用相同 change ID、顺序和共用连结产生三个语言段落。

## 上游正式 Release 流程（已不适用于本仓库）

> 本仓库的 `.github/workflows/release.yml` 已改写为「Release（简体中文单语验证）」：只跑单语关卡、单语守卫单测、构建 MkDocs 站点并上传站点产物，不再执行下面的三语自动发布流水线。以下步骤仅记录上游做法。

上游 `Trilingual Release` 只接受手动启动：

1. 用 GitHub API UTC 日期验证 calendar tag，锁定当下 `main` SHA。
2. 跑完整内容、连结、repository、freshness、图片、三语网站与 tests。
3. 产生同一份变更清单的三语说明，并上传说明与检查报告作为 Actions artifact。
4. 在 `release` Environment 等待人工批准。
5. 再确认 `main` 没有前进，先建 Draft Release；验证 tag、三语说明与空附件清单，最后才发布。

正式 Release 不产生或附上 PDF，也没有 PDF 开关。上面的 PDF 工具只供另外手动汇出。

同一天第二次发布使用 `vYYYY.MM.DD-2`。Workflow 不由 push 或 PR 自动发布，也不会略过人工 Environment 关卡。

## `build-mdbook.sh` — 上游 mdBook 书本版（本仓库 CI 未使用）

> 本仓库的 `docs.yml` 只构建与部署简体中文 MkDocs 站点，不再构建 mdBook（`/book/`）；`build-mdbook.sh` 的目录文案仍为繁体中文，原样保留供参考。

```bash
bash scripts/build-mdbook.sh           # 建到 book/dist/
bash scripts/build-mdbook.sh --serve   # 建好后本机开 server (port 3000)
```

依赖：

- Python 3.10 以上，可用 `python` 或 `python3`。
- mdBook 0.4.52。使用 Rust 安装时执行 `cargo install mdbook --version 0.4.52 --locked`。

## 网站与 Release 流程（本仓库实际情况）

1. 推 main → `docs.yml` 只构建简体中文 MkDocs 站点并部署到 GitHub Pages（`site_url` = https://sc-catl.github.io/awesome-agentic-ai-zh-cn/，仓库 https://github.com/SC-CATL/awesome-agentic-ai-zh-cn）。
2. 内容检查 → `lint.yml`（PR 与 main push）与 `pr-gate.yml`（PR 必需检查）运行单语守卫与文档构建；`anchor-validator.yml` 校验站内锚点；`content-health.yml` 定期扫描外部链接与仓库新鲜度。
3. Release → 手动触发 `release.yml` 或推送 `v*` 标签：运行单语关卡、单语守卫单测、构建站点并上传产物；确认后再在 GitHub 手动创建 Release。
