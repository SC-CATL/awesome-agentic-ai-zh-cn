# Branch 设计笔记

> 这份是给 maintainer 看的内部文件，**不是读者面向的内容**。
>
> 5 个 branch 怎么分、entry 怎么判断该放哪、什么时候要不要新开 branch——这些设计决定的记录。新 maintainer 接手时看这份就懂为什么是这样分。

---

## 为什么是 5 个 branch（不是 3 个或 10 个）

### Branch 跟 Track 的关系

5 条 branch 设计成 **两条轨道走完都接得上**：

- Track A 完成 A3 → 从 branches 选一条继续
- Track B 完成 Stage 7 → 从 branches 选一条继续
- Branch entry 的 curation 标准**不依轨道区分**——同一个工具不论是 Track A 用法（用现成 CLI）还是 Track B 用法（自己接 SDK），都放在对应 audience 的 branch 内

**例外：for-everyday-users branch 可以直接进入**——不一定要走完轨道。这条 branch 的目标读者是“Claude.ai / ChatGPT 重度用户，想用 AI 但不一定想 build”，他们可能根本不需要碰 Track A 或 B；branch 内也明确标示“不一定要走完整条主干”。其他 4 条 branch（researcher / developer / teacher / knowledge-worker）预设读者已走完一条轨道。

Branch maintainer 应该意识到：**进来看 branch 的读者背景可能差很多**——刚走完 Track A 的人对 framework 内部不熟、刚走完 Track B 的人对 CLI 操作可能不熟、直接进 everyday-users 的人对 Stage 0-2 都可能跳过。Branch entry 的 prose 要尽量让这几种读者都看得懂。

### 太少（≤3）的问题
3 个会强行把多个 audience 塞同一条，譬如“professional”涵盖 dev + researcher + knowledge worker——但他们的 pain point 完全不同。研究者要 grounded citation，开发者要 git-native，知识工作者要 email triage——硬挤成一条 branch 会让 entry 互相 dilute。

### 太多（≥7）的问题
audience 切太细会：

- 每个 branch 都很薄（没几个 entry），读者觉得不被照顾
- 边界开始模糊（资料科学家 vs 机器学习工程师？产品经理 vs 顾问？）
- maintain 成本变高（要看的 branch 变多）

### 5 是 sweet spot
4 个职业（research / dev / teach / knowledge work）覆盖大部分专业场景；第 5 个 everyday users 收尾“不写 code 的纯用户”这条没被任何职业 branch 照顾到的 audience。

**判准**：每个 branch 都应该对应到一个**读者一秒就能自我认领**的身份标签。如果 maintainer 自己都要想 30 秒才能决定一个 entry 该放哪，就是 branch 切得不够清楚。

---

## 5 个 audience 的核心 pain point

每个 branch 都是响应一个具体 pain，不是涵盖一整个职业生涯：

| Branch | 核心 pain | branch 主要响应 |
|---|---|---|
| 🔬 研究人员 | “我要 review 100 篇 paper、写 lit review，但时间不够” | 文献 RAG、Outline-driven 写作、Zotero 整合 |
| 💻 开发者 | “我有 10 个 PR 要 review、每个 codebase 都不同 convention” | git-native CLI、IDE coding agent、code review skill |
| 🎓 教师 | “备课要花 4 小时、我手上的 prompt 都太通用” | 学科特化 prompt、课程素材、评量自动化 |
| 📊 知识工作者 | “每天信箱 100 封、会议纪录要转成 action items、隔天还要写 weekly report” | Email triage、会议纪录、自动化 workflow |
| 👥 日常用户 | “我不写 code，但想用 AI 改善生活，不知道从哪开始” | 按工作选 Chat surface、App／Connector、CLI Agent 或 Local LLM Runtime |

每个 branch 的 entry 选入都应该回到“能不能解决核心 pain”这个问题。如果不能，就是 entry 该放别的地方。

## Branch 页的阅读顺序

加入 `scripts/reader-ux-pages.yml` 的 Branch 不是工具仓库。读者第一次打开页面时，必须依序看到 `📌` 这条路解决什么、`🎯` 四个目标、`🧩` 粗体核心词、`🛠` 一个可直接复制的安全任务、可选入口、必修阅读与 `✅` 完成条件。收合与否看读者是否立刻需要：第一题会用到的来源、推荐入口与安全警告必须可见；时间、帐号、费用、替代方案、进阶流程与排错才放进预设关闭的 `<details markdown="1">`。必修阅读与精选 Projects／学习资源保持可见，因为安全政策、工具身分与下一个入口很容易被忽略。旧深连结的空 anchor 要放在语意相符的新 heading 或收合摘要旁，不能全部堆在页首。

白话只能降低理解门槛，不能删掉专业词。研究人员页要保留 Source、Claim、Citation、Source Verification、Literature RAG、Reproducibility、Private Data 与 Human Review；第一个任务固定教“公开 paper → 三个问题 → 逐 citation 对原文 → 未支持就标出”。开发者页要保留 IDE／Surface、Coding Agent／Harness、Provider／Router、Model／Runtime、Sandbox、Approval、Diff／Rollback 与 Eval／Observability，而且成对列出不代表它们是同义词；第一个任务固定教 `read-only plan → 人工批准 → 小改 → diff → test → 人工 review → rollback`，且不授权 push、merge 或 deploy。教师页要保留 Learning Objective、Scaffolding、Rubric、Formative Assessment、AI Literacy、Student Data、Human Review 与 Academic Integrity；第一个任务固定使用虚构课堂资料，教“目标 → AI 草稿 → 教师检查隐私／事实／偏见 → 学生使用 → 教师观察并修改”。

开发工具的“核心身分”和“Surface”必须分开说明。两栏资源表以有标签的独立段落呈现这两个栏位，不能把它们合成一种工具分类。Coding agent 可以同时有 CLI、IDE、desktop、cloud、CI 或 SDK surface；IDE／CLI 不是互斥产品分类。OpenRouter 是 API Router，Ollama 是 local model runtime，OpenCode／Pi 等才是 coding agent／harness，不能因名字相近而混在一起。

完整资源表保留五星编辑评分，但不保存 GitHub stars。研究人员页固定 15 笔、`3／4／5／2／1` 五组；开发者页固定 14 笔、`4／6／2／2` 四组，补齐现行 Codex 与 GitHub Copilot，并把 Continue、Roo Code 放在维护／历史组；教师页固定 12 笔、`3／3／3／3` 四组；知识工作者页固定 15 笔、`4／4／2／3／2` 五组；日常用户页现为 23 笔、`4／8／4／4／2／1` 六组，其中 8 笔是个人 Agent 产品。五页的必修阅读、精选工具及学习资源预设可见，因为安全入口与工具身分直接影响第一个练习。每组使用独立 `<tbody>` 与真正 `rowspan`；三语的 URL、顺序、评分、状态、授权与安全限制要结构化比对。已封存的 `open_deep_research` 与 Roo Code 只能放历史组；已封存的 Flowise 不放进知识工作者现行推荐组。Gemini Notebook 第一次出现时可附旧名 NotebookLM 帮助辨识。教师页不能把一般消费者帐号写成学校已核准方案；地区、资格与资料条款不确定时要明说。

知识工作者页的九个核心词固定为 **Source**、**Action Item**、**Knowledge Base**、**Private Data**、**Human Review**、**App／Connector**、**MCP Server**、**Workflow Automation** 与 **Approval Gate**。第一题只用虚构会议纪录，固定输出 `Decision | Action Item | Owner | Due date | Source sentence | Needs confirmation`，缺少人名或日期时要标记确认，不得猜测或直接写回外部系统。ChatGPT 现行把 Connector 称为 App，但不同供应商仍可能保留 Connector；App／Connector 是服务内的桥，MCP Server 是协定端点，Workflow Automation 是 trigger／condition／action 的重复流程，三者不能互换。官方 MCP Registry 仍是 Preview，namespace／metadata 验证不能写成安全背书。n8n 的 Sustainable Use License、Dify／LobeHub 的额外商用条件，以及自架工具实际资料流都要明写；固定安装时间、整合数量与 GitHub stars 不进教材。

教师页的安全线与新图都不能暗示 AI 可以自行评分、诊断学生、推测特殊教育需求或用单次输出判定能力。图只表达教师把关循环，不取代 Human Review、校方政策或所在地规则；三语版本必须保持相同五步、同一箭头方向与各自语系文字。

日常用户页的九个核心词固定为 **Prompt**、**Source**、**Private Data**、**Hallucination**、**Human Review**、**App／Connector**、**CLI Agent**、**Local LLM／Runtime** 与 **Approval Gate**。第一题只用虚构讯息，固定输出 `Draft | Facts copied | Needs confirmation`，不能猜测或自行传送。Chat surface、App／Connector、CLI Agent、Local LLM Runtime 是按工作选的四扇门，不是由低到高的 Tier；desktop 只是 surface，不代表功能等级。App／Connector 的能力取决于方案、地区、workspace 与原服务权限；CLI Agent 在写档／执行命令前要有 preview／diff／approval；Local Runtime 启用 cloud model、web search 或云端功能时，不能再宣称所有资料都留在装置。

连接前的“读什么、送去哪、能改什么、怎么收回”四问放在核心词后，保持展开。个人 Agent 的资格、候补状态与重要资料限制也不能只藏在补充选单。Claude Duet 是产品，不是新的模型家族；只更新它自己的查核日期，不重标未复查的其他产品。来源与星等说明必须明示文件查核不等于实测。

日常用户的完整资源表采两栏：“分类”与“资源、用途与限制”。每笔依序显示名称与星等、工具身分、用途、状态／授权、限制；只搬排，不删除原有栏位资讯。分类仍以六个 `<tbody>` 和真正 `rowspan` 合并。外层 `reader-resource-catalog` 使用有名称、可键盘聚焦的 region；手机直接向下读，不把重要资讯藏进收合区，也不把七栏硬缩成窄字柱。

其余四条角色路线沿用相同两栏容器。研究人员、教师与知识工作者每笔依序保留名称与星等、用途、状态／授权、限制；开发者另外保留有标签的“核心身分”与“主要 Surface”两段，最后一段保留原有状态、授权与限制，不拆出未查证的新结论。四页各自的分类名称、资源顺序与分组数量维持上列契约；不能用删列、藏栏、缩小字体或重复星等来假装变短。搬排时逐格比较原始内容，三语核对 URL、星等、栏位顺序与安全限制，再以手机与桌面实际建置页确认。

这四页的 repo 连结优先显示专案短名称，省略作者／组织前缀；完整 `owner/repo` 保留在 URL，不在名称里插入 `<br>` 强制换行。已有清楚的产品名称就沿用，三语保持同一专案与连结。英文研究者的分类以 `Repeatable research and evidence` 对应“可重现与证据”，避免长单字撑宽分类栏；正式名词仍由正文解释。GitHub 原生 Markdown 不载入本站 CSS；验收时检查 table 的 `scrollWidth`，不能只看外框宽度便宣称没有裁切，也不靠不可见字符或被过滤的 `<wbr>` 补救。

文件站在 600 px 以下改为“分类横向标题 → 全宽资源”，不再替左侧分类保留整栏。桌面仍用原有两栏与真正 `rowspan`；两种画面共用同一份内容。必读、名称、星等、用途、工具身分、授权与限制不隐藏、不截断，也不缩字。验收须量测手机资源栏至少占表格宽度 90%，分类在内容上方；只验没有 overflow 不代表好读。GitHub 原生预览另行检查，但不宣称它能套用文件站 CSS。

---

## Branch 之间的边界

判断一个 entry 该放哪个 branch，按这 3 条判准依序考虑：

### 1. 主要 user persona
看上面 pain table——这个 entry 解决的是哪一个 audience 的 pain？通常很清楚。

### 2. 预期动手程度
不写 code 的工具 → 偏 everyday-users / knowledge-worker。CLI / SDK 工具 → 偏 developer。介于中间（譬如 ChatPaper 是命令行但对研究者友善）→ 看 #1 主要 persona。

### 3. 应用场景
同一个工具在不同场景下归类不同。例如：

- **Ollama**：给 everyday-users 是“Local LLM Runtime 入口”，给 developer 是“开发 agent 的本地测试 backend”——两处都要说清 cloud model／web search 不是本机推论；基础模型说明仍由 **Stage 1** 提供。
- **f/prompts.chat**：放 for-teacher（给教师当教材参考）、也放 for-everyday-users（不写 code 也能用的 prompt 库）。

### 灰色地带处理（同一 repo 出现在多 branch）

**规则**：同一 repo 可以在多 branch 出现，但每处要有不同的 **framing**（适合谁、教什么）。**推荐星等预设一致**——同一个工具的客观价值不会因 audience 改变；除非有明确的 audience-specific 理由（譬如“进阶度差太多”），且写进 Notes 解释。详见 [`resources/style-guide.md`](../resources/style-guide.md) 2。

**范例**：

- `obra/superpowers` 出现在 Stage 5、for-developer、for-knowledge-worker、for-teacher
  - Stage 5：作为 SKILL.md collection 范例
  - for-developer：作为 TDD / debug skill 来源
  - for-knowledge-worker：作为脑力激荡 / 规划 skill
  - for-teacher：作为通用写作 skill
  - **4 处都是 ⭐⭐⭐⭐**（这是规则的正例：framing 不同、评等一致）

**反例（不该这样做）**：

- `kaixindelele/ChatPaper` 只放 for-researcher，不放 for-everyday-users。原因：它是研究者专用流程（总结 / 翻译 / 审稿回复），everyday user 用不到也不该被推。

---

## 两种 entry 结构：job-based doors vs flat

### Job-based doors（用在 for-everyday-users）
**使用条件**：入口的能力、风险与使用目的不同，但不是由低到高的升级关系。Everyday users 固定按工作选 Chat surface、App／Connector、CLI Agent 或 Local LLM Runtime；每扇门都在表中先说用途与动手前的安全检查。四列短表比流程图更容易读，也避免读者把箭头误认成必走顺序，因此不再使用 `branch-tier-progression.png`。

### Flat 结构（其他 4 个 branch 都用这个）
单一个 list，照子主题分类（Coding Agents / Code Review / Workflow Tools 等）。
**用 flat 的条件**：audience 内部相对同质——研究者多半愿意动手用 CLI、开发者一定会写 code，没必要分 tier。

### 什么时候从 flat 改成 job-based doors
只有当不同入口的“身分、权限与安全边界”真的不同时才改；不能只因工具比较难，就画成升级阶梯。先问“读者是在选工作入口，还是在学同一能力的进阶版本？”前者用 doors，后者才可讨论 level。

---

## 自我引用排除原则

`WenyuChiou/*` repo 一律不收（已从 catalog 移除 32 instances）。

### 例外（什么条件下作者自己的 repo 才能加回去）
1. 该 repo 在某个 stage / branch 是**唯一够用的选项**（没其他社群替代）
2. 至少 2 个 stage maintainer 签字同意
3. 在 entry notes 明确标注“作者维护的 repo，含利益关系”
4. 加一个“替代品”连结，方便读者比较

**目前 0 个 entry 满足这 4 条**——保持 0 个是健康状态。

---

## 加新 branch 的决策树

先问现有路线是否已能处理这个需求。若能，补一节就好。若仍有一群读者需要不同的学习顺序或完成条件，再考虑开新路线。

<details markdown="1">
<summary>展开新增路线的判断图</summary>

![加新 branch 决策树](../resources/diagrams/add-branch-decision-flow.png)

</details>

### 范例：要不要加 `for-data-scientists`？
- pain 已被 for-researcher 涵盖（文献 RAG、实验设计）
- audience scale 大，但跟 researcher 重叠高
- 结论：不加 branch，但可以在 for-researcher 加“资料科学工具” sub-section

### 范例：要不要加 `for-product-managers`？
- pain 已被 for-knowledge-worker 涵盖（会议纪录、report、跨 team 沟通）
- audience scale 大但边界跟 knowledge-worker 模糊
- 结论：不加 branch，在 for-knowledge-worker 加“产品经理”use case

---

## 5 条 branch 的 maintenance 想法（不是 SLA）

社群 repo 的维护是“能做就做”、不是排程义务。下面是大致方向：

### Review 频率
- 没有强制人工节奏。Content Health 每周整理外部连结与 repository 状态，每月再整理模型与产品 freshness 证据；它不会自动改写或合并教材。
- 有空想动的人 → 跑 `python scripts/check-repository-freshness.py full` 看哪些 entry 搬家、封存、停用或 License 改变，再用 `python scripts/check-links.py --fast` 找失效连结。

### Entry 加入 / 移除节奏
- 加入：看到值得收的就 PR。不必为了“冲量”主动找。
- 移除：archived / 长期没 commit / license 变奇怪 → 看到再标 ⚠️ 或 PR 拿掉。

### 跟 main path stages 的同步
- Stage 改了某个 entry，branch 引用该 entry 的地方顺手更新就好——没做也不会坏。

### Maintainer 自荐 / 退场机制
- 想担任 maintainer 开 issue 自荐就好，不用承诺什么具体期间。“我 review 一次”也算贡献。
- 退场：不需要 ceremony——维持沉默 2 个月，自动视为退场，新人接手
- 详见 [`CONTRIBUTORS.md`](../CONTRIBUTORS.md)

---

## 不在这份的内容

- **个别 branch 的 entry 详细**：见 `for-X.md` 本身
- **stage 设计理由**：见 [`../stages/DESIGN.md`](../stages/DESIGN.md)
- **entry schema / 用词规范**：见 [`../resources/style-guide.md`](../resources/style-guide.md)
