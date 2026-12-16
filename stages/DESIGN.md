# Stage 设计笔记

> 给 maintainer 的内部文件，不是读者面向的内容。
>
> 为什么是 8 个 stage、每个 stage 结构为什么这样切、动手练习 为什么必跑、self-check 怎么设计——这些设计决定的记录。

---

## 全站唯一学习顺序

- 共用基础：`Stage 0 → Stage 1 → Stage 2`。
- Track A 建议顺序：`A1 → A2 → Stage 5（只讀 Track A 核心 5.1–5.4）→ A3 → Stage 8`。
- Track B：`Stage 3 → Stage 4 → Stage 5 → Stage 6 → Stage 7 → Stage 7.5 → Stage 8`。
- Track A 做完 A3 就能开始 Capstone；Stage 8 建议完成，但不挡入场。

README、PROGRESS、CAPSTONE、章节页首、章末下一站与路线图必须使用同一顺序。先改可存取的文字与测试，再重画图片；图片不能成为唯一导航。

### 主 README 的固定阅读形状

- README 帮读者选择起点。可见主线固定为“AI Agent 定义与学习目标 → 选择使用或打造 Agent → 课程地图 → 五个角色练习 → 三步学法（先看目标、跑一次、只改一处再试）→ 常用学习资源 → 贡献、重要启发、支持与联络、Star 历史、License”。图片只整理关系，不能取代文字导航。
- 全站顺序必须直接可见：共用 `Stage 0 → 1 → 2`；Track A 是 `A1 → A2 → Stage 5（5.1–5.4）→ A3 → Stage 8`；Track B 是 `Stage 3 → 4 → 5 → 6 → 7 → 7.5 → 8`。Stage 4 与 Stage 7 使用本文件固定的完整章名。
- README 不重复章节内的五层工程解释、完整工具清单或易变的 project／练习数量。Stage 0 是准备关，熟悉工具的读者可直接自评。Stage 1–8 是八个主题。Stage 7.5 可选读，Track B 结业专题要求通过这一站的自评。
- Track、Stage、角色路线、Capstone、学习方法、10 个精选学习入口、五星优先顺序、重要启发与联络保持可见。10 个入口使用三个真正的 HTML rowgroup，`rowspan` 为 `3／3／4`；星等表示学习优先顺序，不是 GitHub 排名。
- 只有下载到本机、查天气的跨章例子、时间估算、完整贡献方式与自动检查、贡献者与引用格式使用五个预设关闭的 `<details markdown="1">`。重复内容要合并或移到专门页面。
- 繁中先定稿，再同步英文与简中。三语的顺序、连结、星等、时程、安全边界与服务承诺一致；主 README 不先放尚未验证的付费服务入口。

---

## Track A 跟 Track B 的 2-track 结构

从 Phase 7 开始 catalog 拆成两条轨道。原本的线性 Stage 结构**还在**（现为 Stage 1-8，后来补了 Stage 7.5 进阶概念 reading-map 跟 Stage 8 Agent Interfaces），但定位变成“**Track B — Agent Builder**”（从零打造 agent 的路线）。新增的 `tracks/cli/A1-A3` 是“**Track A — CLI Power User**”（用现成 CLI agent 把工作做完的路线）。

### 为什么分轨

原本 7-stage 假设读者都想“**从零打造 agent**”（写 Python、选 framework、自己 deploy），但实际上：

- 多数 AI agent 用户**没在自己写 agent**——他们是 Claude Code / Cursor / ChatGPT 重度用户
- “framework-heavy”内容（LangGraph / AutoGen / Smolagents 等 Stage 4 那块）受众比 CLI 工具小很多
- 但“打造 agent”这条路还是有受众（研究者、ML 工程师、想懂内部的人）

所以 Phase 7 的决策：**不删内容、加轨道**——保留 Track B 给 builder，新增 Track A 给 CLI user。

### Track A 的 sub-stage 为什么是 3 个（不是 5 个）

**初版草稿（A1-A5）→ 合并后（A1-A3）**：

<div align="center" markdown="1">

| 草稿 | 草稿主题 | 最终归属 |
|:---|:---|:---|
| A1 | CLI 入门 + 选择 | → 最终 A1 |
| A2 | Workflow（project instructions / Skill / 任务拆解 / portable prompt） | → 最终 A2 |
| A3 | MCP 接 CLI | → 最终 A3 |
| A4 | 多 CLI 并用 | → 移到最终 A1／A2 的工具比较与 portable prompt |
| A5 | Production CLI workflow（CI / cost / observability / team sharing） | → 最终 A3 |

</div>

合并逻辑：

- 草稿 A3 + A5 都是“**把 CLI 安全接到外部系统 / 团队流程**”这同一件事，合并后仍是一条完整主线
- 草稿 A4 的工具比较放到 A1，跨工具可携做法放到 A2；A3 不先教同时放出多个 agent，避免初学者在学会安全界线前把流程变复杂
- 草稿 A1 边界清楚（入门 + 选择），保留为最终 A1
- 草稿 A2 边界清楚（一个人在 CLI 内部如何工作），保留为最终 A2

最终 3 个 stage：

- **A1**：入门 + 选择（CLI 安装、认证、第一个任务）
- **A2**：Workflow Patterns（project instructions / Skill / 多步拆解 / portable prompt）
- **A3**：Integration & Production（单一受限 MCP、唯读 PR CI、usage / cost receipt、版本化 team Skill）

判准：**3 个 stage 边界清楚、不互相浸蚀**，每个 stage 对应一个明确的“我能跑出什么”outcome。

### A1 的固定阅读形状

- 第一遍先用五个可见核心词分清 **LLM**、**Provider API**、**Router**、**Coding agent** 与 **Local runtime**。OpenRouter 放在 Router；OpenCode 与 Pi 放在 coding agent／harness；Ollama 放在 local runtime。
- `📌`、`📚`、`🛠`、`🎯`、`✅` 路标、必修阅读与 11 笔五星工具表保持可见。时间、帐号、费用与完整步骤预设收合。
- CLI-1 的第一个请求使用可直接复制的完整 `text` block。CLI-1 至 CLI-4 的标题、anchor 与一句话成果保持可见。
- 11 笔工具表固定为 `4／5／2` 三组，保留既有五星编辑评分并移除会变动的 GitHub stars 数字。评分是路径建议，不是总排名。

### A2 的固定阅读形状

- 第一遍只教三个可见核心词：“Project instructions 像共同守则、Skill 像按需操作卡、One-off prompt 像临时交代”，并保留 CLI-5 至 CLI-8 的标题、anchor、成果与 A3 入口。
- CLI-5 用“用途／禁止事项／验证指令／交付格式”四栏做最小规则卡；不把 persona 或行数门槛当成跨 CLI 通则。
- CLI-6 教目前的 `SKILL.md`，只在相容说明提 `.claude/commands/`。核心内容可以共用，工具专属的资料夹、frontmatter、permission 与 tool 名称分开说。
- 必修阅读与 16 笔五星资源表保持可见；时间、先备条件、完整工具位置、CLI-7／CLI-8 步骤、multi-agent 与疑难排解预设收合。
- `📌`、`📚`、`🛠`、`🎯`、`✅` 路标保持可见。完整资源表按语意分组；每组一个 `<tbody>`，分类栏用真正 `rowspan` 合并。三语的 rowgroup、URL、评分、命令、日期与安全限制必须一致。

### A3 的固定阅读形状

- 第一遍先用三个可见核心词 **MCP**、**CI**、**Observability** 与一条安全阶梯说清楚主线：唯读 → 最小权限 → 示范 repo → 人工检查 → 最后才考虑写入。
- CLI-9 至 CLI-12 的标题、anchor、一句话成果、最短路径、必修阅读与 18 笔五星资源留在可见区；时间、完整步骤、疑难排解与 playbook 放进预设关闭的 `<details>`。
- Playbook 4 的标题与成果留在可见区，保护既有跨页深连结；多 agent、fallback 与 failure injection 的理论导回 Stage 7.5，不在 A3 重写一次。
- `📌`、`📚`、`🛠`、`🎯`、`✅` 路标保持可见。完整资源表固定为 18 笔、五个语意群组，`rowspan` 为 `4／5／4／3／2`。同类型只显示一次分类名称；保留五星编辑评分，不放 GitHub stars、排行榜或会自然变旧的数量。
- A3 的自动化预设只读、最小权限、可留下 receipt，且必须有人检查。不能把自动 merge、push、deploy 或未受限的 MCP 写成初学者第一步。

### Cookbook 的固定阅读形状

- Cookbook 是从 Stage 5 连到可执行成果的实作入口，不是另一个 Stage。可见主线固定为“用途 → 六选一 → 六个核心词 → 六份 recipe 的标题／成果／第一个动作 → 必修阅读 → 精选 Projects 与学习资源 → 完成检查”。
- 六份 recipe 固定涵盖 Skill、MCP Server、Office 文件、Gemini Notebook、Zotero 与本机 LLM＋CLI Agent。每份完整步骤、替代路径、费用、安全细节与排错放进预设关闭的 `<details markdown="1">`；共九个 details，不使用 `open`。
- 必修阅读、精选 Projects、编辑评分与成功条件保持可见。14 笔资源固定分成 `2／2／2／2／3／3` 六组，每组使用独立 `<tbody>` 和 `<th scope="rowgroup" rowspan="N">`；不显示 GitHub stars。
- 易变命令、产品名称、授权、API 行为与安全限制使用官方来源和 90 天 freshness marker。社群整合必须明标非官方、可能失效与可用的官方 fallback；三语保留相同 URL、命令、日期、评分与风险。

### 为什么 Stage 5 特别放在“两轨共用”

Stage 5（Claude Code 生态）两条轨都会碰到：

- Track A：A2 以多家官方 project-instructions／Skill 文件为主，Stage 5.1／5.3 只作 Claude Code 延伸；A3 用 5.2（MCP）+ 选择性用到 5.3（Skills）跟 5.4（Plugins）。A3 的 CLI-12 教可版本化的 team Skill；plugin 是 Claude Code 的延伸选项，不假装成每个 CLI 都通用的打包格式。读的角度是“**怎么用 CLI agent 把工作做好**”
- Track B：把整个 Stage 5 当“**Claude Code 内部运作**”的深度学，从 5.1 完整走到 5.7

但两条轨**不需要重新读整份 Stage 5**——Track A 看“用法”、Track B 看“内部结构”。同一份内容，两种读法。

**Stage 8（Agent Interfaces）是第二个两轨共用 hub**，同样的逻辑：Track A 学“怎么用 Computer / Browser Use 委派任务”、Track B 学“怎么把这些介面 embed 进自己的 agent”。Stage 5 + Stage 8 是整份 curriculum 的两个 hub。

### Track A 跟 Track B 的 entry curation 差别

<div align="center" markdown="1">

| | Track A（A1-A3） | Track B（Stage 3-8） |
|:---|:---|:---|
| **entry 结构** | 大量 cross-link 到 Stage 5 / Stage 8 / cli-agents-guide | 完整独立 entry（每个都有 schema 表格）|
| **entry 数** | ~24 个（多为 cross-link） | ~80 个（多为独立 entry） |
| **新增 entry 标准** | 必须是 CLI agent 直接相关的工具 | framework / library / agent component |
| **更新频率** | 高（CLI 工具迭代快） | 中（framework 更新慢一些） |

</div>

**判准**：Track A entry 出现的条件是“对 CLI workflow 有直接帮助”；Track B entry 出现的条件是“教读者一个 agent design pattern”。

### 5 条 specialized branch 为什么两轨共用

走完 Track A 的 A3 或 Track B 的 Stage 7 后，都接到 5 条 branch（researcher / developer / teacher / knowledge-worker / everyday-users）。Branch entry 的 curation **不依轨道区分**——同一个工具不论是 Track A 用法还是 Track B 用法，都放在对应的 branch。

Branch 的可见主线沿用 Stage 的渐进式揭露规则：先定位角色、说清目标与核心词，再给一个可直接复制的最小任务、三个起点、必修阅读、精选 Projects／学习资源、完成条件与回到主路线的下一站。被称为“必修”或“精选”的内容要直接可见；setup、帐号／费用、进阶流程、替代方案与排错才预设收合。研究人员与开发者页另外以 `scripts/test_role_paths.py` 锁住 citation 核对、私人资料、read-only plan、diff／test／rollback、工具身分与多 surface、三语资源表及 archived 状态。

研究人员路线固定保留八个可见核心词与“一篇 paper、三个问题、逐条回原文”的第一个练习。六份必修阅读与 15 笔五星编辑评分资源表直接可见；资源分成 `3／4／5／2／1` 五组，使用真正 HTML `rowspan`，并由“可重现与证据”组补上文献筛选、资料版本、实验纪录、可引用保存与环境重建。Gemini Notebook 名称、隐私、citation、工具授权、封存状态及研究服务转型使用 90 天 freshness marker；GitHub stars 不进教材。OSF Projects 已宣布 2026-11-16 停止新建、2027-02-19 转唯读，因此不能再当成新研究专案的一般储存预设；需要现行可引用保存入口时优先导向 Zenodo 或领域／机构核准 repository。

---

## 为什么是 8 个 stage（不是 5 个或 10 个）

### 太少（5 stage）的问题
要把 9 个概念塞 5 个 stage：API 基础 / prompt / tool use / framework / Claude Code 生态 / memory / RAG / multi-agent / agent 操作介面（Computer · Browser Use）。塞下去结果是有的 stage 太挤（譬如 framework + Claude Code 挤一起，3-4 周的内容硬塞 1 stage），读者跳不过去。

### 太多（10+ stage）的问题
- 时程拉到 6+ 个月，多数人放弃
- stage 间的 dependency 复杂化——读者看不懂为什么要先学 X 再学 Y
- maintainer review cost 暴涨

### 8 是“每阶段独立可学完、互相衔接、不重复”的折衷
8 个真正的 stage（Stage 1-8），外加 1 个 Stage 0（prerequisite gateway、可跳）跟 1 个 Stage 7.5（进阶概念 reading-map、不写 code 的中继）= 10 个 stage 文件。其中 Stage 5 跟 Stage 8 是 Track A / Track B 共用的两个 hub。

**判准**：每个 stage 应该对应 1 个**核心问题**（下一节）。若一个 stage 里塞 2 个核心问题，就该拆；若 2 个 stage 在问同一个问题，就该合。

---

## 每个 stage 的“核心问题”

stage 的价值 = 读者学完后**能回答这个问题**。

| Stage | 核心问题 | 回答方式 |
|---|---|---|
| **0** 基础准备 | “我的开发环境准备好了吗？” | 1 个整合练习：公开 GitHub API → JSON → terminal → Git |
| **1** LLM 入门 | “LLM 是什么、token 怎么算、不同 LLM 的差别？” | 从 API call 到本地 LLM，含 from-scratch 训练 |
| **2** Prompt 设计 | “怎么让 LLM 照我的意思做事，而且知道修改有没有用？” | 四格 prompt / few-shot / 固定 eval / 一次只改一件事 |
| **3** ⭐ 工具使用与第一个 Agent Loop | “怎么让 LLM 调用外部工具，并重复做完一个有界 loop？” | 完整 tool round trip + 有界 ReAct loop + 6 个动手练习 |
| **4** Workflow Graph 与 Agent 框架 | “怎么选 framework，把多个步骤接成看得见的 graph？” | LangGraph / AutoGen / CrewAI / Smolagents 对比 |
| **5** ⭐⭐ Claude Code 生态 | “Claude Code 生态系怎么用？” | 九个核心词、五题累加练习、5.1–5.8 延伸入口 |
| **6** Memory · RAG | “怎么让 agent 记得事情？怎么让它能查自家文件？” | embedding / vector DB / RAG / contextual retrieval |
| **7** Agent 上线工程 | “怎么让 Agent 可测、可看、可停、可恢复？” | Harness / Loop / Graph / Eval / observability / approval / recovery |
| **7.5** 进阶概念地图 | “multi-agent 之后还有哪些进阶 pattern 要认得？” | 12 个进阶概念 + reading path（不写 code）|
| **8** ⭐⭐ Agent 操作介面 | “agent 怎么操作 API 以外的真实环境（萤幕 / 浏览器 / sandbox）？” | Computer Use / Browser Use / Code Sandbox |

每个 stage 结尾的 self-check 就是 **“能不能回答这个核心问题”** 的 measurable 版本。

---

## Stage 结构（dominant pattern，非绝对 invariant）

多数 stage 保留以下 section；**呈现顺序采渐进式揭露**。Stage 1 是第一个完成迁移的 pilot，其他 stage 在各自内容更新时逐章迁移，不要求在同一个 PR 一次重写：

Stage 1 的完整模型规格是查询资料，不是初学者的必读清单。保留外层收合入口，再依 18 个家族分成预设关闭的选单。每家使用“栏位／内容”两栏表。型号与多组价格分列，共用栏名以真正的 `rowspan` 合并；状态、context、用途、限制与官方来源保留宽列，长限制也可分列合并栏名。价格要明示币别、单位、服务层与快取保留时间。原本共用的规格不得臆测成个别型号的数字。不能再把多个型号、价格和限制塞进八栏窄表；可见的选模型主线、必读与评分资源维持原位。

局部模型更新只改该项查核日期，不重标整页 marker。API 已开放、权重预告与权重已可下载是不同状态；未来的公布日期必须明写“预告”，不能写成已完成。型号、价格、限制、来源与相同的 rowgroup 结构须三语同步。

Stage 1 用同一个会议例子先教语言模型回答，再教 Agent 查行事历。学习目标之后是输入与输出、三个核心词、模型训练、Agent 和第一次练习。模型训练段保持可见，依序说明 **Pre-training**、**Base Model**、**Post-training** 和 **Instruct Model**，再用 **Fine-tuning** 与 **Inference** 交代调整和使用。Agent 段用 **Model + Harness** 说明判断、工具、权限与停止条件。保留原版三语图的预训练、后训练与推论步骤。图说先分清训练与推论，再说 Agent 如何在执行时使用模型。Agent 清单只列四个工作例子，接回本机与云端的同一个模型练习。模型索引提供本机／自架和云端 API 两个入口；同家族的不同版本可分别进入同一份详表，能力等级只标在型号旁。Prompt、RAG、Memory、Tools 与 Harness 在使用时通常不改模型权重。

第一次练习提供本机 Ollama 和云端 Anthropic 两个直接入口。完整 18 家族索引与任务比较放在同一个规格查询区，保留原有详表锚点。SFT、DPO、RLHF／RL 留在主线。GRPO、PEFT／LoRA、Distillation 与 Quantization 提供同语言的训练选读入口。选修页的名词、必修阅读、五星资源与完成检查保持可见。Stage 6 提到 Fine-tuning 时连回同语言指南。

Stage 2 的固定主线是“目标／资料／规则／输出 → Zero-Shot／One-Shot／Few-Shot → Chain-of-Thought 的正确边界 → 六笔固定案例 → 一次只改一件事 → 比较分数”。三语概念图固定放在可见核心词之后：先由正文定义，再用同构图整理关系；图片不能取代定义，也不能画入正文已撤掉的固定数字。必修阅读与 18 笔五星资源表保持可见；程序码、模型比较与安全补充预设收合。CoT 必须先用白话解释，但不当成要求模型公开完整内部推理的通用步骤。

Stage 3 的章名与固定主线都把 **Agent Loop** 当成入口：“八个可见核心词 → Tool Use 六步亮色图 → 一般回答／Structured Output／Function Calling 的选择 → 五条安全底线 → schema → Tool Call → 程序执行 → Tool Result → final answer → 有界 Agent Loop”。正文必须直接写出 `model → tool call → execute → tool result → model`，避免只看章名还不知道 loop 是什么。三语同构图要清楚画出模型只提出请求、程序先验证再执行，以及 allowlist、HITL、最大轮数三个安全边界；图片不取代正文定义。三份必修阅读、六题的标题／成果／第一个可复制动作，以及完整 21 笔五星编辑评分资源表保持可见；先备条件、环境、时间、预算、完整程序、供应商差异、费用、排错与 Reflection 路由预设收合。ReAct 使用可观察的 action／observation loop 教学，不要求公开私人 Chain-of-Thought。

Stage 3 的六题也各有一个 `examples/stage-3/NN-*` 可执行资料夹。每题同时提供 Ollama Path A、Anthropic Path B，以及两个不连网的 mock tests。模型产生的工具名称、JSON 与栏位一律视为不可信输入：程序先做 allowlist 与参数验证，再执行工具；错误要带回原本的 call ID，Anthropic client tool 使用 `is_error: true`。多轮回圈必须有最大步数，并把正常完成、token 截断、拒绝／其他停止原因分开。README 以 PowerShell 为第一条可复制路径，再收合 macOS／Linux 指令；SDK 使用已查核的 major 范围、云端模型使用固定 ID，费用写公式与查核日，不用没有 token 假设的固定小数，也不用单次结果宣称某模型一定更快或更稳。

Stage 4 的章名固定把 **Workflow Graph** 放在 **Agent Framework** 前面；它先教工作地图，再教可用来实作的工具箱，不直接把整章叫成 Graph Engineering。固定主线是“八个可见核心词 → Agent Loop／Workflow Graph／Agent Framework／Loop Engineering／Production orchestration 五项桥接 → workflow／agent × single／multi 选择图 → 先用最简单能完成任务的形状 → 五种协作 pattern → 依需求选工具 → 五题练习”。八个主核心词是 **Workflow／Workflow Graph**、**Framework**、**Agent**、**Orchestration**、**State**、**Checkpoint**、**Handoff** 与 **Human-in-the-loop（HITL）**；Supervisor、Worker、CodeAct 与 Type-safe 也必须在第一次可见使用时粗体解释，不能为了缩短页面删掉。桥接表必须说清楚：Agent Loop 是 Stage 3 的执行回圈，Workflow Graph 是 node／edge／branch／state 组成的工作地图，framework 是工具箱，Production orchestration 是 Stage 7 加入预算、验证、复原、观测与人工核准后的上线工作；**Graph Engineering** 只作新兴替代称呼，不宣称是业界统一标准。Multi-Agent 是可选的系统形状，不是 framework 的定义，也不是每张 graph 的必要条件。三语亮色图只整理正文已先定义的关系，不放版本、价格、stars 或没有通则的数字。

章节学习顺序与工程控制问题必须分开说。章节依“先做出来，再看见结构，最后做稳”排列：Stage 2 Prompt → Stage 3 Agent Loop → Stage 4 Workflow Graph／Agent Framework → Stage 5 MCP／Skills／Plugins／Subagents 工具与规则 → Stage 6 Context 深化 → Stage 7 Agent 上线工程。Prompt、Context、Harness、Loop、Graph 与 Eval 是可以重叠的检查角度，不是互相取代的产品世代，也不是严格软件层。Harness 可以包含 Agent Loop；Workflow Graph 可以连接 Harness、固定程序、Loop 与人工核准；Eval 会跨越整套系统，用 Grader 检查 Outcome 与 Trajectory。Stage 7 的三语完整章名固定为 `Agent 上線工程：可測、可看、可停、可恢復`／`Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable`／`Agent 上线工程：可测、可看、可停、可恢复`。档名与既有 anchor 不因章名修正而更动。

Stage 4 的 4 个必修阅读步骤（共 5 个官方连结）与 18 笔五星编辑评分资源表保持可见；时间、环境、研究证据、进阶 tool patterns、五题完整步骤与疑难排解预设收合。`📌`、`🚪`、`📚`、`🛠`、`🎯`、`✅`，简短进入条件、五题 heading／anchor、每题成果、第一个可复制 PowerShell 动作与预算提醒保持可见。资源表固定为五组 `4／6／4／3／1`，使用真正 HTML `rowspan`，保留编辑推荐星级、移除会变动的 GitHub stars；Preview、维护、冻结／历史与迁移状态依官方来源明写。OpenAI Swarm 只作教育参考，不能再有 production 评分；框架版本、维护、授权与安全资讯使用 90 天 freshness marker。

Stage 4 使用两层 stacked PR：第一层只定稿三语教材、官方事实包、图、资源表与 reader-UX gate；第二层才更新五个 `examples/stage-4/` 资料夹的 current-major SDK、Ollama／Anthropic 双路径、安全边界与离线测试。这让阅读设计和 executable API migration 可以各自回溯、review 与验证。

Stage 4 的五个可执行资料夹必须各自建立 Python 3.11 `.venv`，不能把不同 framework 的 `requirements.txt` 合并安装。每题的 Path A 与 Path B 测试都要实际走过核心行为；只确认 import 成功不算验收。LangGraph 要测分支、checkpoint、`interrupt()` 与 `Command(resume=...)`；CrewAI 要测角色、handoff 与有界停止；CodeAct 只在受限 Docker executor 示范模型程序码，Jupyter 控制埠只绑 loopback，并明说一般 bridge 仍可对外连线、不是 production sandbox；typed output 要明说格式正确不等于内容真实。

Stage 5 的固定主线是“九个可见核心词 → 依问题选最小零件 → Track A／B 阅读路线 → 五题累加式练习 → 5.1–5.8 延伸入口”。九个核心词是 **Claude Code**、**CLAUDE.md**、**Skill**、**MCP**、**Hook**、**Plugin／Marketplace**、**Subagent**、**Worktree** 与 **Claude Agent SDK**。5.1–5.8 heading、练习标题、成果、第一个可复制动作、完整必修阅读、推荐专案与 35 笔五星资源保持可见；时间、认证、费用、语法、prompt、排错与补充原理预设收合。不得用“精简”删掉 MCP 的 Tools／Resources／Prompts、Skill／Subagent 差异、Hook 阻挡边界、Worktree 文件隔离或 Agent SDK hosting 安全。

Stage 5 的 35 笔学习资源固定分成 `4／8／8／7／4／4` 六组，使用真正 HTML `rowspan`；三语保留相同 URL、顺序与五星编辑评分，移除会变动的 GitHub stars。Claude Code、MCP、Skills、Plugins、Subagents、Dynamic workflows、Agent SDK 与 security 使用 90 天 freshness marker；查核日期以小字放在对应可见资源区附近。

Stage 5 的第一张概念图只回答“遇到哪种问题先用哪个零件”，不把 maintainer 的任意分层画成产品架构真理。第二张关系图固定放在 5.1 前，回答 CLAUDE.md／Skill 如何提供 context、Agent loop 如何经 MCP 交换 request／result、Hook 如何依 event 检查、Subagent／Worktree 如何分开隔离 context 与文件，以及 Plugin 如何只负责打包。三语图同构、亮色、低文字密度；选择图不加 1–8 编号，关系图明写不是安装顺序。Worktree 不能画成完整 sandbox，Plugin 不能画成 runtime 必经步骤，**Plugin 不连到 Worktree**；Worktree 是另外选用的文件树隔离方式。Hook 不能画成每次都阻挡。Subagent、agent view、agent teams、Dynamic workflows、Worktree 与 `/batch` 的成熟度与责任边界以官方现行文件为准。Dynamic workflows 要教成可读、可重跑的 JavaScript 编排，不得绑成某个 Claude 型号专属功能；现行触发方式是明说要 use／run a workflow 或使用 `ultracode`，literal `workflow` 只可放在 v2.1.160 前的历史说明。找不到官方正式来源的功能名称或模型绑定不得当成一般可用功能教学。Repo 或规格第一次在正文被点名时就要有官方超连结；完整资源表再补状态、授权、限制与五星编辑评分。

Stage 5 使用两层 stacked PR：第一层定稿三语教材、官方事实包、图、资源表与 reader-UX gate，也必须同步修正正文直接连到的 cookbook／glossary／Stage 7.5 术语矛盾，不能让读者点出去立刻看见旧说法；第二层才更新 `examples/stage-5/tool-calling-tutor/` 的可执行实作。两层都保留 branch 与 upstream，未经用户明确同意不合并、不清理。

Stage 6 的固定主线是“七个可见核心词 → RAG／Memory 选择 → 五题累加式练习 → 一个同时检索与记忆的小专案 → 进阶 RAG／Agent Memory 两个可见入口 → 基线资源 → Stage 7 检查”。七个核心词是 **Retrieval**、**RAG**、**Embedding**、**Vector Store／Vector Database**、**Chunk**、**Reranking** 与 **Memory**。Stage 6 overview 只负责让读者做出最小系统与选对支线；不能把进阶名词删掉，也不能继续把两个完整主题塞在一个长选单里。

Stage 6 的可见亮色三语图固定画成三条同构路径：文件进入知识库的 ingest path、问题取回证据再回答的 query path，以及重要状态的 Memory write／read loop。关闭的“RAG 基础流水线”另放一张详细三语图，分成 index lane 与 query lane；Contextualization、query rewrite、fusion、reranking 必须标为可选，retrieve 连线只能落到候选检索，不能跳到答案。图与正文都要说清 vector database 不是唯一 retriever，并区分 Hybrid RAG（流程形状）与 Hybrid Search（候选融合）。图片只整理正文已定义的关系，不把 vendor benchmark、固定 chunk size、top-k、成本倍数或模型排名画成通则。五题 heading、anchor、成果、第一个可复制 PowerShell 动作、资料／预算提醒、必修阅读与 9 笔基线五星资源保持可见；时间、环境与完整流水线补充预设收合。

`resources/advanced-rag*` 与 `resources/agent-memory*` 是 Stage 6 的三语独立深读页，页首与页尾都要有回到同语言 Stage 6 的连结，Stage 6 也要在可见主线直接连入两页。进阶 RAG 页依“症状 → 指标 → 最小方法”教 BM25／Hybrid Search、Reranking、Contextual Retrieval、HyDE、Multi-Query、RAG Fusion、Self-RAG、CRAG、Adaptive／Agentic RAG、GraphRAG、RAPTOR 与 DSPy；12 笔五星资源固定分成 `4／4／4`。Agent Memory 页先分开 Chat History／Context／RAG／Memory，再教 short／long-term、episodic／semantic／procedural、写入／搜寻／更新／删除／忘记、隔离与 consent；14 笔有编辑评分的资源固定分成 `7／3／4`。两页的必修阅读、完整名词、练习、精选专案与安全底线直接可见；只有成本／实作细节与排错使用两个预设关闭的 `<details>`。

Stage 6 overview 的 9 笔基线资源固定分成 `3／4／2` 三组；三页的每组都使用独立 `<tbody>` 与真正 HTML `rowspan`。保留五星编辑评分，移除 GitHub stars 数字；官方文件、paper 与 canonical repo 负责证明事实，知名或活跃专案只负责提供动手入口。GraphRAG 维护状态、Ragas canonical owner、Letta／Letta Code 的不同用途、Zep Community Edition 历史状态，以及 RAG／retrieval／embedding／vector store／memory／evaluation／project status 使用 90 天 freshness marker。

Stage 6 同样使用两层 stacked PR：第一层定稿三语教材、官方事实包、图、glossary 直接矛盾、资源表与 reader-UX gate；第二层才修正五个 `examples/stage-6/` 的 chunk 边界、collection 隔离、真正 persistent memory、双路径与离线测试。两层都保留 branch 与 upstream，未经用户明确同意不合并、不清理。

Stage 7 的固定主线是“单一 Agent 先做稳、Multi-Agent 后选 → 学习目标 → 核心词 → Agent Harness → Agent Loop → Workflow Graph → Eval → Observability → Approval／Checkpoint／Resume／Recovery → 上线路线 → 工具角色辨识 → 四题核心练习与两个可见选修入口 → execution receipt 小专案 → benchmark 阅读纪律 → 精选资源 → 自我检查”。19 个核心词固定放在一张可见的 `6／7／6` 合并表，不在表格前再复制一份粗体速记：先让任务跑得动的 Agent Harness、Agent Loop、Workflow Graph、Orchestration、Multi-Agent、Handoff；再证明有做对的 Evaluation／Eval、Outcome、Trajectory、Grader、Evaluation Harness、Trace、Observability；最后让它能停与续跑的 Guardrail、Human Approval、Checkpoint、Resume、Recovery、Idempotency。每列依序给正式名称、五岁也懂的说法与本章用途／技术界线。正文使用同一个研究助理案例：AI 查三个来源、整理摘要，送出前必须请人确认；后续段落可以深入概念，但不得删除或收合这张核心词表。

正文固定用四句分清责任：**Agent Harness** 是安全执行的工作环境；**Agent Loop** 是一次任务中做、看、再决定的节奏；**Workflow Graph** 是带条件、分支与返回路线的地图；**Eval** 会检查 Outcome、Trajectory，再由 Grader 依规则判断。Eval 可以影响 Loop 是否重试、Graph 走哪条路与 Harness 是否停止，但 `Harness + Eval` 本身不等于 Loop。程序回圈、Agent Loop 与外层长任务循环仍要分开；Loop Engineering 与 Graph Engineering 只作社群／新兴说法，不能写成公认标准或互斥世代。OpenRouter 是模型 API 入口，Pi／OpenCode 是 Agent runtime／coding agent，Orca／QM 是多 Agent 协作层；不得把三层写成可互换的同类产品。

Stage 7 的时间、环境、费用、安全提醒、延伸阅读、Loop／Graph 补充、完整练习步骤及 benchmark 长清单预设收合。六份必修阅读、21 笔精选资源表、四题核心练习的 heading／成果／第一个可复制测试命令，以及 Multi-Agent 与 SDK 进阶题的入口保持可见。四题核心练习固定依 `02-eval → 03-observability → 06-safe-execution → 05-deploy` 排列；`01-multi-agent-debate` 与 `04-sdk-advanced` 是进阶选修，不能排在安全上线主线之前。外部排行榜只能教读法，不能冻结 SOTA 分数、模型名次或第三方“最强”结论。三语页面固定有七个预设关闭的 `<details>`，不得用收合隐藏核心词、必修阅读、上线路线、选修入口、精选资源或完成条件。

Stage 7 的 21 笔资源固定分成 `4／6／6／5` 四组，每组使用独立 `<tbody>`、`scope="rowgroup"` 与真正 HTML `rowspan`。保留五星编辑评分，移除 GitHub stars；已封存、Preview、Alpha、best-effort 或维护纪录不足的专案必须在限制栏明写。Eval、Outcome／Trajectory、Tracing、Human Approval、Persistence、Interrupt／Resume、Recovery、Orchestration 与资源状态纳入 90 天 freshness fact pack。未经用户明确同意不合并、不清理 branch。

前五个 Stage 7 模型范例 README 的第一个可见动作固定是 PowerShell 建立该题自己的 Python 3.11 `.venv`，再直接跑 Ollama／Anthropic 两份离线测试；不再要求读者先改名完整解答或抄一份空白文字档。实际模型路径、macOS／Linux、程序走查、排错与额外替代方案预设收合，但学习目标、核心词、“只改一件事”、成功检查，以及依 `3／6／7／4／5` 分布的 25 笔必读／评分学习资源保持可见。共用模型选择器必须按能力需求分段：目前 Stage 3–6 function-calling 题使用 `qwen2.5:3b`，Stage 7 的辩论、评测、观测、串流与部署机制使用 `qwen3.5:4b`；不得用“Stage 3+”把两者写成同一个预设，也不得暗示换模型就一定更稳。Ollama 只能写“没有供应商模型 API 帐单”，仍要提醒硬体、电力、下载、时间以及装置／log／权限安全；Anthropic 使用当期 input／output token 公式与保守 spend limit，不保存固定每次费用。

第六个 `06-safe-execution` 是不连网、不需要模型或套件的核心练习。它用本机假 ledger 教 **Human Approval、Checkpoint、Resume、Recovery、Idempotency**：核准前不得产生副作用；损坏、版本不符、状态矛盾或重复 key 时 fail closed；先写 ledger、再标完成，模拟中断后仍不重复执行。JSON 只作责任边界教学，不得宣称是 production 储存方案。三语 README 的五个核心词、直接测试命令、成功检查与四笔五星官方资源保持可见；只有 write-ahead 原理和常见错误使用两个预设关闭的 `<details>`。

Stage 7 范例程序必须拒绝空白模型输出；streaming 只有看见非空白文字才算成功，first-token latency 也从第一段可见文字开始。PRO／CON Judge 与 LLM-as-judge 只接受完整 output contract，不得以 `PASS in text` 或 `WINNER in text` 猜测；角色变多不等于 bias 降低或答案变正确，重要结论仍要用固定 eval 与合格人员审查。Observability 只记安全的 exception 类别，不把可能含 secret、Prompt 或文件内容的原始 exception 讯息写入 trace／log。Prompt caching 示范要跨过所选模型的官方最低长度，并只依 `cache_creation_input_tokens`／`cache_read_input_tokens` 说明建立或命中。Deploy 范例要限制 message 与 `max_tokens`、让 liveness 不调用模型、区分 422／429／502／503，且 Docker 使用非 root user；README 以 loopback port、read-only filesystem 与必要环境变数教最小安全预设，同时明说不能把这些设定当成 sandbox。

Stage 5 的练习不能只叫读者“看文件”却宣称已建立元件。Hook 练习至少要给一份可直接复制的最小设定、离线 smoke test、`/hooks` 落脚检查与不保存 prompt／secret 的边界；设定引用 project path 时使用 `command` + `args` 的跨平台 exec form，不能把 PowerShell 无法展开的 shell 变数写进单一 command 字符串。Agent SDK snippet 必须依现行 message type 实际读到文字内容，regression 也要喂入 fake async `query()` 并验证真的打印 `TextBlock`，只 compile 或比对字符串不算通过。

Stage 5 的 installable Skill 范例使用 `${CLAUDE_SKILL_DIR}` 指向 bundled references，让 personal、project 与翻译版安装后都能找到同一包文件。README 先给 PowerShell 可复制安装，再收合 POSIX；验收先跑无网络 contract checker，再用 `/skill-name` 做产品内手动检查。自订 JSON 不能冒充 promptfoo config，结构测试也不能冒充 model-quality eval；要教 promptfoo 时，必须另给合法 provider／prompt／test 设定或明说只提供延伸入口。范例不能保存无来源成功率、原因比例、固定省时百分比或要求私人 Chain-of-Thought。

Stage 7 负责基础，Stage 7.5 只保留进阶选择。Stage 7.5 是 reading-map，不是第六个实作章，也不再重教 Harness、Loop、Graph、Eval 的定义。固定可见主线是“返回 Stage 7 → 四个学习目标 → 进入条件 → 三份必读 → `2／2` 合并表中的四个粗体进阶核心词 → 四段限制与来源 → 五个候选模式短表 → 可直接复制的最小决策纪录 → Model–Harness Fit 保留／简化／移除判断 → 深读入口 → 五笔精选阅读 → 24 笔完整学习资源 → 完成检查”。四个进阶概念是 **Evaluator–Optimizer／Agent-as-Judge**、**Failure Injection／Chaos Eval**、**Autonomy Gradients／Trust Layers** 与 **Model–Harness Fit**；前两项分成“先找出真正的问题”，后两项分成“再控制新增的复杂度”，后三组社群／编辑名称必须明说不是跨供应商正式分层。其余 Parallel Exploration、Hierarchical Delegation、Multi-Agent Handoff、Plan–Act–Reflect、Dynamic Workflows 只在有对应失败证据时选一个，不得读成全部都要安装的清单。

四个收合区只放 Bitter Lesson／人机分工与删除测试限制、Dynamic Workflows 细节、失败案例及 benchmark 纪律。四个进阶概念、五个候选模式、必修阅读、精选阅读、24 笔完整资源表与完成条件保持可见。完整资源表固定分成 `5／5／5／5／4` 五组，使用独立 `<tbody>` 与真正 HTML `rowspan`；三语 URL、顺序与五星编辑评分一致。AutoGen 的封存状态、Microsoft Agent Framework 的后继定位、Sandbox Agents 的 Beta 状态，以及 Dynamic Workflows 的触发、限制与供应环境使用 90 天 freshness marker；现行产品页未列出通用最低版本，只有 ultracode 保留 `v2.1.203+` 的特定版本界线。来源冲突时以现行官方产品文件优先。

Stage 7.5 保留两组低文字密度三语图：第一组从“已重现的失败”整理四个平行进阶选择，底部再列五个只在有证据时才挑选的模式；它必须放在四个概念与五个模式都用正文解释之后。第二组用同一组 Eval 判断一个 Harness 元件要保留、简化或移除。三个判断是平行结果，不是成熟度阶梯。图不放文章名称、阅读时间、产品版本或任意固定门槛，避免正文更新后图片仍残留旧事实；正文必须先定义图中名词。旧 `concept-cluster` 与 `reading-decision-tree` 图组完成引用扫描后移除，历史由 Git 保留。Stage 7.5 没有 example-hardening 第二层，本层完成三语内容、图、freshness、reader-UX 与 content tests 后即形成一个可回溯 commit；未经用户明确同意仍不合并或清理 branch。

```
1. 1-2 句核心問題
2. ## 📌 學習目標
3. 該 stage 的可見核心詞（首次粗體、逐詞白話解釋）／最短選擇路徑
4. ## 🚪 進入條件 + ⏱ 時間估算（預設收合；Stage 6 / 7 可省略）
5. ## 📚 必修閱讀（全部必修項目直接可見；只有延伸閱讀收合）
6. ## 🛠 動手練習（核心練習先出現，延伸練習細節收合）
7. ## 🎯 精選 Projects 與學習資源（精選項目直接可見；只有完整 catalog 收合）
8. ## ✅ 進 Stage N+1 前的自我檢查
```

### 渐进式揭露

- 不展开任何 `<details>` 时，读者仍要看得懂“这章要学什么、先做哪一题、成功长什么样”。
- 核心路标的 icon 必须保留并保持一致：`📌` 学习目标、`📚` 必修阅读、`🛠` 动手练习、`🎯` 精选 Projects、`✅` 自我检查。可调整白话标题，但不能在精简时拿掉路标。
- 动手练习的第一个动作优先给可直接复制、贴上或执行的最小成品。不要先叫初学者抄空白模板；空白模板只适合放在读者看过成品之后的自行改写步骤。
- 折叠与否看读者现在需不需要。所有被称为“必修阅读”的项目、精选 Projects、精选学习资源与安全警告保持可见；时间、先备工具、费用、完整 catalog、补充原理、疑难排解与延伸清单预设收合，且 `<details>` 不加 `open`。若一张长表本身就是本章的精选清单，它仍保持可见，不能只因为列数多就藏起来。
- 可被其他页面深连结的 heading 必须留在 `<details>` 外。标题后先给一句成果，再收合详细步骤，否则浏览器会跳到一个仍然看不见的位置。
- 双路径练习仍以 Ollama Path A 为主要可执行路径，但不再一律展开。练习标题、成果与第一个动作保持可见；只有在 Path A 是读者眼前唯一要做的事，而且展开后内容很短时，才可使用 `open`。长程序码与疑难排解预设收合。Anthropic Path B 仍预设收合；外层若已是延伸练习的收合区，内层不得预设展开。

### Reader UX ratchet

- `scripts/reader-ux-pages.yml` 只登记已完成三语迁移与人工复查的页面。未迁移页面不会因新规则一次全部失败。
- `scripts/check-reader-ux.py` 使用保守的 source-level proxy：计算第一次开页时可见 Markdown 的非空白字符。预设展开内容与可见 fenced code 会计入；HTML comment 与收合内容不计入。这是可重复的 ratchet，不宣称等于浏览器 DOM 字数。
- 每页分别设定三语字数上限、预设展开数量、必须留在 `<details>` 外的精确 heading／anchor、核心词契约，以及分组资源表的 `rowspan`。完成一次精简后只能维持或收紧，不可静默放宽。
- 时间、先备条件、环境、费用、预算、选修、补充资料、疑难排解与完整 catalog 可预设收合。必修阅读、精选 Projects 与精选学习资源直接可见。
- Gate 只证明可量测的结构没有倒退。第一次读者能不能用自己的话说出下一步，仍要在人工审查确认。

### 公开入口固定结构

三语 `README*` 与 `index*` 必须把真实路线说成“8 个主题 Stage，加上 Stage 0 准备关与
Stage 7.5 进阶阅读站”，合计 10 个学习站；不能只写 8 stages 后又突然出现 0 或 7.5。
首页卡片依序显示 Stage 0、1、2、3、4、5、6、7、7.5、8。README 的路线表把最后一栏
用来回答“做完会得到什么”，不在首屏排满周数；Track A／B 的完整估算保留在一个预设
关闭的 `<details markdown="1">`，方便需要规划的人查看。

README 的必读入口、精选专案、相关资源与两条 track 保持可见。练习说明先让读者直接
复制／执行 `starter.py`，一次只改一件事并重跑测试；不要求先抄空白文件或整份重写。
三语 banner 是本次明确核准的动画 SVG 试版例外；同一 `1672×941` 版面显示 Stage 0–1–2 后分流；Track A
固定是 `A1 → A2 → Stage 5 → A3 → Stage 8`，Track B 固定是
`3 → 4 → Stage 5 → 6 → 7 → 7.5 → Stage 8`，最后才接五条角色路线。图上不放周数、
月份、每周时数、价格、版本、年份或 stars；箭头、文字、icon 与框线不得重叠。

Banner 沿用原有的插图、配色与 13 个代表性图示。A 是用现成的 Agent，B 是打造自己的 Agent。两条路线保留原本的学习顺序。18 秒循环中，光点依序标示共同基础、A 和 B，收尾时五个角色同时淡亮，提醒读者可按需求选读。标题、卡片和接线固定。

三份 PNG 从同版 SVG 内嵌的原图解码输出，沿用原档名；减少动态模式只显示这张原图。README 的 banner 下方不再放静态图或文件站捷径，避免首屏重复入口；文件站仍可从下方徽章与手机阅读提示进入。PNG 继续供文件站的停止／播放控制、无 JavaScript 或系统偏好减少动态时的 fallback，以及 PDF 组稿。GitHub 是否播放必须以 README 嵌入实测，不能把文件预览等同 README；不支援时 SVG 本身仍须呈现完整静态内容，不转 GIF，也不提高图片容量上限。

下方角色图用同一套五张卡片和各语言的第一个练习说明能试做什么。保留原画图示，一次只动一个，最后两秒静止。README 以图下的表格连到练习，文件站则提供可直接点击的角色卡片。研究、开发、教学、知识工作和日常使用是平行选项。

角色图仍是 lazy／async 的下方图片，保留图片与 caption 的原图入口，加上与顶部共用的停止／播放控制。系统减少动态或无 JavaScript 时用同版 PNG，PDF 也用 PNG。动画 SVG 例外目前只限 `banner` 与 `branch-decision-tree`，不推广成全站重画 SVG。README 课程地图沿用封面动画和章节表。旧图把 A3 排在 Stage 5 前面，也漏了 Stage 7.5，已移除。

### Setup guide 固定结构

`resources/setup-guide*` 是零背景读者的入口，不是工具安装百科。固定可见顺序为“这页能帮什么 → Web／Desktop／IDE／CLI Agent／API 五选一 → 七个核心词 → 五个必读官方起点 → A–E 的成果与第一个动作 → 完成检查 → 下一站”。读者选一条路即可，不把五种入口写成由简到难、也不要求全部安装。

必读官方起点、五星编辑推荐、API Key 三不规则、`.gitignore` 先于 `.env`、可直接复制的 hello world 与 A–E 深连结保持可见。完整 Web／Desktop／IDE／CLI catalog、其他 Provider、替代安装、系统条件、排错、`CLAUDE.md` 与 Skill 完整范例可以收合；7 个 `<details markdown="1">` 全部预设关闭。完整入口表用 `4／4／5／7`、必读表用 `2／1／1／1`、Provider 表用 `7／1` 的真正 rowgroup 合并分类。

安装命令、验证方式、API Key／authentication、Provider 入口与专案状态使用 90 天 freshness marker。固定价格、免费周期、促销 credits、没有来源的“最便宜／最强”与 Node-first 旧安装路径不得写回。这页的五门选择表比装饰性概念图更直接，所以不为了版面齐全而新增图片。

### Examples index 与 Agent 工具分类固定结构

`examples/README*` 是可执行范例的入口，不再复制 Stage 1 的完整模型与价格 catalog。固定可见顺序为“五个核心词 → 四个学习目标 → 三份必读 → 第一个 Mock 命令 → Path A／B／C → 实际资料夹索引 → 三个本机预设 tag → 资料夹契约 → 六笔评分资源 → 完成检查”。实际资料夹数、Ollama tag 与下载大小由 fact pack 和测试锁定；环境、费用、Windows 编码、贡献与排错预设收合。必读、Stage 索引与完整 `2／2／2` 资源表保持可见。

`resources/agent-paradigms*` 用三条独立轴教工具分类：**Identity** 说工作、**Surface** 说入口、**Deployment** 说位置；不再把 IDE、Terminal、Provider 选择、Cloud 与 Edge 写成五个互斥产品型态。OpenCode／Pi 是 Coding Agent／Harness，OpenRouter 是 Router，Ollama 是 Local Runtime；Subagent 是工作分派方式。必读、Subagent 定义与完整 `5／2／2／3` 评分资源表保持可见；生活情境与部署安全细节可收合。不得冻结 stars、provider 数、VPS／硬体价格、推理上限或“零资料外泄”等绝对承诺。

### Resource hub 固定结构

`resources/README*` 是工具柜入口，不是第十三份教材。固定可见顺序为“我现在卡在哪里 → 五个资源类型核心词 → 12 份完整参考资料 → 回主线的位置 → 30 秒完成检查”。全部 12 份入口保持可见；只有“为什么分档”与 maintainer 规则放进两个预设关闭的 `<details markdown="1">`。

完整表固定使用 `4／2／3／2／1` 五个 `<tbody>`，以真正的 `scope="rowgroup"` 与 `rowspan` 合并同类型栏位。三语档名、顺序、用途与限制一致。不要放容易漂移的行数、GitHub stars 或旧产品名称；新 reference 必须有独立工作、被至少三个 stage／track／branch 使用，否则留在原章节。

### 课程地图固定结构

`resources/courses*` 先帮读者选一门课，不做证书排行榜。可见顺序固定为“五个证书／课程核心词 → 按需求选一条 → 13 笔精选课程与学习路线 → 可直接复制的五行作品证据卡 → Stage 3／4／7 返回路线”。证书限制与清单维护方法可以收合；精选课程、编辑评分与作品卡保持可见。

13 笔主资源依 `3／6／2／2` 分成免费打底、建构与上线、较长系列课、中文供应商路线。每组使用独立 `<tbody>`、`scope="rowgroup"` 与真正 `rowspan`；一列只放一个主课程 URL，中文伴读等补充入口放在表格外。星等只表示教学价值、实作完整度、更新状态与可转移性，不表示证书排名，也不保存 GitHub stars。

**Certificate of Completion**、**Skill Badge**、**Professional Certificate** 与 **Certification Exam** 必须分开定义。没有官方证书条件就写未明示，不自行补成“免费证书”；费用、cohort、证书、评量与 repository status 使用三语一致的 90 天 freshness marker。官方页证明课程与证书事实，canonical repo 证明开源教材状态，第三方文章只能当线索。

### 全站白话规则（ELI5）

这是整份学习地图的共同 gate，不是 Stage 0 的特殊语气。目标是让五岁小孩也能跟得上“现在要做什么”，但不把技术内容写错或写成幼稚口吻。

- 技术词第一次出现在可见教学文字时，用**粗体**标出；紧接着先说白话用途，再保留正确术语。例如：“让程序拿资料的入口（**API**）”。页面 H1 可以直接使用章名，但正文第一次使用仍要套用这条规则。
- 渐进式揭露只能收起次要细节。后文、练习或 self-check 会用到的核心名词，必须留在可见主线，并在第一次出现时用白话解释；不能为了缩短页面而删掉。
- 一句只说一件事，一个步骤只要求一个主要动作。长句拆开，缩写与 jargon 不可在可见主线中突然出现。
- 指令、档名、错误码、模型名称、价格与数字保持精确；ELI5 不能拿来删除必要条件或安全提醒。
- 若一个概念需要多段说明，主线先留一句“它有什么用”与下一步，完整原理放进预设收合的 `<details>`。
- Review 时不只问内容是否正确，也要问第一次来的读者能否在不展开选单时，说出下一步与完成标准。

### 核心词契约

- 每个完成回溯的 Stage／Track，都要在第一个练习前放一个可见核心词区；不能藏进 `<details>`。
- 每个词独立说明“它是什么、像什么、这章用它做什么、正确技术名称”。先用白话搭桥，再保留英文名、缩写或规格名称，让读者之后查得到。新建或轮到阅读体验重整的页面，若有四个以上核心词或可分成两组以上，使用一张保持展开的合并表：分类、正式核心词、白话说法、本章用途／技术界线；同组使用独立 `<tbody>` 与真正 `rowspan`，不在表格前后再复制同内容速记。尚未重整的既有页面依 stacked PR 顺序迁移，不在单一 PR 一次改写全站。
- 核心词只收后文、练习或 self-check 真的会用到的概念。普通名词不为了凑数拉进来；也不能为了缩短页面删除重要术语。
- 三语使用相同概念 ID 与顺序，内容意思一致。翻译可以自然，但不能一种语言多讲限制、另一种语言少讲用途。
- `scripts/reader-ux-pages.yml` 的 `core_terms` 会锁住核心区与第一题的位置、第一次可见用法的粗体、定义标签顺序和最低解释长度。这是结构 gate；比喻与定义是否正确仍由人工 review 判断。

### 概念图契约

- 图只整理已经用白话定义过的关系，不能让新名词先在图里突然出现，也不能用图片取代可搜寻、可翻译、可被萤幕阅读器读到的正文。
- 全站预设沿用主页 README 的舒服、清楚、简单、直白风格：奶油白底、深蓝主字、少量亮色、圆角卡、简单线条 icon、充足留白与一个主要阅读方向。每张图只回答一个核心问题；放不下就拆图，不能缩字硬塞。
- 新画或重画的概念图优先以现行 **GPT-Image-2.5 Sunburst** 产出 PNG，不用临时 SVG 代替；若执行工具没有暴露可选 model ID，只记录“使用目前内建 image generation”，不能假称指定了 Sunburst。旧图不因这条规则一次全部重做；轮到该章重画时才套用这个 ratchet。
- 三语页使用同一画布比例、构图、格线与语意，各自引用 `.png`、`.en.png`、`.zh-Hans.png`；每张都要有在地化 alt text。三语卡片位置、外距、内距与同层高度保持一致。
- 箭头只走留白通道，不穿过文字、icon 或其他卡片；arrowhead、icon、标签与框线不得互相重叠。所有同层卡片依共同格线、等高与一致内距对齐。
- 型号、价格、数量与状态等易变事实，必须和正文采用同一官方证据。没有通则就不用看似精确的固定数字。
- 产出后逐张以原尺寸人工检查安全边界、文字、繁简字形、箭头方向、共同格线与对比，再跑 image-locale gate 与三语网站 build。任何文字、icon、箭头或框线重叠都视为失败，不用“缩小看还可以”放行。
- 发布站由 `mkdocs_hooks.py` 统一替非首屏教学图加 lazy loading、async decoding 与可键盘操作的原图入口；README 顶端 banner 保持 eager。不要在各章重复手写 HTML。新增或替换图片时必须通过 `check-image-delivery.py` 的单图、单页、总量与 rendered-HTML ratchet；若要放宽上限，PR 必须附浏览器量测与理由。人工另以 320／375／768／1440 px 检查图、caption、表格与触控目标，不能把“没有 overflow”当成图中文字已可读。

### Glossary 固定结构

- Glossary 是查字入口，不是一般章节。快速地图、工具身分表、每个词的 heading 与一句白话定义都保持可见，让搜寻、深连结与萤幕阅读器直接找到答案。
- 只有 maintainer 用的完整分类表、来源与查核说明可以预设收合。不能把重要词的最短定义藏进 `<details>`。
- 工具身分要分清 Provider API、Router、Model Runtime、Coding Agent／Agent Harness 与 Agent Framework；同一个产品能连到别的层，不代表它们是同一种东西。
- 型号、价格、context 与固定 token 换算不在 Glossary 复制快照；Glossary 连回有 freshness gate 的章节或官方文件。协定版本与产品状态只写已查证范围，不用第三方排名补空白。

### 易变资讯与查核日期

- 模型名称、价格、context、授权、preview / GA / deprecated 状态，只能引用供应商正式文件、release notes 或官方 model card。
- 有易变资讯的页面把 ISO 查核日期用小字放在受影响的表格或段落附近；只有该内容本身是补充资料时才可跟着收合。页首 `freshness` HTML comment 不显示，但要写繁中 canonical 路径、`verified_on`、scope 与最大查核周期，且三语完全相同。
- 可见日期只写查核范围与日期，不加通用的永久性提醒。超过建议周期由排程提出 warning；缺少 marker、格式错误、未来日期或三语不一致则由 gate 阻挡。
- 后续每个 stage 使用独立 PR 完成事实查核、繁中定稿、三语复查与 review，不建立跨全站的大型 freshness diff。

**已知例外**：

- **Stage 0**：prerequisite gateway，学习目标后先放可见核心名词、概念图与真实 Commit 范例，再做单一整合练习、短版完成检查与 18 笔评分学习资源；只有时间、环境与补充练习预设收合（见“Stage 0 为什么可以 skip”）
- **Stage 5**：分 7 个核心 sub-stage（5.1-5.7）+ 5.8 SDK（选修、包成产品或服务才需要），每个 sub-stage 各有自己的 学习目标 / 必修阅读 / 动手练习 / 精选 Projects
- **Stage 6**：直接跳过进入条件 section（前面 stage 已隐含 prerequisite）；Stage 7 仍保留可见进入条件，让读者先确认 Stage 4／5／6 的必要基础。
- **Stage 7 Eval**：先教 **Outcome**，再教完整 **Eval Case**、**Eval Suite** 与 **Reviewed Eval Set**；最后才补充 Golden／Reference Set 等外部常见名称。Eval Case 至少交代 input、initial state、success criteria、forbidden actions、optional reference answer、grader 与 case metadata。Golden Set 不只是 input，也不等于训练资料或 Few-shot；Development cases 用来调整，frozen holdout 只在 release candidate／最后验证使用。报告保留 dataset version、split、trials、grader、Outcome、Trajectory 与 baseline；不能把 20–50 cases 说成所有专案的硬性最低数，也不能因单次随机失败直接判定 regression。
- **Stage 7.5**：reading-map（进阶概念 + reading path），没有 动手练习、只有轻量 self-check——是 production 之后的 frontier 概念地图，不写 code
- **Stage 8**：两轨共用的 interface 选择 hub。可见主线先定义 8 个粗体核心词，再用平行选择图分清 Search／Fetch、Browser Use、Computer Use、Sandbox，接着保留四道安全检查、两题第一步、五笔精选入口、22 笔完整五星资源与短版 self-check。Computer Use／benchmark、Browser Use、Sandbox、两轨进阶做法、安全案例与未来介面放进 9 个预设关闭选单；完整资源表固定用 `5／6／4／5／2` 五个真正合并的 rowgroup 并保持可见。四张介面卡不是固定升级顺序，旧 heading 以空 anchor 保留深连结。

每个 section 的功能：

### 学习目标
- 必须**可量化**（不是“了解 X”，是“能用 PyTorch 写一个 ReAct agent”）
- 4-6 个 bullet（多会 dilute、少会缺失）
- 每个 bullet 对应 1 个 self-check question

### 进入条件
- Stage 跳级者的 self-test：“你已经会这些就能直接从这个 stage 开始”
- Stage 0 没这个 section（Stage 0 本身就是 entry condition）

### 必修阅读
- 3-5 个 link（多会读不完、少会 under-cover）
- 该 stage 开始前 / 中 / 后都行，但“不读就跟不上”是判准
- 偏好官方 doc / 经典论文，不放长部落格
- section heading、阅读目的与全部必修连结直接可见；延伸阅读才收合，避免把“必修”藏起来后又要求读者记得打开

### 动手练习 Projects
- 通常 3-5 个（Stage 1 / 3 因为要 cover 多个概念，会到 5-6 个）
- 每个都有具体成功标准（跑出某个输出、看到某个错误等）
- **必须是“不动手就学不会”的东西**——光读光看不算

### Eval 证据契约

- 初学者第一次遇到 Eval 时，先看懂“想要的 Outcome → 一个完整 Eval Case → 一组有版本的 Eval Suite → 人工检查过的 Reviewed Eval Set → 每题怎么判 → 改前基线 → 开发集反复改 → 保留集最后验”；工具与 dashboard 排在概念之后。
- Eval suite 至少记录 dataset version、case ID、split、success criteria／reference、grader、trial 次数、Outcome、Trajectory 与 baseline。安全、成本与可靠性也可以是 regression，不只比较文字质量。
- 能用程序精确检查的先用 deterministic grader；使用模型或人工评分时，留下 rubric、grader 版本与原始证据。空输出、格式错误或缺少必要证据不得预设通过。
- Development／reference cases 可在每次修改时重跑；frozen holdout 不拿来逐次调 Prompt、模型或 Harness，只在 release candidate／最后验证使用。模型有随机性时以多次 trials 与预先写好的门槛判断，不以单次波动阻挡或放行。
- 动手练习 跟 self-check 是 **conceptual coverage 对应**（不是 1:1 编号对应）——跑过 动手练习 后，self-check 整体应该能过；单一条 self-check 可能对应到多个 动手练习
- Stage 5 因为 sub-section（5.1-5.8）结构，动手练习 分散在各 sub-section

### 精选 Projects
- 跑完 动手练习 后的延伸学习
- 精选项目与五星编辑推荐度直接可见；只有更长的完整 catalog、安装细节与替代方案收合
- 每个 entry 照 [style guide](../resources/style-guide.md) 1 schema
- 事实由现行官方文件、规格或 model card 证明；动手路径再搭配知名或广泛使用的代表 repo。人气只能帮忙找候选，不能取代维护、License、安全、用途与限制的查核，也不保存会变动的 GitHub stars 数字。
- 数量：通常 7-15 个（Stage 5 例外，20 个分散在 4 个 sub-section）
- 分类型资源表若同一分类连续出现两列以上，每个分类使用独立 `<tbody>`，分类栏再以 `scope="rowgroup"` 与 `rowspan` 合并；栏位表头使用 `scope="col"`。这让萤幕阅读器与视觉版面读到同一组关系，也不让读者重复扫描相同标签。不同分类不可只因栏位文字相同就跨组合并。

### 自我检查
- **measurable**——能 verify 的不是“了解 X”
- 通常 4-6 个 checkbox（依 stage 范围调整；不固定数）
- binary judgment（会 / 不会），全部能勾才算通关

---

## 动手练习设计原则

### 为什么必跑、不能只是读

Stage 3 的 6 个动手练习是整个 catalog 最重要的设计决定。理由：

agent 写过 vs 没写过 ≠ 多读一篇 paper vs 少读一篇。写过的人后面学 LangGraph 知道 framework 在抽象什么；没写过直接学 framework 会被 magic 困住。

所以 Stage 3 结尾的 gate 会直接检查：读者能否说出 `schema → call → execute → result → answer`，并写出有 allowlist、参数验证、最大步数与停止条件的 loop。跳不过就回练习 1 或 3 重跑，不必重读整章。

### 具体成功标准（不是“了解 X”）
反例：“了解 ReAct pattern”→ 不可量化
正例：“给 5 个工具的 agent 完成『找台北人口除以纽约人口』的多步推理”→ 可量化

### 数量
- 3-5 个是 sweet spot
- 多会 dilute（读者觉得负担大、跳过）
- 少会 under-cover（譬如 Stage 1 只有 3 个 动手练习，但要涵盖 API call / token / pricing / cross-provider / error handling / local LLM——所以该 stage 后来补到 6 个）
- Stage 3 也是明确的 6 题例外：完整来回、多工具、ReAct loop、多步任务、错误处理与 schema eval 各自有不同成功条件；主线先要求 1–3，4–6 作为稳定性加固，避免一次造成负担。
- Stage 5 先用五题累加练习带读者动手，再以 5.1–5.8 作为分主题延伸入口；不要把每个延伸入口误写成各自都有 2–3 题

---

## Entry 选入 / 排除原则（补强 [style-guide](../resources/style-guide.md)）

style-guide 讲格式、用词、license。这份补跨 stage 的考量：

### 跟 stage 核心问题的相关度
entry 的“教什么”应该是该 stage 核心问题的一个答案的具体实作。

- Stage 1 核心问题：LLM 是什么。→ Anthropic Cookbook（教怎么用）✓、rasbt/LLMs-from-scratch（教内部）✓
- Stage 1 核心问题不该 cover：tool use（那是 Stage 3）、memory（那是 Stage 6）

### Entry 不重复
- 同一 repo 在不同 stage 出现要有不同 framing（譬如 `obra/superpowers` 在 Stage 5 是 SKILL.md collection，在 for-developer 是 TDD skill）
- framing 重复的 entry 要删一个

### 广度 vs 深度
- 同类型只收足以说清楚取舍的代表入口；数量本身不能证明完整或有用。
- 同 audience 的项目要各自补上不同工作、限制或部署形状；只换名字但 framing 相同的 entry 不重复收录。

---

## 公共资源入口与 catalog 的固定阅读形状

公共资源分成三层，不能把首页、索引与完整 catalog 混成同一堵工具墙：

1. `RESOURCES.md` 先让读者按工作选路，直接看见 **MCP**、**Skill**、**Plugin** 三个核心词、五个安全起点与 16 笔有编辑评分的精选资源。精选表使用 `4／3／4／4／1` 五个真正合并的 rowgroup；只有挑选规则与补充治理可以收合。
2. `resources/README.md` 直接显示七个工作入口；维护者说明与补充导览预设收合。
3. `resources/mcp-skills-catalog.md` 直接显示全部工作分类与每类安全边界；完整 entry 放在各分类的预设关闭 `<details>`，因为读者只在需要该工作时才展开。机器可以计数，读者页面不宣告会自然漂移的总数。

三语必须保留相同的 entry URL、顺序与 `⭐⭐－⭐⭐⭐⭐⭐` 编辑推荐度；评分不是 GitHub stars，也不是客观排行榜。官方状态、hosted endpoint、认证、权限与 service availability 以供应商文件为准；社群 repo 的 canonical owner、redirect、archive、license 与维护讯号由 repository-freshness workflow 扫描，再由人判断。没有 release 或较久未 push 只能是复查讯号，不能自动删除仍稳定且有教学价值的工具。

catalog 不使用 popularity 排名、固定 GitHub stars、固定安装时间、会自然改变的整合数、免费额度保证、单一 last-commit 日期或永久模型分工。高影响工具先教测试资料、read-only、最小权限与人工核准；金融 entry 必须明说不是投资建议。`modelcontextprotocol/servers` 只作 reference implementation，不当成 production 推荐清单；产品显示名称使用 Gemini Notebook，旧的 NotebookLM 只留在 package、URL 或历史识别说明。

---

## Self-check 怎么设计

### Measurable 是核心
反例：

- “了解 LangGraph” ❌
- “能解释 LangGraph 为什么用 graph” ❌（subjective）
- “能写一个 LangGraph workflow 含 conditional edge + checkpoint” ✓（binary）

### 跟 动手练习 对应（conceptual coverage，不是 1:1 编号）
跑完该 stage 全部 动手练习 之后，整份 self-check 应该能过。但**不要求 Hello-N 对应 self-check N 号这种编号 mapping**——一条 self-check 可能 cover 多个 动手练习，反之亦然。范例：Stage 3 的 self-check 第 1 条“定义一个 tool schema”对应 练习 1，但 self-check 第 2 条“不靠 framework 写 ReAct”其实是 练习 3 的能力。

### 例外：abstract concept check
有些核心问题很难 measurable（譬如“为什么 agent 需要退出条件？”）——这时用“**能不能口头解释给朋友听**”做替代。但这种 check 不该超过 self-check 总数的 30%。

---

## Stages 之间的衔接

### 为什么 4 → 5 → 6 → 7 → 8 是这顺序
- 4 framework 后 → 5 Claude Code 生态（为什么 Claude Code 是核心？因为它把 5.1-5.4 的概念集成在一个工具里）
- 5 → 6 memory（agent 有 framework 之后才会问“怎么记住”）
- 6 → 7 multi-agent（单 agent + memory 都会了，才考虑多 agent）
- 7 → 8 agent 操作介面（agent 本身盖好了，才学怎么让它操作 API 以外的真实环境：萤幕 / 浏览器 / sandbox）

不是纯线性——Stage 4 有“memory peek”指 Stage 6（“LangGraph 有 checkpoint，那是 memory 的东西，到 Stage 6 会讲”），让读者知道延伸但不卡关。

### 跨 stage walkthrough 怎么用
[`walkthroughs/build-first-agent-in-7-steps.md`](../walkthroughs/build-first-agent-in-7-steps.md) 用同一个 Paper Summary Bot 串完 Stage 1 到 7，再以 Stage 8 的最小介面与安全出口收尾。这份是 stage 之间衔接的 ground truth：每个 stage 结束时 Agent 应该长什么样，下一 stage 怎么增加新层。

Walkthrough 的固定 production 收尾是 `Eval → Observability → Human Approval／Checkpoint／Resume／Recovery → Deploy → Stage 8 最小介面`。Stage 6 之后必须保留一个有明确 step budget 与 typed result 的 current-agent 入口；Eval、trace 与部署全部调用它，不得退回较早、功能较少或安全边界较弱的示范。必须让 **Outcome** 与 **Trajectory** 都能被检查；敏感外部写入前先停下，checkpoint 与 idempotency 支援安全 resume；遇到来源、Eval、预算、approval 或 ledger 冲突时，`needs_review` 是正式安全出口。Stage 8 先选 API／Fetch，只有任务真的需要才升级到 Browser Use、Computer Use 或 Sandbox。

如果某个 stage 改了结构（譬如 Stage 6 换了 vector DB、Stage 7 改 production 顺序、Stage 8 改介面边界），walkthrough 也要同步改——这是 maintain cost，但确保 stage 之间真的能串得起来。

---

## ⭐⭐ 标记为什么放 Stage 5

两个原因：

### 1. 这 stage 是 Claude Code 用户的核心
Repo 名字是 `awesome-agentic-ai-zh`，受众偏 Claude Code 用户。Stage 5 是这个生态的完整教学——不会这 stage 就不算懂 Claude Code。

### 2. 内容量比其他 stage 偏大
- 多数 stage：1-2 周、7-15 个 entry
- Stage 5：3-4 周、4 个 sub-section、20 个 entry
- Stage 7 也大（22 个 entry），但结构是 flat 的——Stage 5 的 sub-section 结构是它特别需要 ⭐⭐ 提醒的原因

所以额外加 ⭐⭐ 提醒读者“这个 stage 比较大、结构比较复杂，别跳”。Stage 3 加 ⭐ 是因为“Hello Agent 是整个 catalog 最重要的转折点”（不写 ReAct 写不出 agent）。

---

## Stage 0 为什么可以 skip

Stage 0 不是 stage——它是 prerequisite gateway。

- Python / git / CLI / JSON 已经会的人 → 直接 Stage 1
- 不会的人 → 用一个不需帐号或 token 的小工具，同时练 Python、API、JSON、CLI 与 Git

Stage 0 的可见主线固定为“skip 条件 → 4 个学习目标 → 核心名词 → Git／GitHub 概念图与真实 Commit 范例 → 1 个整合练习 → 短版完成检查 → 18 笔评分学习资源”。时间、环境与分项补充放进预设收合的 `<details>`。核心名词依程序与执行、资料与介面、平台与专案、认识专案、修改与协作分成 `4／4／3／3／5` 组；先区分 Python、Terminal、CLI、Shell，再解释 API、资料格式及 GitHub 协作。图前须定义 History／Diff。Commit 保存本机版本，Push 上传工作线，PR 提出检查，Merge 合并；作者、时间、说明与识别码可供追查，但作者标签不等于身分验证。公开不代表开源，使用前要查看 License。浏览器观察不要求帐号或建立公开 Issue／PR。它存在是为了**让真的初学者不会在后面 stage 卡住**，但不把这个 repo 变成完整的 Python 或 Git 教科书。

---

## 不在这份的内容

- **个别 stage 的 entry 详细**：见 `stages/0X-...md` 本身
- **branch 设计理由**：见 [`../branches/DESIGN.md`](../branches/DESIGN.md)
- **entry schema / 用词规范**：见 [`../resources/style-guide.md`](../resources/style-guide.md)
- **跨 stage 范例**：见 [`../walkthroughs/build-first-agent-in-7-steps.md`](../walkthroughs/build-first-agent-in-7-steps.md)


### GitHub 原生表格与网站排版

学习资源表同时服务 GitHub Markdown 与文件站。原生 Markdown 表格用置中的 `markdown="1"` 外框，说明栏明确靠左；HTML 表格置中，合并分类与短评分置中。资源栏改用没有段落预设留白的 `div[data-field]`，保留所有资料、URL、星等与分组。GitHub 会移除 class／data 属性，所以原生版须靠可接受的 HTML 排版，不能用手机文件站的 CSS 通过来代替验收。reader UX 量测不把表格对齐冒号算成新增叙述，也不能为了计数而插入改变原始 HTML 巢状关系的容器。

桌面资源比较优先五栏：分类、专案／文件、推荐度、用途、限制；资料不足不硬凑五栏，也不新增星等。GitHub Markdown 保留多栏比较；文件站在手机／平板可将同一份资料直向排满宽。说明文字靠左，分类与星等可置中；置中的是整张表，不是所有叙述。

路线与选路表需另做名称换行验收：完整章名与入口不能因栏宽留下孤字。依实测选择名称栏宽，长名较多的路线保留自动栏宽；手机文件站将同一份资料满宽直向排列。这不是新增教学内容，也不缩短正式名称来配合栏位。


### Stage 0：从改文件到 GitHub 的截图导读

- 用读者自己的练习储存库串起 Branch → 编辑／存档／检查 → Staging Area → Commit → Push → PR／Review → Merge → Pull。本机与 GitHub 分开说明；先定义 Clone、origin、暂存区、Fork 等新词，不假设新手已懂。
- 重要操作顺序、三张截图的逐号文字说明都直接可见；原有 Python／API 主练习、名词表与 18 笔五星资源保留。新增内容需经新手冷读后才重新设定 Stage 0 的可见字数上限，其他页面不放宽。
- Commit、PR／Merge、Issue 使用本专案的真实公开页面。以红色框与编号直接指认栏位，再对照同号说明。三语共用取景与编号，各自使用对应语言的标注；原始 GitHub 介面不翻造。
- 作者与提交者、Commit 时间与 Push 时间分清楚。Merged 表示已合并；Closed 只表示结束追踪。自己的储存库可自行检查，合作专案的批准要求依实际规则；不能把 Checks 数量当成通过证明。
- 手机提供完整可见的逐号说明与原图放大入口。教学红框不是 Diff 的删除标记；截图若只圈新增行，必须明说其他差异到原页查看。
