# Stage 05 Claude Code 生态阅读体验与范例现代化 Implementation Plan

> **For Codex:** REQUIRED SUB-SKILL: Use `writing-plans` to keep this plan current, then execute each task through the repository review and verification gates.

**Goal:** 让第一次接触 Claude Code 的读者，不展开任何选单也能分清 `CLAUDE.md`、Skill、MCP、Hook、Plugin、Subagent、Worktree 与 Agent SDK，知道下一步该用哪一个，并能直接开始第一个安全练习；同时把三语事实、资源与既有 skill 范例更新到 `2026-08-28 UTC` 的官方现况。

**Architecture:** 使用两层 stacked PR。PR 05A 处理 Stage 05 三语教材、概念图、事实包、资源表、reader-UX gate，以及 reviewer 证明会让读者点出去立刻看见矛盾的直接相依术语；PR 05B 叠在 05A 上，只处理 `tool-calling-tutor` 与范例验收。两层各自 review、commit、push、开 PR；未经用户明确同意，不合并、不删 branch、不清 worktree。

**Tech Stack:** Markdown、MkDocs、HTML `details`／`table`、Python 3.11、PyYAML、pytest、Pillow、Anthropic Claude Code 官方文件、MCP `2026-07-28` specification、Claude Agent SDK。

---

## 状态与边界

- GitHub API UTC：`Fri, 28 Aug 2026 00:46:54 GMT`。
- 隔离 worktree：`C:/Users/wenyu/.codex/worktrees/awesome-agentic-ai-zh/stage05-reader-ux`。
- 05A branch：`codex/stage05-reader-ux`。
- 05A base：`b062e2e3d0fe2654d1cc392d1a9d31bf6cdc3324`，也就是未合并 PR #154 的 head。
- 主工作区仍只有 Claude 的 `stages/01-llm-basics.md` dirty change；本计划不切换、不覆盖该工作区。
- 基线：`python -m pytest scripts/test_reader_ux.py scripts/test_freshness.py -q` 为 `67 passed`。
- 本次只改 Stage 05 与直接依赖。Stage 06 之后另开 stacked PR，不在本层顺手改写。
- 既有 Stage 05 深连结优先保留。标题必须更名时，先扫全 repo 引用，并留下稳定 legacy HTML anchor。
- 不把 OpenRouter、Pi、OpenCode 重写一遍。Stage 05 只用一个短框说清：OpenRouter 是 Router，Ollama 是 Local runtime，Claude Code／OpenCode／Pi 是 Coding agent／harness；完整选择导回 A1。

## 唯读诊断

### 阅读形状

- 三语各有 `74` 个 H2–H4 heading、`124` 个外部连结，却只有 `1` 个关闭 `<details>`、`0` 个预设展开。
- 原始非空白字符约为：繁中 `54,127`、英文 `80,263`、简中 `54,600`。时间、八个子章、长表格、两组 prompt、完整资源与所有练习同时摊开。
- 章首先出现 7-layer、3 disciplines、两条 track、跨 CLI 表，再到第一个练习；初学者很难回答“我现在先做什么”。
- `📌`、`📚`、`🛠`、`🎯`、`✅` 路标与 5.1–5.8 heading 都要保留；重要名词不能因渐进式揭露而删除。
- 35 个五星编辑评分要保留；16 个 `★ 89k+` 类 GitHub stars 数字要移除。
- Skills 与 Plugins 推荐表以空白栏假装合并分类，需改为真正的 `<th scope="rowgroup" rowspan="N">`。

### 已确认需修正的事实

- “Claude Code 只需要 Anthropic API／OAuth”不完整。官方同时支援 Anthropic、Amazon Bedrock、Google Vertex AI 与 Microsoft Foundry；仍不能把任意本机模型当成官方支援路径。
- `.claude/commands/` 已并入 Skills 的相容层；新教学应先教 `.claude/skills/<name>/SKILL.md`，再把 commands 写成 legacy-compatible 路径。
- `CLAUDE.md`、Rules、Skills 的载入方式不同；`@path` import 只改善组织，不会减少启动时 context。现有 prompt 把这两件事混在一起。
- Subagent 现行工具名称是 `Agent`，不是教学内多处写的 `Task tool`。官方内建主清单是 Explore、Plan、general-purpose；`frontend-developer`、`code-reviewer` 不能写成普遍内建。
- Agent teams 是 experimental 且预设关闭；agent view 是 research preview；worktree 是文件隔离，不是 agent 协调。三者不能混成同一层成熟功能。
- Staging 前二次查核时，官方已刊出 `Dynamic workflows` 文件；5.6 因此改教 script-driven orchestration、Subagent、agent view、agent teams、Worktree 与 `/batch` 分工。旧 `Opus 4.8` 绑定仍不成立，原 5.6 anchor 只保留为 legacy alias。
- `claude-agent-sdk-python` 是 Agent SDK client／wrapper，SDK 套件会带 Claude Code runtime；不能要求读者在 Python wrapper 的 `_internal/client.py` 找出完整 Claude Code LLM loop。5.7 改为读官方 agent-loop 说明，source reading 仅作选修。
- MCP `2026-07-28` stateless core、MRTR、extensions 与至少 12 个月 deprecation window 有官方依据；初学主线只留“MCP 是共用插座”与 Tools／Resources／Prompts，迁移细节收合。
- Hook 的 exit code 2 不是所有 event 都同样阻挡；必须按官方 event matrix 描述。

### 图像诊断

- `claude-architecture-map*` 把教学选择画成固定 7-layer 真理，混用繁中／英文，且漏掉现行 Worktree、Agent view 与 Agent SDK 边界。
- `subagent-4-stage-flow*` 把 `Task tool`、`Agent(subagent_type=...)` 与“新 subprocess”画成通则，与现行官方 `Agent` tool／context 说明不一致。
- `subagent-vs-skill*` 仍写“Skill 没回传”“Skill 预设用主 session 全部工具”等过度简化结论。
- 三组旧图只被 Stage 05 三语引用，没有产生器。05A 先保留 git history，再以一张亮色、三语同构的“Claude Code 扩充工具选择图”取代；删图前再次扫引用。

## 读者不展开选单时看到的主线

1. 一句话目的：Claude Code 像会使用文件与终端机的助手；这章教你怎么给它规则、工具与安全边界。
2. `📌` 四个可验证学习目标。
3. `🧩` 九个可见核心词；名称第一次出现时加粗，并各有白话定义、生活比喻与本章用途：
   - **Claude Code**
   - **CLAUDE.md**
   - **Skill（SKILL.md）**
   - **MCP（Model Context Protocol）**
   - **Hook**
   - **Plugin／Marketplace**
   - **Subagent**
   - **Worktree**
   - **Claude Agent SDK**
4. 一张亮色三语概念图，依问题选零件：每次都要知道 → CLAUDE.md；需要时才读 → Skill；接外部服务 → MCP；事件到时自动检查 → Hook；隔离工作 → Subagent／Worktree；打包分享 → Plugin；嵌入程序 → Agent SDK。八张卡不使用 1–8 编号，避免暗示固定安装顺序。
5. 一张短版“我该用哪个”表，避免再用任意 7-layer 当绝对架构。
6. `🚪` 两条阅读路线：Track A 只读 5.1–5.4 的使用方式；Track B 再读 5.5–5.8 的内部与 SDK。
7. `📚` 必修阅读标题与一句阅读目的；完整官方连结预设收合。
8. `🛠` 一个串起 5.1–5.5 的主专案：在示范 repo 写最小 CLAUDE.md、Skill、只记录且不阻挡的 Hook、受限 MCP，再用一个 Subagent 检查结果。每步可单独停下。
9. 5.1–5.8 heading、既有 anchor、每节一句成果与最短入口保持可见；深入表格、完整语法、prompt 与排错收合。
10. `🎯` 精选 Projects 标题与每节一个推荐入口；完整表格预设收合。
11. `✅` 短版自我检查与 Stage 06 入口。

## 预设收合内容

- 时间、安装、帐号、认证、provider、预算与权限提醒。
- 5.1–5.8 的完整学习目标、必修阅读、语法、范例、排错与完整资源。
- CLAUDE.md／SKILL.md 的 audit 与 generation prompts；prompt 本身保留可直接复制，不要求先抄进空白档。
- MCP `2026-07-28` 的 stateless、MRTR、extensions 与 migration 说明。
- Hook 完整 event／exit behavior。
- Skills、Plugins、MCP、Subagents 的完整推荐表与五星评分。
- Agent teams、agent view、worktrees、`/batch` 的成熟度与选用细节。
- Agent SDK 的 Python／TypeScript quickstart、provider 与 secure hosting 补充。

所有 `<details>` 预设关闭，不使用 `open`。heading、anchor、成果与第一步不得藏入 `<details>`。

## 05A 文件责任

- `stages/05-claude-code-ecosystem.md`
- `stages/05-claude-code-ecosystem.en.md`
- `stages/05-claude-code-ecosystem.md`
- `resources/diagrams/claude-code-extension-map.png`
- `resources/diagrams/claude-code-extension-map.en.png`
- `resources/diagrams/claude-code-extension-map.zh-Hans.png`
- 删除只由 Stage 05 使用的 9 个旧图：`claude-architecture-map*`、`subagent-4-stage-flow*`、`subagent-vs-skill*`
- `stages/DESIGN.md`
- `scripts/reader-ux-pages.yml`
- `scripts/freshness-models.yml`
- `scripts/repository-freshness-snapshot.json`
- `scripts/test_stage05_content.py`
- `resources/style-guide.md`
- `resources/style-guide.en.md`
- `resources/style-guide.md`
- `docs/TESTING_PLAN.md`（只有测试清单需要新增时才改）
- `CHANGELOG.md`
- 本计划档。

独立 review 证明直接依赖仍教旧 `Task tool`、Stage 7.5 仍写错 Dynamic workflows 模型绑定，因此 05A 另纳入 `resources/agent-paradigms*`、`resources/glossary*`、`resources/subagent-advanced*`、`resources/subagent-cookbook*` 与 `stages/07.5-advanced-agentic-concepts*` 三语档。这是引用链修正，不是提前重写 Stage 7.5；所有文件逐一加入冻结清单，禁止 `git add .`。

全站资源选择规则同步写回 DESIGN 与三语 style guide：易变事实由现行官方文件、规格或 model card 证明，再用知名或广泛使用的代表 repo 提供动手路径。人气只用于找候选，不取代维护、License、安全、用途与限制查核；保留五星编辑推荐度，但不保存会自然变动的 GitHub stars 数字。Stage 05 的 repo 清单以 GitHub API 全量重扫，搬家的专案改用 canonical URL；全站 snapshot 同步覆盖 294 个实际引用。

## 05B 文件责任

- `examples/stage-5/tool-calling-tutor/` 三语 README、SKILL、三语 references 与 evals。
- 直接相依的 Agent tool／Dynamic workflows 术语已在 05A 修正；05B 只有在 `tool-calling-tutor` 的可执行验收真的需要时才再修改 cookbook／glossary，不制造无关混合 diff。
- 05B 必须独立建立 worktree／branch，叠在 05A commit 上，另做 review 与 PR。

## 官方事实包（05A）

查核日：`2026-08-28 UTC`。来源优先使用：

- Claude Code extension overview：`https://code.claude.com/docs/en/features-overview`
- CLAUDE.md／Rules／memory：`https://code.claude.com/docs/en/memory`
- Skills：`https://code.claude.com/docs/en/slash-commands`
- MCP：`https://code.claude.com/docs/en/mcp` 与 `https://modelcontextprotocol.io/specification`
- Hooks：`https://code.claude.com/docs/en/hooks`
- Plugins／marketplaces：`https://code.claude.com/docs/en/plugins`、`plugins-reference`、`plugin-marketplaces`
- Subagents：`https://code.claude.com/docs/en/sub-agents`
- 平行机制与 Worktree：`https://code.claude.com/docs/en/agents`、`https://code.claude.com/docs/en/worktrees`
- Dynamic workflows：`https://code.claude.com/docs/en/workflows`
- Agent SDK：`https://code.claude.com/docs/en/agent-sdk/overview`、`migration-guide`、`hosting`
- Model／provider：`https://code.claude.com/docs/en/model-config`
- MCP `2026-07-28` release：`https://blog.modelcontextprotocol.io/posts/2026-07-28/`

`scripts/freshness-models.yml` 新增 `stage05_fact_pack`，scope 固定为：

`claude-code,mcp,skills,plugins,subagents,workflows,agent-sdk,security`

三语 marker 完全一致，`max_age_days=90`。可见日期只在最相关的关闭资源区用 `<small>` 显示，不写永久性提醒。

## Task 1：冻结引用与元素落脚表

**Files:** read-only scan of Stage 05、resources、examples、scripts。

1. 扫描 5.1–5.8 anchors、跨页 deep links、三组旧图引用、examples、cookbook、glossary 与产生器。
2. 建立“保留／移动／合并／改写／历史化／删除”清单。
3. 对 35 个五星评分、所有 Project URL、5.1–5.8 heading、icon 与核心名词做数量基线。
4. 重跑：

```powershell
python -m pytest scripts/test_reader_ux.py scripts/test_freshness.py -q
```

## Task 2：完成繁中 canonical 05A

**Files:** `stages/05-claude-code-ecosystem.md`、`stages/DESIGN.md`。

1. 先重写可见主线与九个核心词。
2. 依 5.1–5.8 重排既有内容；不删核心概念，只把细节移进关闭 details。
3. 把 5.6 改成官方现行的平行工作／Dynamic workflows／Worktree 路径，留下含旧模型绑定文字的 anchor alias。
4. 把 5.7 改成官方 agent loop 阅读题，不再把 SDK wrapper 说成 Claude Code 完整 source。
5. Skills／Plugins 分组表改成 accessible HTML rowgroups；移除 16 个人气 stars，保留编辑评分。
6. 先跑繁中 anchor、Markdown 与 MkDocs build，才进行翻译。

## Task 3：产生并验收三语概念图

**Files:** `resources/diagrams/claude-code-extension-map*.png`，并删除 9 个旧图。

1. 使用 `imagegen` 产生亮底、清楚箭头、低文字密度的繁中图。
2. 以同一构图产生英文与简中，不更换步骤、数字或安全界线。
3. 以原尺寸人工检查三图文字、繁简、对比与箭头。
4. 再扫旧图引用，为零才删除。
5. 执行 image locale gate 与三语 MkDocs build。

## Task 4：完成英文与简中 mirror

**Files:** `stages/05-claude-code-ecosystem.en.md`、`.md`。

1. 以通过繁中 gate 的 canonical 为唯一语意来源。
2. 三语保留相同 heading／details／URL／评分／状态／日期／命令／安全限制。
3. 简中做自然在地化，不以删字取代翻译。
4. 复查每个 first-use term 都是粗体，且没有因翻译漏掉正确术语。

## Task 5：加入 reader UX 与 freshness ratchet

**Files:** `scripts/reader-ux-pages.yml`、`scripts/freshness-models.yml`、`scripts/test_freshness.py`、必要时 `docs/TESTING_PLAN.md`。

1. 锁定三语可见字符上限为实测值加 50。
2. 锁定 `max_open_details: 0`、details 精确数、5.1–5.8 可见 heading／anchor、九个核心词顺序、资源 URL／评分 parity、rowspan 分组与 forbidden stale literals。
3. 加 `stage05_fact_pack`、verified pages 与三语 marker 测试。
4. 把 `Opus 4.8` 绑定、`Task tool`、错误 built-in subagent、旧 stars、provider-only 说法，以及“prompt 只要出现 `workflow` 就会触发”列入 Stage 05 stale／forbidden checks；Dynamic workflows 只依现行官方文件教学，历史 anchor 例外只允许空 anchor。

## Task 6：三层验证

顺序不可颠倒：

1. 机器 gate。
2. 元素落脚审计。
3. 三语语意镜像比对。

至少执行：

```powershell
git diff --check
python scripts/check-stage-template.py
python scripts/check-anchors.py --strict
python -m pytest scripts/test_anchor_slug_parity.py -q
python scripts/check-mirror-parity.py
python scripts/check-locale-links.py
python scripts/check-hans-chars.py
python scripts/check-image-locale.py
python scripts/check-duplicate-repos.py
python scripts/check-reader-ux.py
python scripts/check-2026-freshness.py
python -m pytest scripts -q
python scripts/build-docs-tree.py
python -m mkdocs build
$env:LANG = 'en'; python -m mkdocs build
$env:LANG = 'zh-Hans'; python -m mkdocs build
```

人工验收：

- 不展开任何 details，读者仍能分清九个词并开始第一题。
- 5.1–5.8 全部可见，重要名词、icon、评分、URL 与 legacy deep links 都有落脚。
- 三语图同构且没有把推测画成事实。
- 日期位于小字／关闭区，没有“不代表永远”等赘句。
- `""`、`“”`、`「」` 只在语意需要或 code block 内出现，没有渲染空引号。

第一次独立 review 的 staged tree `0e1b455ebad305e267d67f5582b0bdb33718942d` 判定 FAIL，并使该 fingerprint 永久失效。修正项目固定为：Hook path 改用跨 PowerShell／POSIX 的 `command` + `args` exec form；Dynamic workflows 改教自然语言明确要求或 `ultracode`，并标出 v2.1.160／v2.1.203 边界；Agent SDK regression 以 fake async `query()` 实际送出 `AssistantMessage([TextBlock("ok")])` 并验证输出，不再只 compile 或比对字符串。修完后须重跑完整 gate、产生新 staged tree，再由独立 reviewer 复查。

## Task 7：Review、commit、push、开 05A PR

1. 逐档 `git add <path>`，冻结 staged file list，断言数量与清单完全一致。
2. 记录 index tree 与 binary staged fingerprint。
3. 对最终 staged diff 执行一次独立 `code-reviewer`。任何修改都使 ack 失效，必须重跑相关 gate、重新 stage、重新 review。
4. 使用 repository ack script；禁止 `--no-verify`。
5. Commit：

```text
content(stage5): clarify the Claude Code ecosystem
```

6. Push 并开 stacked PR，base 为 `codex/stage01-display-metadata`。
7. 等所有 checks 全绿，只回报状态；不 merge、不 cleanup。

## Task 8：建立 05B 范例强化层

**状态：进行中。** 05B 已从 05A 最终 commit `62ebc84` 建立独立 `codex/stage05-example-hardening` worktree。诊断确认 project-level `cp` 指令不可执行、翻译 SKILL 安装后的 `../references` 会失效、`evals.json` 不是 promptfoo config、skill discovery 不必一律重启，以及 references 保存多组无来源比例／成功率／固定省时数字。修正后仍保留四种症状、五步 schema 教学与三语深度，不用删概念换取精简。新增的 `anthropics/skills`／promptfoo 引用已触发 294-repo GitHub API 全量重扫与 snapshot 重建；25 个既有 canonical／license 硬错分属后续章节，本层不跨章偷修。

1. 从 05A commit 建 `codex/stage05-example-hardening` 与新 worktree。
2. 逐项验证 `tool-calling-tutor` 的 frontmatter、repository／installed reference paths、三语 references、eval schema、Path A／Path B 名称与目前 Stage 03 范例。
3. 修正过时模型、SDK shape、错误处理、硬编码 stars、不能执行的 promptfoo 设定或无证据成功条件。
4. 提供离线结构／行为测试；不把“人工看 JSON”当自动 eval，也不把 contract checker 说成 live model-quality eval。
5. 重跑完整 gates、独立 review、commit、push，开第二个未合并 stacked PR。

## 停止条件

- 任一官方来源与正文冲突：停止该段写作，先解决事实。
- Claude 同期修改碰到同档：整合最新上游，不覆盖；旧 fingerprint／review ack 作废。
- 零 checks、PENDING、空状态或 failure：停止，不 merge。
- 用户未明确说“可以合并”：只保留 OPEN PR 与 upstream branch。
