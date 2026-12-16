# Setup Guide 渐进式阅读与现行安装路径计划

## 目标

把 `resources/setup-guide*` 从一次摊开五种入口、五段安装与大量易变产品资讯的长页，改成初学者先选一扇门，再完成一个可执行结果的设定指南。文字要让第一次碰 terminal 的读者也能照做，同时保留 API、API key、environment variable、runtime、package manager、CLI Agent 等正确术语。

本层最初从 PR #194 的 head 建立；用户同意整合后，#190–#194 已依序合并，现在直接以最新 `main` 为 base。不改其他 Stage 正文。

## 现况诊断

| 语言 | 未收合字符 | 标题 | `<details>` |
|---|---:|---:|---:|
| 繁中 | 9,776 | 32 | 0 |
| English | 14,307 | 32 | 0 |
| 简中 | 9,856 | 32 | 0 |

主要缺陷：

1. Web、Desktop、IDE、CLI Agent、API 五条平行入口被写成由简到难的单一路线，读者容易以为要全部安装。
2. API quick start、Claude Code、`CLAUDE.md`、Skill 与多供应商 catalog 同时摊开，第一个可完成任务不突出。
3. Claude Code 仍以 Node.js／npm 当主要安装法；官方已改为 native installer 优先。
4. Gemini desktop、免费额度、固定月费、赠送 credits、模型价格与“最便宜”等说法已变动或容易自然过期。
5. API key 安全规则存在，但 `.gitignore` 排在 `.env` 之后；初学者可能先建立 secret，再忘记排除。
6. A–E 旧标题有跨页深连结；重排时不能让它们消失或藏到选单内。

## 新的可见主线

不展开任何选单时，读者依序看到：

1. 这份指南能帮什么，以及何时可以跳过。
2. Web Chat、Desktop、IDE、CLI Agent、API 五扇平行入口的短表；每列只留“它是什么、第一步、适合谁”。
3. 七个粗体核心词：Chat Surface、API、API Key、Environment Variable、Runtime、Package Manager、CLI Agent。
4. 三条必读安全规则与五个官方起点；精选资源与编辑推荐度直接可见。
5. A–C 的最短 API quick start：先建立 `.gitignore`，再建立 `.env`，用 `uv` 安装 Python 3.12，复制 `hello-claude.py`，直接执行。
6. D／E 的标题、旧锚点、一句成果与返回 Stage 5 的路由。
7. 短版完成检查与下一站。

## 预设收合

- 时间、系统需求与完整先备条件。
- Web／Desktop／IDE／CLI 的完整产品清单。
- 其他 cloud provider 与 OpenAI-compatible endpoint 对照。
- macOS、Windows、Linux 的替代安装方式。
- Claude Code 详细安装、登入与 `CLAUDE.md` 范例。
- Skill 完整范例。
- 常见错误与复原方式。

所有选单预设关闭。A–E heading、旧 anchor、第一个动作与成果不得藏进选单。

## 现行事实基线

统一查核日期为 `2026-08-30` UTC：

- Claude API：Console API key、Claude subscription 与 API billing 分开；Python SDK 可读 `ANTHROPIC_API_KEY`，`.env` 需由 `python-dotenv` 载入。
- API 范例使用现行平衡型 `claude-sonnet-5`，不在 setup guide 保存价格。
- Claude Code：native installer 优先；macOS／Linux／WSL 与 Windows PowerShell 使用官方现行命令。免费 Claude.ai plan 不含 Claude Code；登入与 Console／cloud provider 路径回官方 Authentication。
- `CLAUDE.md` 可放 project root 或 `.claude/CLAUDE.md`；Skill 路径为 `.claude/skills/<name>/SKILL.md`。
- `uv` Tier 1 支援 Python 3.10–3.14，且可自行安装 Python；本教学固定 Python 3.12 以取得广泛套件相容性。
- 其他 provider 只写官方入口与 compatibility 范围；移除促销 credits、固定免费额度、固定价格与无来源强弱比较。

## 文件与 gate

预计修改：

- `resources/setup-guide.md`、`.en.md`、`.md`
- `README.md`、`.en.md`、`.md` 的 setup-guide 摘要
- `scripts/reader-ux-pages.yml`
- `scripts/freshness-models.yml`
- 新增 `scripts/test_setup_guide_content.py`
- `resources/diagrams/locale-variant-prompts.md` 不变；本页使用选择表已足够，不新增装饰性概念图。
- `CHANGELOG.md`
- `stages/DESIGN.md` 与 `docs/TESTING_PLAN.md` 记录固定结构与验收契约。

验收锁定：三语核心词与章节顺序、A–E legacy anchors、全部 `<details>` 关闭、可复制程序、`.gitignore` 先于 `.env`、官方 URL 顺序、日期一致、禁止旧 Node-first／固定价格／credits／旧 Gemini desktop 说法。

## 验证

- `git diff --check`
- reader UX、strict anchors、anchor slug parity、mirror parity／sync、locale links、Hans、image locale、freshness
- `python -m pytest scripts -q`
- `python scripts/build-docs-tree.py`
- `python -m mkdocs build`
- 最终 staged fingerprint 由独立 `code-reviewer` 审查；任何后续修改使 ACK 失效。
