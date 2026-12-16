# 语系变体图 — 生成流程与教训

## 研究人员路线的文献查证图

- `research-citation.png` 采用繁中试读第二版。Codex 内建图像工具以同一张繁中图制作 `.en.png` 和 `.zh-Hans.png`。三张图以相同尺寸与调色盘设定输出，保留可点开的原图。
- 奶油白底，五张细框卡片依序是找论文、查书目、做摘要、对原文、写段落。上方放淡色数字，中间用搜寻视窗、书目、笔记、放大镜和引文图示，底部只留短标签。标题与两个例外情况由正文说明。
- 翻译时维持图示中心和箭头间距。文件站小萤幕只显示图示列，文字由页面语言决定。调整构图时一起检查 320 px 的图示与字距，并确认点图后看得到完整五步。

## 首页动画与角色练习

- 上图沿用原先的两条路线。下图共用繁中原画的五个图示、接线与 1600×900 画布，分别排入三种语言的文字。原始图档取自 `20dc3fb50e3cc605c28d1847701b467f7300e477` 的 `branch-decision-tree.png`。
- 角色名称及练习分别对照五页的第一个练习。一次只动一个图示，最后两秒全图静止。角色之间没有先后顺序。
- 日常重建用 `python scripts/build-role-map.py --png` 或 `python scripts/build-banner.py --png`。把 `--png` 换成 `--check` 可核对 SVG。两支脚本会验证内嵌 WebP 的 SHA-256。静态 PNG 直接解码同一份底图。
- 修改图中文字时才需要用到 `scripts/roadmap-labels.cjs`、原画所在的 Git 历史、Node.js、Playwright Chromium、Pillow，以及 Segoe UI、微软正黑体和微软雅黑。先确认 Node 能载入 `playwright`，再对相应的脚本加上 `--import-original --png`。逐张检查字形、留白和语意后，更新产生器的 `ART_HASHES` 和首图测试中的 PNG 指纹。字型和编码器差异可能影响输出。

> 姊妹档：[`concept-prompts.md`](concept-prompts.md)（Stage 7.5 两组三语概念图的可重产文字与构图规格）。
> 这份记录的是 **2026-08-02 那批 5 张图 × 3 语系** 是怎么产出来的，以及过程中踩到的坑。

## 2026-08-29：Stage 5 的 5.1–5.7 关系与资料流

新增 `claude-code-system-flow.png`、`.en.png`、`.zh-Hans.png`。这组图补上原本选择图没有回答的问题：各零件如何接进同一次工作。三语都固定使用同一个 16:9 亮色版面与四种线条语意：

- CLAUDE.md 与 Skill 用虚线把 always-on／on-demand context 送进 Agent loop。
- Agent loop 与 MCP 用实线交换 request／result；MCP 是外部工具与资料的连线，不是另一个 agent。
- Hook 以独立虚线接到 Agent loop 外框，表示符合 lifecycle event 时才执行；它不能贴在 MCP request／result 箭头上，避免误教成只检查 MCP。文字只说可记录、补充或阻挡，不暗示每种 event／handler 都会阻挡。
- Subagent 用独立 context 工作，只把摘要送回；Worktree 是可选的文件树隔离，不冒充完整 sandbox。
- Plugin 以点线表示它能包装 Skill、Hook、Subagent 与 MCP 设定，不放进 runtime loop。**Plugin 不连到 Worktree**；Worktree 是另外选用的文件树隔离方式，不是 Plugin 内容。

繁中使用 Codex 内建 Image 2.0 产生母版；英文只替换文字，简中再以英文几何作母版，避免繁体字形残留。2026-08-29 再用内建 Image 2.0 移除误碰 Worktree 的橘色 Plugin 点线，其他文字与几何不变。三张最终图皆为 `1672×941`，无模型、版本、价格、排行、benchmark 或 stars。可见底线固定为：Worktree 只隔开文件；安装 MCP server 或 Plugin 前仍要查来源、权限与资料流向。

人工逐张验收标题、八个节点、request／result、summary、optional、Plugin 点线不接触 Worktree、Hook lifecycle event 线与底部安全边界。`scripts/test_stage05_content.py` 另锁住三语引用、尺寸、不同 hash、图确实位于 5.1 前的未收合区、页面不混入其他语系版本，以及 `modelcontextprotocol/servers` 第一次正文出现就是官方超连结。

## 2026-08-28：Stage 8 介面选择图与四道安全检查

新增 `interface-choice-map.{png,en.png,zh-Hans.png}`，并原档名重画
`agent-guardrail-patterns.{png,en.png,zh-Hans.png}`。两组都是 16:9 暖白底、亮色卡片、
深蓝大字与简单 icon；每张由 Codex 内建 Image 2.0 生成，再以原尺寸逐字检查。

介面图先问“你要做什么”，再平行分成四张卡：

- 只读公开资料 → Search／Fetch
- 只操作网页 → Browser Use
- 跨桌面 App → Computer Use
- 执行程序／改档 → Sandbox

顶部固定提醒“正式 API／Typed Tool 优先”。四张卡不是 maturity ladder，也不是一定要
由左到右升级；prompt 明确禁止线性阶级意象。这让正文可以用一张图说清楚“选最小、可检查
的门”，又不会误教 Sandbox 是 Computer Use 的下一层。

安全图把旧的巢状护盾改成四张独立卡：隔离、限制、先问、验证与纪录。第二张只处理网域、
文件与动作 allowlist；第四张才处理结果验证与 log，不再把 destination allowlist 和 output
verification 混成同一件事。箭头表示每次 action 会依序接受检查，不表示四种技术彼此包含。

生成顺序是繁中母版 → 英语／简中各自以母版做 text-localization。每次都提供完整逐字文字表，
只保留稳定概念，不放 model ID、版本、价格、stars、benchmark 或 provider 排名。
`scripts/test_stage08_content.py` 锁住六张 PNG 的最小尺寸、不同 hash 与三语正文引用；
`scripts/check-image-locale.py` 再检查全站 locale 图不会串错。

## 2026-09-13：Stage 7.5 进阶选择图

以 Codex 内建图片生成工具建立 `advanced-agentic-decision-map.{png,en.png,zh-Hans.png}`。
工具未提供可验证的引擎版本，因此纪录不宣称特定 Image 型号。三语使用同一个
`1672×941` 构图：上方是已重现的失败，中间四张平行概念卡，底部是五个只有出现
对应证据才选的候选模式。四张卡不画先后箭头，避免把它们误读成固定阶梯。

四张平行概念卡固定为 Evaluator–Optimizer／Agent-as-Judge、Failure Injection／Chaos Eval、
Autonomy Gradients／Trust Layers、Model–Harness Fit；五个候选模式固定为 Parallel
Exploration、Hierarchical Delegation、Multi-Agent Handoff、Plan–Act–Reflect、Dynamic
Workflows。旧 `concept-cluster` 与 `reading-decision-tree` 六张图在正文引用转移后删除，
仍可由 Git 历史恢复。

## 2026-09-13：Stage 7.5 Model–Harness Fit 图

重画 `model-harness-fit.png`、`.en.png`、`.zh-Hans.png`。第一列依序是选一个 Harness
元件、做删除或简化测试、重跑同一组质量／安全／成本／延迟 Eval；第二列是 Keep、
Simplify、Remove 三张等大的平行结果卡。三个判断是平行结果，不是成熟度阶梯（no
maturity ladder），彼此之间没有箭头。底部固定保留 permission、sandbox、audit log、
人工核准与 rollback 这些长期责任。

三语版本都以最终繁中图作构图 reference，只替换文字。人工逐张确认文字、icon、箭头和
边框无重叠；英文没有 CJK，简中正式术语未被误译。完整逐字文字表与重产限制在
[`concept-prompts.md`](concept-prompts.md)。

人工验收逐张确认：

- 六张图都是 `1672×941`，构图相同而 hash 不同。
- 四张概念卡、五个候选模式、三步测试与三个平行结果数量正确。
- 图不放产品版本、价格、ranking、模型能力或其他易变资讯。
- 正文先解释图中名词，图片只整理关系，不负责第一次定义。
## 2026-08-28：Stage 6 RAG 与 Memory 三路图

新增 `rag-memory-map.png`、`.en.png`、`.zh-Hans.png`。三张都使用 16:9 亮色白底卡片，固定画出三条互不串线的路：文件切成 Chunk、转成 Embedding 并写进 Vector Database；问题取回相关片段、经 Reranking 后产生有来源的答案；重要状态写进 Memory，下一次再读回来。每条箭头只在自己的色框内由左往右，不暗示 Vector Database 会自动写入 Memory。

用 Codex 内建 image generation 产生三个语系，逐张检查节点、箭头、语言与安全提示。独立 review 抓到第一版有跨色框箭头，会让读者误以为 RAG 的资料库与 Memory 是同一条自动流程；最终版改成三个独立色框，Memory 只保留“这次结果 → 选重要状态 → 写入 → 下次读回”与重复图示。简中初稿另在“重要状态／下次读回”残留两个繁体字；最终版已修成“重要状态／下次读回”。图片不放固定 chunk size、top-k、价格、benchmark、模型排名或 GitHub stars；底部只保留“只记必要资料”的资料最小化提醒。三语维持相同 icon、配色、节点与阅读顺序，各自使用在地化文字与 alt text。

这组图固定放在 Stage 6 七个可见核心词之后。图的目的不是取代定义，而是让初学者一眼分清：RAG 是先找外部证据再回答，Memory 是把重要状态留给下一次使用。

## 2026-08-30：Stage 6 RAG 详细流水线重画

重画 `rag-pipeline-overview.png`、`.en.png`、`.zh-Hans.png`，并放回预设关闭的“RAG 基础流水线”。旧图只有两排方块与直线箭头，且没有正文引用；新图沿用 `rag-memory-map` 的亮色白底卡片 house style，明确分成“先整理资料”与“问题来了”两条 lane。Contextualization、query rewrite、fusion 与 reranking 都以虚线和“可选”标签呈现；候选来源并列 semantic、BM25、SQL／Web，不暗示 vector database 是唯一 retriever。

繁中第一版的 `retrieve` 箭头错落在最终答案，视觉检查后改为从可搜寻资料库落到“多路找候选”。英语与简中沿用修正版几何；简中初稿 footer 的“记录”另修成“记录”。三语均不放固定 chunk size、top-k、价格、模型、排名、benchmark、日期或 GitHub stars。

## 2026-08-27：Stage 3 Tool Use 六步图

新增 `tool-use-loop.png`、`.en.png`、`.zh-Hans.png`。三张都使用 16:9 亮色白底卡片，固定呈现 `模型 → Tool Call → 程式驗證 → 工具執行 → Tool Result → 模型答案`，并用盾牌框住程序验证与工具执行。底部只保留三个安全提示：allowlist、敏感动作先问人、设定最大轮数。

使用 Codex 内建 image generation 先做繁中母版，再以母版产生英文。简中直接从繁中母版在地化时，两次残留 `請／設`；最终改用英语版作版面母版重新生成，才得到完整简体字形。三张图均逐字检查标题、六步、中心句与三个安全提示；没有放版本、价格、stars 或其他易变资讯。

最终 prompt 的核心限制是：六张编号卡必须依 `1→2→3→4→5→6` 连接；模型只能提出请求，程序才执行工具；所有文字逐字提供，三语只改文字，不改 icon、箭头、配色和版面。图固定放在 Stage 3 八个核心词之后，先读定义再看关系。

## 2026-08-27：Stage 2 Prompt Engineering 概念图

新增 `prompt-engineering-map.png`、`.en.png`、`.zh-Hans.png`。三张皆为 16:9 亮色白底卡片图，保持同一阅读顺序：

1. Prompt 四部分：目标／资料／规则／输出
2. Zero-shot／One-shot／Few-shot 的范例数量差别
3. Eval → 修改一处 → 再试一次
4. Chain-of-Thought 只画成可检查的编号步骤，不使用“读取脑内想法”的意象

用 Codex 内建 image generation 先做繁中 canonical，再以同一张图做英语与简中在地化。人工校对时抓到初稿把 Few-shot 写成 `2–5`；由于正文已明确说没有通用固定数字，三张最终图全部改成“多个／multiple／多个例子”。另将初稿的脑袋思考泡泡改为 `1／2／3` checklist，避免和“不要索取完整内部思考”的正文冲突。

这组图固定放在 Stage 2 九个可见核心词之后。图片只整理已定义的关系，不代替正文；三语 alt text 也各自描述“四部分、范例数量、检查回圈、CoT 的可检查步骤与隐私边界”。独立 review 又抓出两个视觉问题：英语第二格曾把正文的 `Data` 漂成 `Context`，底部两段回箭头也没有真的从“再试一次”回到 Eval。最终版已把英语栏位改回 `Data`，并以一条由右回左的长箭头形成单一闭环。

## 这批处理了什么

`resources/diagrams/` 的惯例是 `NAME.png` = zh-TW、`NAME.en.png`、`NAME.zh-Hans.png`。
处理前有 5 张图缺 9 个变体，导致 `.en.md` / `.md` 页面**alt text 已在地化、图档还是繁中**。

<div align="center" markdown="1">

| 图 | 结果 |
|:---|:---|
| `multi-llm-delegation-composition` | 补上 `.zh-Hans`，忠实比照既有的 `.png` / `.en.png`（深色霓虹＋厂商 logo） |
| `teacher-ai-use-cases-overview` | 三语重产，**升级为 house style**（彩色卡片＋线条 icon） |
| `teacher-ai-classroom-use-cases` | 三语重产，**升级为 house style**（五栏卡片式） |
| `rag-pipeline-overview` | 三语重产，浅色卡片流程图（**未达 house style**，见下方） |
| `chunking-strategies` | 三语重产，浅色卡片流程图（**未达 house style**，见下方） |

</div>

副档名同时从 `.jpg` 改为 `.png`（house style 那 20 张都是 png，线条插图＋密集文字用 jpeg 会有压缩杂讯），
`stages/06-memory-rag` 与 `branches/for-teacher` 共 12 处引用一并更新。

## 生成方式

**委派 Codex CLI 的内建 image-gen 工具**，不是贴 prompt 到 ChatGPT 网页。流程：

1. 写 brief 到 `.ai/codex_task_<NN>_<slug>.md`（`.ai/` 已 gitignore）
2. `bash ~/.claude/skills/codex-delegate/scripts/run_codex.sh --brief-file <path> --repo "$PWD"`
3. brief 里指定 repo 内的既有图当**风格参考**（Codex 能直接读图档），并附完整逐字文字表
4. **委派者自己逐张开图验收**，不采信 `.result.json` 的 status

风格基准档：`agent-guardrail-patterns.zh-Hans.png` 与
`teacher-ai-use-cases-overview.png`（本批做得最好的一张，可当样板）。旧的
`stack-4layer` 已在 Stage 7.5 渐进式重整时移除，不能再当通用 Agent stack 样板。

## ⚠️ 验收教训（这批最值得记的部分）

### 1. delegate 回报 `success` 不等于做对了 —— 这批四次假成功

<div align="center" markdown="1">

| 事件 | 实际状况 |
|:---|:---|
| `chunking-strategies.zh-Hans` 第 1 次 | 残留繁体 `種` / `純`，回报 success |
| 同上第 2 次 | 修好 `純`→`纯`，**`種` 仍是繁体**，又回报 success |
| rag/chunking house style 第 3 次 | 修好干净度但**整个丢掉 house style** |
| 同上第 4 次 | **根本没改写文件**（时间戳未变），却列出一串“已执行的验证指令” |

</div>

**验收必须是委派者自己看原始产出**，而且要有能分辨的方法。

### 2. CJK 繁简差异在缩图尺寸下看不出来

`種`/`种`、`純`/`纯` 只差一个部件。可靠做法：

- 把有疑虑的文字区块**裁切放大 3–4 倍**
- 拿 repo 里**已知正确的同一个字**当对照
- 分辨重点在偏旁：`种` = `禾`+`中`、`種` = `禾`+`重`；`纯` = `纟`、`純` = `糸`

### 3. 长宽比是客观的风格对齐指标

肉眼判断“风格像不像”不可靠。量长宽比可以抓出版面松紧度的偏移——
本批就是这样抓到 `rag-pipeline` 变体被拉松（繁中 3.20、`.en` 2.86、`.zh-Hans` 2.40）。
现在五组图三语长宽比差异都 < 0.05。

### 4. “改图”比“重新生成”更容易失控

要求 Codex 修改既有图时，它两次都超出范围（擅自重新设计节点、改名），
还引入新缺陷（标签压框、文字被形状边缘裁切）。
**指定重新生成、并附完整规格，比叫它“只修这两点”可靠。**

## 已退役的旧图

2026-08-30 全站引用扫描确认下列旧图已没有任何页面使用，因此移除；
`rag-pipeline-overview` 的旧平面箭头版则由已通过人工检查的 Image 2.0 三语版本取代并重新上线：

- `chunking-strategies` 三语图：内容已放入 Stage 6 渐进式文字教学，不再保留素面流程框。
- `reflexion-persistent-memory-loop` 三语图：内容已整合进 Stage 6 的 RAG／Memory 路线。
- `multi-agent-debate-flow` 三语图：没有页面使用，且深色霓虹风不符合目前主页式视觉规范。
- `branch-tier-progression.png`：角色入口不是必走的升级阶梯，表格比箭头图更不容易误导。

这些图仍可从 Git 历史取回。`check-image-locale.py` 现在也会阻挡新的未引用图档，避免新版上线后又把旧版留在 repository。

## 重产时的检查

```bash
python scripts/check-image-locale.py
```

该 gate 把“同语系变体已存在但页面没用”当错误直接挡，“变体还没做”则记在它的
`KNOWN_MISSING` 白名单里——所以**新增一张缺变体的图会让 build 失败**，不会默默累积。
补完变体后记得把对应的 `KNOWN_MISSING` 条目一起移除。

## 2026-08-29：Stage 7 控制问题图

`agent-engineering-control-questions.{png,en.png,zh-Hans.png}` 取代原本的垂直五层图。
三张皆以 Image 2.0 产生，固定为和主页 README 图相同的 `1672×941` 横式比例；繁中先定稿，
英语与简中再以同一母版做文字在地化。视觉基准是主页 `banner`／`learning-map`：奶油白背景、
深蓝字、亮色语意线、圆角卡、简单线条 icon、充足留白与单一阅读方向。

共同语意契约：

1. Prompt 与 Context 都进入 Harness，但不是完整 Agent runtime。
2. 上半部只画一次 Agent run：Harness 内含 model call、tools、state／logs／results、下一步决定与 Agent Loop。
3. 下半部才画整个长任务：Workflow Graph／Production Orchestration 连接 Goal、Harness run、evidence check、返回路线、human approval 与完成状态。
4. Loop Engineering 另外明写 `Goal → Action → Observation → Adjustment`、预算与停止条件；不得和 Harness 内的一次 Agent Loop 混成同一尺度。
5. 图上以“不是五层”直接阻止严格层级误读；Harness 包住 Agent Loop，上下两个尺度分开；不得画成 Harness 被 Loop 淘汰，也不是章节顺序。
6. 三语使用相同尺寸、形状、箭头、icon、配色与间距，并各自引用 locale 档。
7. 箭头只能走卡片间或专用返回通道；不能穿过文字、icon 或另一个框，arrowhead 也不能压到无关元素。

人工验收除了看文字，也逐一确认：

- Prompt 与 Context 都指向 Harness；Harness 内同时画出 model、tools、state、logs、results、下一步与 Agent Loop。
- 图用 Harness 包住 Agent Loop 与上下两个尺度呈现责任重叠；标题“不是五层”不暗示产品世代或 Stage 2→6→7→5→4 的阅读顺序；正文另外提供 Stage 3、4、7 的入门／加深路线。
- 下方 Workflow Graph 保留 Harness run、evidence check、人工核准、完成与失败返回，没有把每个节点都画成 Agent。
- 所有卡片依同一格线对齐；icon 完整留在自己的圆框内；两条返回箭头都有独立留白通道，没有压字、穿框或互相交叉。
- 英语图没有中文；简中图没有肉眼可见的繁体字；繁中图没有简中用语。

原 `harness-loop-graph-boundary.{png,en.png,zh-Hans.png}` 因把 Harness 缩成“一次执行”且和新图重复而退役；控制问题 PNG 已吸收正确的责任重叠、内外两种 loop 与返回路线，不再让读者同一章看两张近似图。

## 2026-08-29：教师把关循环图

新增 `teacher-ai-review-loop.png`、`.en.png`、`.zh-Hans.png`，取代会把“即时批改”和学生能力推测画成可靠功能的旧 `teacher-ai-classroom-use-cases` 三语图。新图只保留一条可由教师控制的五步循环：

1. 教师写清学习目标。
2. AI 只做草稿。
3. 教师检查隐私、事实与偏见。
4. 学生使用教材。
5. 教师观察学习情况并修改下一轮设计。

用 Codex 内建 imagegen 先产生繁中母版，再以 text-localization 路径产生英语与简中。三张都维持 16:9、亮色白底卡片、同一组 icon、单一路径与回到第一步的箭头。人工逐字确认标题、五步与底部“AI 帮忙，教师决定”；不得出现产品 logo、模型名称、成熟度 badge、分数、诊断、自动评分或自动决策。

共同 prompt 约束：

> Preserve the exact five-step clockwise loop, illustrations, arrows, colors,
> spacing, proportions, and warm off-white background. Use only the supplied
> verbatim locale text. AI drafts; the teacher checks privacy, facts, and bias;
> the teacher observes and revises. No autonomous grading, diagnosis, learner
> score, product logo, badge, extra caption, mixed language, or watermark.

## 首页 Banner 动画

- 原画取自 `ca75de9814a321fb3a3e8db606f082b2c2422124` 的三语 Banner。保留各语言原有的 1672×941 版面、箭头与 13 个图示。A 包含现成 Agent，B 是打造自己的 Agent。
- 18 秒循环依序标示共用基础、A 和 B。收尾时五个角色一起淡亮，表示可以任选。文字与接线保持固定。用户选择减少动态时，图上的所有资讯仍可阅读。

## 2026-08-30：首页学习路径 Banner

`banner.png`、`.en.png`、`.zh-Hans.png` 以 Image 2.0 重新产生，取代含固定周数的旧版。

三语共用 `1672×941` 横式母版、奶油白背景、深蓝字、亮蓝／橘两条路、紫色共用 hub、
圆角卡与大留白。路径固定为：

- 共用基础 `Stage 0–1–2` 后分流。
- Track A：`A1 → A2 → Stage 5 → A3 → Stage 8`。
- Track B：`3 → 4 → Stage 5 → 6 → 7 → 7.5 → Stage 8`。
- Stage 5 后用上下两条不交叉的路分开画 A3 与 6／7／7.5，再于 Stage 8 汇合。
- Stage 8 后才分到研究人员、开发者、教师、知识工作者与日常用户。

底部只保留三个不会因时间改变的提示：“使用现成 CLI Agent”、“打造自己的 Agent”、
“一站一个小成果”与 repository URL。不得放周数、月份、每周时数、价格、版本、年份、
GitHub stars 或其他容易漂移的指标。箭头只能落在卡片／节点边缘；不得穿过文字、icon、
框线或其他箭头。三语必须使用同一节点、同一方向、同一色彩角色与同一栏位位置。

共同重产 prompt 核心：

> Preserve the wide 1672×941 cream-white README infographic, exact route,
> bright blue/orange paths, purple shared hubs, rounded cards, generous whitespace,
> and locale-specific text. Show Stage 0–1–2, A1–A2, 3–4, Stage 5,
> then separate Stage 5–A3–Stage 8 and Stage 5–6–7–7.5–Stage 8 lanes before
> the five role paths. Replace mutable duration metrics with
> stable Track A, Track B, and one-result-per-stop guidance. Every arrow must land
> on a card or node edge. No text, icon, border, node, or arrow may overlap.

## 2026-09-13 · Stage 7 Eval 证据回圈

新增：

- `eval-evidence-loop.png`
- `eval-evidence-loop.en.png`
- `eval-evidence-loop.zh-Hans.png`

[OpenAI 官方模型页](https://developers.openai.com/api/docs/models/gpt-image-2.5-sunburst)在产图前确认 **GPT-Image-2.5 Sunburst** 是现行最强的生成／精准编辑模型；但本次 Codex 内建 image generation 没有暴露可选 model ID，因此只记录“使用目前内建 image generation”，不宣称手动指定了 Sunburst。

繁中先以 `agent-engineering-control-questions.png` 作为 house-style 参考建立新构图，英文与简中再以繁中成品保持相同格线。三张固定为 `1672×941`：上排用 `3 × 3` 卡片分开 Case／Suite／Golden Set、Reference Solution／Criteria／Trial／Grader、Baseline／Regression／Holdout Set；下排只画一条 `真實需求 → Development Cases → Trials + Graders → Baseline → Release Candidate → Frozen Holdout` 路线，失败案例沿底部留白回到下一版 Suite。

人工逐张检查标题、九个词、回程箭头、警告与 footer。文字、icon、arrowhead、卡片和边框没有重叠；三语各用自己的图档，没有价格、stars、模型版本、benchmark 分数或供应商标志。图中明确保留“Golden Set 不是训练资料／Few-shot 范例”以及 dataset version、split、trial、grader、Outcome、Trajectory；不把 holdout 画成平常反复调整的资料。

# Model lifecycle to Agent (`model-lifecycle-to-agent*`)

- Canvas: 1672×941 PNG, warm cream background, deep navy text, bright gentle accents, rounded cards, shared grid, simple line icons, and one left-to-right reading direction.
- Keep the six aligned cards in this order: Data → Pre-training → Base Model → Post-training → Instruct Model → Inference.
- Keep the Agent system in a separate outlined container after Inference. Its blocks are Prompt, RAG, Memory, Tools, and Harness. The diagram must make clear that Agent is a system around model use, not a seventh model checkpoint.
- Keep the Post-training chips SFT, DPO, and RLHF／RL, plus the bottom comparison between methods that change weights and systems that usually do not.
- Locale variants must preserve every card position, icon, arrow route, border, spacing, number, and technical English term. Only the explanatory prose changes language.
- Arrows must use whitespace lanes. Text, icons, arrowheads, borders, and chips must never overlap.

## 2026-09-13 · Stage 7 上线工程关系与 Eval Case

新增两组三语 PNG：

- `agent-production-relationship.{png,en.png,zh-Hans.png}`
- `eval-case-anatomy.{png,en.png,zh-Hans.png}`

内建图片生成工具没有暴露可选 model ID，因此只记录实际使用的内建图片生成工具，不宣称手动指定某个模型版本。两组图皆以本专案既有的 `1672×941`、奶油白背景、深蓝文字、亮色圆角卡、简单代表性图示与大留白为共同画风。繁中先定稿，英文与简中沿用相同格线、卡片位置、箭头路径与色彩角色，只替换文字。

`agent-production-relationship` 只回答“Harness、Loop、Graph、Eval 各在哪里”：Workflow Graph 是带条件的分支路线，Harness 可以是路线中的工作环境，Harness 里可以执行 Loop，Eval 则横跨整套系统。三语固定同一组三分支与接线，只替换文字。Eval 区不再放“量尺／第四步”口号，改以 Outcome、Trajectory、Grader 三个实际评测元素说明它会看什么。图中不把四者画成线性世代，也不宣称 `Harness + Eval = Loop`。

`eval-case-anatomy` 只回答“完整 Eval Case 有哪些部分”：Input、Initial State、Success Criteria、Forbidden Actions、Optional Reference Answer、Grader 与 Case Metadata 是七个同层栏位。Input 只是完整 Eval Case 的其中一格。下方再整理 `Eval Suite → Reviewed Eval Set`，并注明 Golden／Reference Set 是需回到来源确认定义的外部名称，不只是 input，也不等于训练资料或 few-shot 范例。

人工逐张检查三语标题、七个栏位、箭头、警告与 footer；文字、图示、箭头、边框没有重叠。图中不放价格、stars、模型版本、benchmark 分数或供应商标志。


## 2026-10-28 · Stage 0 Git／GitHub 修改流程

使用目前内建 image generation，工具未提供可选引擎 ID。新增 `github-change-flow.png`、`.en.png`、`.zh-Hans.png`，1672 × 941；繁中先定稿，英文／简中以同一繁中图编辑文字，保留构图、卡片、图示、颜色与箭头。最终版依用户提供的模型生命周期图，采细线框、线条图示与一般无衬线字体，取代初稿厚重卡通风格。

共同提示：奶油白、深蓝大字、亮色圆角卡与留白。左区是电脑上的 Git，右区是 GitHub 网站。Branch → Commit → Push → PR → Merge；下方列出 Commit 的作者、时间、说明与识别码，并提示 History／Diff 可追查差异。正文须先定义图中名词；图只整理这个本机协作范例，不把 Git 限定为只能在本机使用。图中没有价格、模型、日期或星数。

繁中标签：从修改到合并；你的电脑 · Git；GitHub · 网站；另外开线修改；保存版本；Push · 上传；提出修改，请人检查；确认后合并到 main；每个 Commit 留下纪录；作者／时间／修改说明／版本识别码；看 History 与 Diff，追查改了什么；Commit ≠ Push ≠ Merge。

英文替换：From changes to merge; Your computer · Git; GitHub · Website; Work on a separate branch; Save a version; Push · Upload; Propose changes for review; Merge after agreement; Each Commit keeps a record; Author / Time / Message / Commit ID; Check History and Diff to trace changes。简中逐项替换同义文字，不另行改版。

PNG 仅进行无损 IDAT 重压缩，验证解压后扫描列位元组完全相同；未重画或缩小图中文字。手机保留图的主要分流与原图入口，详细名词以可见正文为准。


### 真实 Commit 截图（同批追加）

`github-commit-example.png`、`.en.png`、`.zh-Hans.png` 使用 PR #343 的合并 Commit `2956dc0b4960f6fecf5d3ab00f8b89bacc886e18`。2026-10-29 重新用 Chromium 撷取本专案公开页面，改成直接圈选栏位的红框与编号；新增 `github-pr-example*`（PR #343）与 `github-issue-example*`（Issue #314）各三语。九张图用同一份 `github-screenshot-guides.json` 保存来源 URL、取景、框的位置、编号与三语标注；采 HTML/CSS 叠加标记后截图，未用生成式工具重制 GitHub 介面。

原画面仅裁切；来源文字、作者、时间、状态与统计不改写。Commit 画面保留 10 个变更文件、+15／-13 及两个父版本；时间不是 Push 时间。英文／简中版替换教学标注，公开纪录原有的中英文仍照原样保留。Diff 的教学红框不代表删除；Closed 不保证已修好，Checks 数量也不代表通过。原始页面 URL 与逐号说明在三语正文保持可见。

截图先作完整尺寸与手机／桌面呈现检查，再无损重压缩 IDAT；解压后的扫描列位元组一致。三份旧 Commit 大图由精简取景版本取代；六份新增 PR／Issue 图使 PNG 数为 79。容量只依本批实测小幅调整总上限，单图、单页上限保持原值。

维护者回馈后，九张图的标注各缩成一句短说明；保留同一取景、红框与编号。正文七个步骤各一句，操作指令与次要差别预设收合，逐号文字说明仍可见。
