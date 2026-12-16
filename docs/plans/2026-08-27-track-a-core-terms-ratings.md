# Track A（A1–A3）核心词、评分与初学者路径计划

日期：2026-08-27 UTC
状态：三语内容已完成；首次独立 review 的修正已落地，待重跑 gate、重新 review、commit 与 stacked PR

## 这一层要修什么

2026-08-27 的 A1–A3 重写已把安全主线与渐进式揭露做好，但也造成四个回归：

1. `📌`、`📚`、`🛠`、`🎯`、`✅` 路标消失。
2. 原有的五星编辑评分被连同易变的 GitHub stars 一起移除。
3. A1、A2 的核心词只出现在表格标头，没有依全站契约粗体并完整解释。
4. A3 第一题没有可直接复制的建立 demo 资料夹指令。

本层只修 Track A 与直接相关的 CLI 指南、glossary、设计规则和 reader-UX gate。Stage 03 另开下一个 stacked PR。

## 初学者主线

每页不展开任何选单时，读者都要看见：这一页解决什么、学习目标、核心词、第一个可复制动作、练习成果、精选资源入口与完成检查。

- **A1**：分清工具身分，选一个 coding agent，在 demo repo 完成可复原的小改动。
- **A2**：分清长期规则、按需 Skill 与单次 prompt，把重复 review 做成可重跑流程。
- **A3**：分清 MCP、CI 与 observability，把一个只读检查接到 demo PR。

时间、费用、完整步骤、工具差异、疑难排解与长资源表维持预设收合。既有 CLI-1 至 CLI-12 与 Playbook 4 的标题、anchor 和一句话成果不得移入 `<details>`。

## 核心词契约

三语使用相同 ID、顺序、用途与限制。每个词第一次出现在可见正文时必须粗体，并在第一个练习前回答“它是什么、像什么、本章怎么用、不是什么”。

| 页面 | 核心词 |
|---|---|
| A1 | LLM、Provider API、Router、Coding agent、Local runtime |
| A2 | Project instructions、Skill、One-off prompt |
| A3 | MCP、CI、Observability |

Glossary 同步补齐 Project instructions、One-off prompt、CI，并把 Skills 的定义从 Claude Code 专属描述改成跨工具的 `SKILL.md` 行为包；各工具的路径与权限仍分开说。

## 资源表与五星评分

评分是本学习地图的编辑建议，不是 GitHub stars 或人气排名。移除会变动的 `★ 140k+` 之类数字时，不得顺手删除 `⭐⭐⭐⭐⭐` 编辑评分。

- `⭐⭐⭐⭐⭐`：选择该工具路径时必读／必做；不是要求安装所有五星工具。
- `⭐⭐⭐⭐`：强烈建议优先看。
- `⭐⭐⭐`：完成主线后再比较。
- `⭐⭐`：历史或少数情境参考。

资源表固定为：

| 页面 | 笔数 | 分组 `rowspan` | 评分处理 |
|---|---:|---|---|
| A1 | 11 | `4／5／2` | 还原 8 个既有 CLI 与 Ollama 的原评分；Pi、OpenRouter依本章用途补分 |
| A2 | 16 | `4／4／4／2／2` | 原有资源沿用旧分；新官方文件依所选工具路径标示 |
| A3 | 18 | `4／5／4／3／2` | 原有资源沿用旧分；新增官方安全文件依必要性标示 |

同类型只显示一次分类栏，每组使用独立 `<tbody>` 与真正的 `<th scope="rowgroup" rowspan="N">`。三语的 URL、顺序、分组与评分完全一致。

## OpenRouter、OpenCode、Pi 与 Ollama

A1 是四者的主要辨识入口，`resources/cli-agents-guide.*` 保存完整比较：

- **OpenRouter** 是 Router：统一 API、帐务与 provider routing；它不读写 repo。
- **OpenCode V2** 是 coding agent／harness：它能在授权范围内读档、改档与执行命令，也能连 OpenRouter 或其他 provider。
- **Pi** 是可扩充的 local coding agent／harness：project trust 只控制专案资源载入，不是 sandbox；真正隔离要靠容器、VM 或 OS 边界。
- **Ollama** 是 local runtime：它负责在本机跑模型，不会自己管理 repo 或命令权限。

官方查核发现一项现行错误：OpenCode V2 只探索 `AGENTS.md`；旧版文件的 `CLAUDE.md` fallback 不适用于 V2。A1、CLI 指南与 developer path 三语都要修正。

主要官方来源：

- [OpenCode V2 Instructions](https://opencode.ai/v2/docs/instructions)
- [OpenCode V2 Skills](https://opencode.ai/v2/docs/skills)
- [OpenRouter FAQ](https://openrouter.ai/docs/faq)
- [Pi Security](https://pi.dev/docs/latest/security)
- [Pi Providers](https://pi.dev/docs/latest/providers)
- [MCP local servers](https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers)
- [Codex GitHub Action](https://learn.chatgpt.com/docs/github-action)
- [Claude Code GitHub Actions](https://code.claude.com/docs/en/github-actions)

## 第一个可复制动作

- A1 把只读请求改成 `text` code block，读者可以直接复制给已安装的 CLI。
- A2 保留完整可复制的最小 project-rules card 与 `SKILL.md`。
- A3 在 CLI-9 可见区同时提供 PowerShell 与 macOS／Linux 建立 `a3-mcp-demo/hello.txt` 的指令；设定差异仍放在收合区。

## 冻结文件清单

最终 31 个文件。三语复查发现原 gate 只检查标题“存在”，没有检查可见主线的“顺序”，因此在冻结清单中加入 reader-UX checker 与单元测试。Strict anchor gate 随后证明它不认既有 `<a id="cli-*">` 稳定锚点，因此补上 HTML anchor 支援与 regression。首次独立 review 再抓出 regex 会把 `data-id` 误认成 `id`，也会错把明示 ID slugify；现改用 HTML parser，只接受真正的 `id`／`name` 并以完全相同的 fragment 命中。Review 同时发现 OpenCode V2 旧 fallback 残留在两个 A1 镜像、developer path 三语与先前计划，因此把这四个直接相依文件加入冻结清单。恢复 A1 资源列也改变 repo 引用来源，repository snapshot 必须由完整 GitHub API 扫描重建，不能手改引用数字：

- `tracks/cli/A1-cli-intro.*.md` 三语
- `tracks/cli/A2-cli-workflow.*.md` 三语
- `tracks/cli/A3-cli-production.*.md` 三语
- `resources/cli-agents-guide.*.md` 三语
- `resources/glossary.*.md` 三语
- `resources/style-guide.*.md` 三语
- `branches/for-developer.*.md` 三语
- `docs/plans/2026-08-27-track-a-progressive-disclosure.md`
- `scripts/check-anchors.py`
- `scripts/check-reader-ux.py`
- `scripts/reader-ux-pages.yml`
- `scripts/repository-freshness-snapshot.json`
- `scripts/test_check_anchors.py`
- `scripts/test_reader_ux.py`
- `stages/DESIGN.md`
- `CHANGELOG.md`
- 本计划档

不修改范例程序、Stage 03、README 或其他 branch 页面。上述 developer path 三语只修正同一个 OpenCode 规则档错误。本次新增文件都由失败 gate 或 reviewer 的直接证据触发，已在重新 staging 前更新清单；后续若再修改冻结范围，审查指纹必须作废重跑。

## Gate 与验收

`scripts/reader-ux-pages.yml` 新增三页的 icon、核心词、可见段落顺序、资源分组与 URL→评分镜像契约。`scripts/check-reader-ux.py` 会阻挡三语把同一批可见段落排成不同顺序。A3 只禁止代表 GitHub star 数量的 `★`，不再禁止编辑评分用的 `⭐`。

至少执行：

- `git diff --check`
- `python scripts/check-reader-ux.py`
- `python -m pytest scripts/test_reader_ux.py -q`
- stage template、strict anchors、anchor slug parity、mirror parity、locale links
- zh-Hans 用语、OpenCC、image locale、duplicate repositories
- freshness gate 与相关单元测试
- `python scripts/build-docs-tree.py`
- `python -m mkdocs build`

人工确认三语均符合：核心 icon 存在；核心词首次粗体且意思一致；不展开仍知道下一步；A1／A2／A3 的资源数量、分组、URL 与评分一致；CLI-1、CLI-5、CLI-9 的第一个动作可直接复制；OpenCode V2 不再沿用旧 fallback；没有会自然变旧的 GitHub stars 数字。

## Stack 与发布

分支 `codex/track-a-reader-ux` 以 PR #146 的 commit `11a83b82` 为基底。完成后 PR base 指向 `codex/stage02-core-definitions`。不合并、不删除远端或本机分支；等用户明确允许后才按 stack 顺序处理。
