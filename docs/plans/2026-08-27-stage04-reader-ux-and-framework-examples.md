# Stage 04 Agent 框架阅读体验与范例现代化 Implementation Plan

> **For Codex:** REQUIRED SUB-SKILL: Use `writing-plans` to keep this plan current, then execute each task through the repository review and verification gates.

**Goal:** 让第一次接触 Agent framework 的读者，不展开任何选单也能分清 workflow、agent、framework 与 orchestration，选出合适路线并开始第一题；同时把三语框架资料与五组可执行范例更新到 2026-08-27 的官方现况。

**Architecture:** 使用两层 stacked PR。PR 04A 只处理三语教材、概念图、事实包、资源表与阅读体验 gate；PR 04B 叠在 04A 上，只处理五个范例资料夹、依赖、双路径与测试。每层独立 review、commit、push、开 PR，未经用户明确同意不合并、不清理。

**Tech Stack:** Markdown、MkDocs、Python 3.11、LangGraph 1.x、CrewAI 1.x、Smolagents 1.x、Pydantic AI 2.x、OpenAI Python SDK 3.x、Anthropic Python SDK 1.x、PyYAML、pytest、Pillow。

---

## 状态与边界

- 查核日期：`2026-08-27 UTC`。
- 04A 进度：Task 1–4 已完成；Task 5 第一次 review 挡下 Stage 7／8 同源过时主张、干净 checkout 未先装 requirements、简中 switcher 与台湾用语，旧 fingerprint 已作废。修正后正在重跑 gate 与第二次 review。
- 目前三语未展开可见字符：繁中 `5,230`、英文 `10,190`、简中 `5,244`；各自上限只多 `50` 字。
- 目前三语皆为 `8` 个关闭 `<details>`、`0` 个预设展开；18 笔资源与 `4／6／4／3／1` rowgroup、35 个外部 URL 和五题练习均通过 reader-UX parity。
- Image 2.0 已产生并人工检查三张同构亮色图：`agent-framework-choice-map.png`、`.en.png`、`.zh-Hans.png`。
- Staging 前复查：GitHub API 时间为 `Thu, 27 Aug 2026 21:15:53 GMT`；PyPI 仍为 LangGraph `1.2.11`、CrewAI `1.15.18`、Smolagents `1.26.0`、Pydantic AI `2.35.1`、Agent Framework `1.15.0`、Strands Agents `1.54.0`、Deep Agents `0.7.9`、AutoGen AgentChat `0.7.5`。
- 本机证据：reader UX 9 pages × 3 locales、strict anchors、mirror、locale、Hans、image、duplicate repo、freshness、298-link snapshot 与 MkDocs build 通过；`python -m pytest scripts -q` 为 `319 passed`。英文 Stage 5.5 旧 fragment 在本轮被 gate 挡下并已修正。
- PR 04A branch：`codex/stage04-reader-ux`。
- PR 04A base：`codex/stage02-prompt-map`（PR #150）。
- PR 04B branch：完成 04A 后建立 `codex/stage04-example-hardening`，base 指向 04A。
- 04B 候选已完成五个 current-major 范例与三语 README。每个资料夹都用独立 Python 3.11 环境验收；干净的 Exercise 2 环境实际抓出并修正 `crewai[anthropic]` extra 遗漏，五组 `pip check` 与 11 个直接执行的离线入口均通过。
- CodeAct 的离线测试已验 AST allowlist、JSON tool 边界、loopback 控制埠与 Docker 资源限制；`network_mode="none"` 会切断 Smolagents 的 host → Jupyter 控制通道，而 internal bridge 在现行 Docker 也不能可靠支援这条 published-port 路径。因此范例使用一般 bridge、只把控制埠绑到 `127.0.0.1`，并明说容器仍可能连网、不是 production sandbox。另增 `test_docker_smoke.py` 实测 executor 与实际 port binding；本机 Docker client 存在但 daemon 未启动，因此不宣称 live 容器已跑过。
- 主工作区有 Claude 的 `stages/01-llm-basics.md` 修改；本计划只使用隔离 worktree，不切换、不覆盖。
- 本次不修改 Stage 05 正文。只允许修正 Stage 07／07.5／08 指向 Stage 04 的既有 anchor 或同源过时叙述；若能保留原 anchor，就不改后续章节结构。
- 不合并 PR、不删 branch、不清 worktree。只有用户明确说可以合并时才执行安全合并流程。

## 已确认的大问题

### 阅读形状

- 三语页面都是 `0` 个 `<details>`；时间、先备知识、三份必读、四象限、五种 multi-agent pattern、Claude Code 比较、tool pattern、五题练习与 18 笔专案同时展开。
- 繁中约 `17,386` 字符、英文约 `28,013`、简中约 `18,948`；初学者看不到“现在先做哪一步”。
- 没有第一题前的可见核心词区。页首叫读者自行查 glossary，`orchestration`、`state`、`checkpoint`、`handoff`、`HITL` 等词先出现才解释。
- `📌`、`📚`、`🛠`、`🎯`、`✅` 路标目前存在，重整时必须保留。
- Stage 03 已有六题，Stage 04 仍写成“跑完全部 5 个 hello-X projects”。
- `async Python` 被写成硬性门槛，但本章第一轮练习不需要读者先精通 async；应改成“之后会有帮助”，并提供可跳过的补充。

### 事实与定位

- “Anthropic 与 Cognition 说 90% 用例不该用 multi-agent”没有来源支持。Anthropic 的 `90.2%` 是特定 research eval 的相对提升，不是一般用例比例。
- “multi-agent 通常 3–10× token”不是通则。Anthropic 只报告其 Research 系统约使用 chat 的 `15×` tokens，并明说结果依任务而异。
- “平行就会 wall-clock 1/N”忽略最慢分支、整合、重试与 rate limits。
- `tools <20–30`、`>30 tools` 是没有官方依据的硬门槛；应改成看工具描述是否塞满 context、选错率是否上升，再用 eval 决定。
- “进阶 tool patterns 都需要 framework”不正确。Framework 可以减少重复程序，但 raw SDK 也能做 routing、composition 与 retrieval。
- CrewAI 已支援 Flow persistence、resume 与 human feedback；“长 workflow 没 checkpointing”已过时。
- OpenAI Swarm 官方 README 已明说由 Agents SDK 取代，只适合教育用途，不能再给 production 星等。
- Microsoft Agent Framework 已在 `2026-04-02` 发布 Python `1.0.0` stable，现有内容仍把它写成刚合并的后继概念。AutoGen 与 Semantic Kernel 仍可用，但 Microsoft 已提供迁移到 Agent Framework 的正式指南。
- OpenAI Agents SDK 的 Sandbox Agents 是 beta；不能写成“production coding agent 首次 architecturally sound”这类没有可验证标准的结论。
- Strands 旧 repo `strands-agents/sdk-python` 已导向 `strands-agents/harness-sdk`。
- Deep Agents 现行 PyPI 是 `0.7.9`，不是页面写的 `0.6.12`；它的官方定位是 agent harness，不只是一般 framework。
- Pydantic AI 已到 `2.35.1`，有 multi-agent 与 harness 文件；“较新、只做 typed output”的描述太窄。
- Eve 是 `2026-06-17` 开放 public preview，应清楚标示 Preview，不把新专案当成成熟预设。
- 18 笔表格使用空白储存格假装合并，且混入 GitHub stars。编辑星级要保留，人气星数要移除。

### 可执行范例

- 五份 requirements 都排除目前 major：LangGraph `<1.0`、CrewAI `<1.0`、Pydantic AI `<2.0` 等。
- 2026-08-27 PyPI 查核：`langgraph 1.2.11`、`crewai 1.15.18`、`smolagents 1.26.0`、`pydantic-ai 2.35.1`、`pydantic 2.13.4`、`litellm 1.98.0`。
- CrewAI `1.15.18` 要求 Python `>=3.10,<3.14`；本机 Python 3.14 不能作为它的验收环境。本层统一用 Python 3.11 clean venv。
- 若框架 API 改变，部分测试会打印“跳过”后成功；这会把破坏变成绿灯，必须改成真正失败。
- 练习 3 的 `starter_anthropic.py` 只是概念文字，不是可执行 Anthropic Path B。
- 五题都必须符合 repo contract：Ollama Path A、Anthropic Path B、双离线 mock tests、明确预算、至少两个自我验证 assert。

## 读者不展开选单时看到的主线

1. 一句话问题：framework 像积木盒，帮你少写重复程序；不是每个任务都需要它。
2. `📌` 四个可验证学习目标。
3. `🧩` 八个主核心词，第一次可见教学使用粗体：
   - **Framework（框架）**
   - **Workflow（工作流程）**
   - **Agent（代理程序）**
   - **Orchestration（编排）**
   - **State（状态）**
   - **Checkpoint（检查点）**
   - **Handoff（交接）**
   - **Human-in-the-loop（HITL，人在回圈中）**
4. 一张亮色三语概念图：固定路线／动态路线 × 单一 agent／多个 agent；箭头最后进入“先用最简单能完成任务的形状”。
5. 一张短版选择表：raw SDK、LangGraph、CrewAI、OpenAI Agents SDK、Microsoft Agent Framework 各适合什么。
6. 五种协作 pattern 的名称与一句话用途。**Supervisor** 与 **Worker** 在第一次出现时另外粗体解释。
7. `📚` 必修阅读标题与一句阅读目的；完整连结清单收合。
8. `🛠` 五题的标题、既有 anchor、成果、第一个可复制指令与预算提醒。
9. 练习 4 前明确解释 **CodeAct**；练习 5 前明确解释 **Type-safe**，并提醒 Stage 03 的 Structured Output。
10. `🎒` 一个推荐小专案：有人工批准的研究摘要工作流。
11. `🎯` 精选 Projects 标题与一个推荐入口；完整 18 笔表格预设收合。
12. `✅` 短版自我检查与 Stage 05 入口。

## 预设收合内容

- 时间、先备知识、Python 版本、环境与完整预算公式。
- 四份必修阅读与建议顺序。
- workflow／agent × single／multi 的完整四象限说明。
- Anthropic／Cognition 的 multi-agent 取舍与限制。
- 五种 pattern 的完整比较、论文、Claude Code subagent 对照。
- Dynamic tool selection、tool composition、tool-augmented retrieval 的深度说明。
- 五题完整程序、Path A／Path B、macOS/Linux 替代指令与排错。
- 18 笔框架／harness／基础设施表。
- 历史与迁移说明：OpenAI Swarm、AutoGen、Semantic Kernel。

所有 `<details>` 预设关闭；不使用 `open`。可被其他页面深连结的 heading 留在外面，必要时加稳定 HTML anchor。

## 18 笔资源表

保留现有 18 笔与编辑评分，但把分类改成真正的 HTML rowgroup。三语 URL、顺序、状态与评分完全一致。

| 分组 | 笔数 | 定位 |
|---|---:|---|
| Production orchestration | 4 | LangGraph、Semantic Kernel、Agno、Microsoft Agent Framework |
| 快速雏形／多 Agent | 6 | CrewAI、AutoGen、OpenAI Agents SDK、Deep Agents、Swarm、Strands |
| 特殊路线 | 4 | Smolagents、Pydantic AI、Letta、Eve |
| 特化 | 3 | LlamaIndex、AgentScope、LangChain |
| 基础设施 | 1 | LiteLLM |

固定 `rowspan`：`4／6／4／3／1`，总和 `18`。OpenAI Swarm 只保留教育评分，不再列 production 星等。AutoGen、Semantic Kernel 的评分可保留，但用途栏必须写现行／迁移定位。所有 `★ 39k+` 类数字移除。

## 2026-08-27 官方事实包

资料优先顺序：正式文件／release notes → 官方 repository／PyPI → 原始论文。第三方比较文不证明版本、可用性或 production 定位。

1. [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)：workflow 是预先定义的 code path；agent 由模型动态决定过程。先用最简单可行方案，framework 可能遮住 prompt 与 response。
2. [Anthropic — Multi-agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system)：适合 breadth-first、可平行的研究；特定系统约使用 chat `15×` tokens。共享 context、强依赖任务与多数 coding 工作不一定适合。
3. [Cognition — Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents)：主要风险是 context fragmentation；文章没有“90%”通则。
4. [LangGraph Overview](https://docs.langchain.com/oss/python/langgraph/overview)、[Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)、[Workflows and Agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)：LangGraph 是低阶 orchestration runtime；checkpoint 支援 persistence、HITL、fault tolerance 与 time travel。
5. [CrewAI Flows](https://docs.crewai.com/en/concepts/flows)：Flows 支援 persistence、resume 与 human feedback；删除“没有 checkpointing”说法。
6. [OpenAI Agents SDK orchestration](https://openai.github.io/openai-agents-python/multi_agent/)、[handoffs](https://openai.github.io/openai-agents-python/handoffs/)、[tracing](https://openai.github.io/openai-agents-python/tracing/)：manager-as-tools 与 handoff 是不同模式；SDK 内建 tracing。
7. [OpenAI Sandbox Agents](https://openai.github.io/openai-agents-python/sandbox/guide/)：Sandbox Agents 是 beta；隔离边界、manifest、session 与 approval 分层描述。
8. [OpenAI Swarm](https://github.com/openai/swarm)：官方标示 experimental／educational，已由 Agents SDK 取代。
9. [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/)、[Migration Guide](https://learn.microsoft.com/en-us/agent-framework/migration-guide/)：Python `1.0.0` 于 2026-04-02 stable；官方提供 AutoGen／Semantic Kernel 迁移路径。
10. [AutoGen](https://microsoft.github.io/autogen/)：现行 package 是 `autogen-agentchat 0.7.5`；旧 0.2 tutorial 不可当现行 API。
11. [Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview)：官方定位是建在 LangGraph 上的 agent harness，包含 planning、filesystem、subagent、memory、permissions 与 HITL。
12. [Strands Agents](https://strandsagents.com/docs/user-guide/sdk/quickstart/overview/)：Python／TypeScript SDK；canonical monorepo 是 `strands-agents/harness-sdk`。
13. [Smolagents](https://huggingface.co/docs/smolagents/index)、[secure code execution](https://huggingface.co/docs/smolagents/tutorials/secure_code_execution)：CodeAgent 执行模型产生的程序，必须清楚说明本机执行风险与 sandbox 选项。
14. [Pydantic AI Agent](https://pydantic.dev/docs/ai/core-concepts/agent/)、[Output](https://pydantic.dev/docs/ai/core-concepts/output/)、[Multi-agent](https://pydantic.dev/docs/ai/guides/multi-agent-applications/)：typed output 使用 schema／validation，validation failure 可以重试，但不能保证答案语意正确。
15. [Agno](https://docs.agno.com/)：目前定位是 AgentOS 平台，原生支援 agents、teams、workflows，也能包装其他 framework。
16. [Vercel Eve](https://vercel.com/blog/introducing-eve)：filesystem-first TypeScript durable-agent framework，2026-06-17 public preview，包含 durability、sandbox、HITL、subagents 与 evals。
17. GitHub repository snapshot：18 笔 repo 的 canonical URL、archived、last push、release 与 license 在 staging 前重扫；API `NOASSERTION` 只代表 GitHub 无法分类，不能直接宣称没有授权。
18. PyPI JSON：所有教学范例依赖在 04B staging 前再查一次；版本变动就更新 requirements、三语日期与 review fingerprint。

## Task 1：建立 Stage 04 事实与锚点基线

**Files:**

- Inspect: `stages/04-agent-frameworks.md`
- Inspect: `stages/04-agent-frameworks.en.md`
- Inspect: `stages/04-agent-frameworks.md`
- Inspect: `stages/07-multi-agent-production*.md`
- Inspect: `stages/07.5-advanced-agentic-concepts*.md`
- Modify: `scripts/freshness-models.yml`

**Steps:**

1. 记录三语可见字数、heading、anchor、URL、资源顺序与评分。
2. 扫描所有指向 Stage 04 fragment 的 inbound links。
3. 保留三组既有 canonical anchor：四象限、何时需要 multi-agent、精选 Projects。若 heading 改写，放相同语系的显式 `<a id="...">`。
4. 在 `freshness-models.yml` 加入 `stage04_fact_pack` 与 `verified_pages`：scope 固定为 `frameworks,releases,maintenance,licenses,security`，`max_age_days=90`。
5. 重新执行 freshness tests，先让缺 marker 的预期失败证明 gate 已覆盖 Stage 04，再进入正文修改。

## Task 2：先完成繁中 Stage 04 主线

**Files:**

- Modify: `stages/04-agent-frameworks.md`
- Modify: `stages/DESIGN.md`
- Modify: `scripts/reader-ux-pages.yml`

**Steps:**

1. 把时间、进入条件与环境放进第一个关闭 `<details>`。
2. 保留四个可衡量目标，修正 Stage 03 六题与 async 门槛。
3. 在第一题前新增八个可见核心词；每词回答“是什么、像什么、这章拿来做什么、限制”。
4. 加入短版选择表与五种 pattern；删掉假门槛和假精确数字。
5. 把必修阅读改成官方来源；heading 与目的可见，连结清单收合。
6. 五题保留原 heading／anchor，加入一句成果、可复制 PowerShell 指令与预算提醒。完整步骤连到同语系 example README 并收合。
7. 加入推荐小专案、短版 self-check 与 Stage 05 入口。
8. 把 18 笔表转成五个 `<tbody>`、真实 `rowspan=4/6/4/3/1`，保留评分、移除 GitHub stars、修正现况与 canonical URL。
9. 加入可见查核日期与三语共用 freshness marker。
10. 在 DESIGN 写下 Stage 04 固定主线、核心词、图、五题、18 笔 rowgroup、历史框架标示与两层 PR 边界。
11. 在 reader-UX YAML 先只设定繁中候选结构，执行 targeted gate；完成三语前不宣称 parity 通过。

## Task 3：生成并人工检查三语亮色概念图

**Files:**

- Add: `resources/diagrams/agent-framework-choice-map.png`
- Add: `resources/diagrams/agent-framework-choice-map.en.png`
- Add: `resources/diagrams/agent-framework-choice-map.zh-Hans.png`
- Modify: `stages/04-agent-frameworks*.md`

**Steps:**

1. 使用 Image 2.0 生成同构亮色图，不放版本、价格、stars 或没有通则的数字。
2. 图中只使用正文已先解释的词：Workflow、Agent、Single、Multi、Orchestration、Checkpoint、Handoff、HITL。
3. 三张各用正确语系；繁中／简中不得混字，英文不得混入中文句子。
4. 逐张用原尺寸检查文字、箭头、对比、裁切与字形。
5. 三语 Markdown 各自使用正确图档与在地化 alt text；图片不能取代可搜寻正文。
6. 执行 image locale gate 与三语 MkDocs build。

## Task 4：建立英文与简中镜像

**Files:**

- Modify: `stages/04-agent-frameworks.en.md`
- Modify: `stages/04-agent-frameworks.md`
- Modify: `scripts/reader-ux-pages.yml`

**Steps:**

1. 以繁中定稿为 canonical，逐段翻译，不用机械繁简转换取代内容审查。
2. 锁住八个核心词的 concept ID、顺序、用途与限制。
3. 锁住五题 heading、成果、PowerShell 指令、预算公式、官方 URL、18 笔表格与评分。
4. 确认历史／Preview／迁移状态三语一致。
5. 在 `reader-ux-pages.yml` 正式加入 Stage 04：
   - visible section order
   - `max_open_details: 0`
   - 八个 core terms
   - 五题 heading／anchor
   - `resource_group_rowspans: [4, 6, 4, 3, 1]`
   - ordered URL、URL/rating、日期／状态 literals parity
6. 字数上限只比实测各多 50 字，不先猜一个宽松上限。

## Task 5：PR 04A 验证、review 与未合并 PR

**Files:**

- Modify: `CHANGELOG.md`
- Modify: `docs/plans/2026-08-27-stage04-reader-ux-and-framework-examples.md`
- Potentially modify: `scripts/repository-freshness-snapshot.json`

**Steps:**

1. staging 前重新查官方 docs、PyPI 与 18 笔 repo metadata；变动就更新三语与 fact pack。
2. 对最终 diff 更新 CHANGELOG，日期取 GitHub API UTC，不凭记忆。
3. 执行：
   - `git diff --check`
   - `python scripts/check-reader-ux.py`
   - strict anchors、anchor slug parity、mirror parity、locale links、Hans、image locale、duplicate repos、freshness strict gate
   - `python -m pytest scripts -q`
   - `python scripts/build-docs-tree.py`
   - `python -m mkdocs build`
   - 英文／简中 MkDocs build
4. 人工验收：不展开能选路线、开始第一题、看懂成功条件；重要词没有被收合或删除。
5. 逐档 `git add <path>`；列出 expected file freeze list，断言 staged count 完全相符。
6. 记录 staged tree/fingerprint，执行一次独立 `code-reviewer`。
7. reviewer 后任何修改都重新跑相关 gate、重新 stage、重新 fingerprint、重新 review。
8. commit：`content(stage4): make framework choices clear`。
9. push 并开 PR，base 指向 PR #150 的 branch；等待 checks 全绿后停下，不合并。

## Task 6：建立 PR 04B 范例层

**状态：完成候选实作。** 保留五份原有深度阅读与延伸段落，没有再接受 delegate 的过度压缩稿；requirements、双路径、行为测试、三语 PowerShell／macOS/Linux 指令、成本公式与安全边界已同步。等待 Task 7 的全站 gate、独立 review、commit 与未合并 stacked PR。

**Files:**

- Modify: `examples/stage-4/01-same-agent-two-frameworks/**`
- Modify: `examples/stage-4/02-multi-agent-roles/**`
- Modify: `examples/stage-4/03-graph-workflow/**`
- Modify: `examples/stage-4/04-codeact-vs-json-tool/**`
- Modify: `examples/stage-4/05-typed-agent/**`
- Modify: `examples/README*.md`
- Add or modify: `scripts/test_stage04_examples.py`
- Modify: `stages/DESIGN.md`
- Modify: `resources/style-guide*.md`
- Modify: `CHANGELOG.md`
- Modify: this plan

**Steps:**

1. 从 04A head 建立 `codex/stage04-example-hardening` 隔离 worktree。
2. 用 Python 3.11 建 clean venv；重新查 PyPI，requirements 锁 current major，不锁死 patch。
3. 每题提供：
   - `starter.py`：Ollama Path A
   - `starter_anthropic.py`：Anthropic Path B
   - `test.py`：Path A offline mock
   - `test_anthropic.py`：Path B offline mock
   - 三语 README：PowerShell first、macOS/Linux 收合、成本公式、查核日、成功输出、安全提醒
4. 练习 1：同一任务用 LangGraph 与 CrewAI；比较抽象和 trace，不用行数宣称胜负。
5. 练习 2：CrewAI 角色协作；输入、handoff 结果与停止条件可观察。
6. 练习 3：LangGraph branching、checkpoint 与 HITL；Anthropic path 必须真的可执行，不保留概念 placeholder。
7. 练习 4：Smolagents CodeAct 与 JSON tool；模型生成 code 视为不可信，只在明确 sandbox／受限 mock 中执行，不能直接 `exec` 任意输出。
8. 练习 5：Pydantic AI `output_type`／validation；验证外形不代表语意正确，加入不合法 confidence 与 sources regression。
9. 所有 starter 加最小权限、有限回圈／timeout、明确错误；每档至少两个自我验证 assert。
10. 移除所有“API 变了就 skip”分支；不支援的 API 必须让测试失败。
11. `scripts/test_stage04_examples.py` 锁住五资料夹、十个入口、requirements major、Python 范围、model ID、PowerShell、成本、查核日期、双路径与 README URL parity。
12. 在 clean venv 安装每组 requirements，逐一执行十个 mock test 入口；不能只靠 pytest collection，避免同名 `test.py` 冲突。

## Task 7：PR 04B 验证、review 与未合并 PR

**状态：进行中。** 五个独立 clean-env installs、`pip check`、11 个离线入口、compileall、Stage 4 结构 gate、323 个 scripts tests、locale／Hans／mirror／freshness 检查与三语 MkDocs build 已通过；只剩 staged fingerprint、独立 reviewer、commit 与未合并 stacked PR。

1. 执行 04A 全套内容 gate，再加：
   - clean Python 3.11 dependency installs
    - 十一个 Stage 04 offline mock entrypoints
   - starter `ast.parse`
   - `scripts/test_stage04_examples.py`
2. 重新查 PyPI、Anthropic model ID 与价格；三语 README 同步。
3. 对最终 diff 写 CHANGELOG，逐档 stage，断言 freeze list 和 count。
4. 稳定 staged diff 执行一次独立 `code-reviewer`；修正后旧 ack 作废。
5. commit：`fix(stage4): modernize framework examples`。
6. push 并开 stacked PR，base 指向 PR 04A branch；等待 checks 全绿后停下，不合并。

## 验收标准

- 三语 `0` 个预设展开 `<details>`。
- `📌`、`📚`、`🛠`、`🎯`、`✅` 在可见主线。
- 八个主核心词在第一题前可见、第一次教学使用粗体、三语顺序一致。
- Supervisor、Worker、CodeAct、Type-safe 在第一次可见使用时粗体并有白话定义。
- 五题 heading、anchor、成果、第一步与预算提醒可见。
- 不再出现 `90% use cases`、通用 `3–10×`、`wall-clock 1/N`、`tools >30` 等假通则。
- CrewAI persistence、Swarm replacement、Microsoft Agent Framework stable／migration、Sandbox beta、Strands canonical repo 等资讯正确。
- 18 笔资源、18 个 URL、五个 `<tbody>`，rowspan `4/6/4/3/1`；三语 URL、状态与评分一致。
- 所有 volatile GitHub stars 移除；编辑星级保留。
- 三张亮色概念图同构、三语在地化、原尺寸人工检查通过。
- freshness marker 三语同日、同 scope、同 canonical，fact pack 有官方 URL。
- 五个范例各有真正的 Ollama／Anthropic 路径与两个 offline tests；没有 placeholder 或 API-drift skip。
- CrewAI 用 Python 3.11 验收，不把 Python 3.14 不相容误判成框架程序错误。
- 生成程序码不在 host 上无限制执行；高风险操作有 sandbox／allowlist／HITL 边界。
- 04A 与 04B 各自可回溯、各自 review、各自开 PR；未经许可不合并、不清理。

## 刻意不做

- 不把 18 个 framework 都做成教学；本章教选择与五个代表练习，深度导向官方 docs。
- 不用 benchmark 或 GitHub stars 宣称哪个“最强”。
- 不把 multi-agent 当成预设，也不把 single-agent 说成落后。
- 不在 Stage 04 重写 Stage 05 Claude Code subagent、Stage 06 memory 或 Stage 07 production 全章。
- 不在同一 PR 混入 Stage 05 正文、README 全站重整或其他章节的资源汰换。
