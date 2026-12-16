# Stage 07.5 进阶概念地图渐进式重整计划

- 日期：2026-08-28 UTC
- Branch：`codex/stage07-5-reader-ux-stack`
- 基底：`codex/stage07-examples-stack`（建立时为 `8e07e76674d11819f22d9eaeed3e7fe67ec9da5d`）
- 定位：Stage 07 content + example-hardening 之上的单层 stacked PR

## 目标

Stage 07.5 不是再塞一章理论，而是一张“遇到问题时知道去哪找答案”的地图。
第一次阅读、不展开任何选单时，读者要能：

1. 知道这章不用把 12 个概念一次学完。
2. 用白话说清楚六个会反复出现的核心词。
3. 依自己遇到的问题，从 12 个概念中挑 1–2 个先读。
4. 写出一张很短的工作边界卡，说清楚 agent 能做什么、不能做什么、怎样算完成。
5. 知道下一篇该读什么，以及什么资讯仍会随产品更新。

叙述采“先白话、再保留正确术语”。不能为了缩短页面删掉既有 12 个概念、
Harness、Eval、Dynamic Workflows、Model–Harness Fit 或重要 research 名词。

## 基线诊断

| 指标 | 繁中 | English | 简中 |
|---|---:|---:|---:|
| 行数 | 638 | 636 | 636 |
| H2／H3 | 7／22 | 7／22 | 7／22 |
| Markdown 连结 | 93 | 93 | 93 |
| 表格列 | 92 | 92 | 92 |
| `<details>` | 0 | 0 | 0 |

主要缺陷不是“概念太多”，而是所有层级同时出现：

- 页首先给 8 区块目录、10 个缩写、4 层 stack、5 个 failure cases、12 个概念、
  4 类原则和 5 个 OpenAI 原则；读者看不出第一步。
- 同一件事以“四层工作边界”“四类 Harness 原则”“五个 OpenAI 原则”重复分类，
  但三套分类不是同一种座标。
- 五张图都留在第一遍；图很亮，但文字密、分类互相依赖，不能代替定义。
- 38 个 unique URL 被重复插入正文，没有真正的分组资源表。
- 多个固定数字被写成通则：70% production、200k context、500 行、80% reader、
  3.5 PR/day、分数差一倍、10% variance、75% reward hacking。这些数字不是都适合当教材规则。
- `Replit Agent 2024 incident` 与正文 2025-07 自相矛盾；Voyager 年份也要按 paper／repo 重查。
- AutoGen 已进入 maintenance mode，新专案应导向 Microsoft Agent Framework；现页仍把
  AutoGen 当现行首选。
- OpenAI 的 `Types → Config → Repo → Service` 是其特定 codebase 架构片段，不能写成
  所有 agent 系统的通用四层真理。
- “透明”应教可观察的 plan、action、receipt 与结果，不要求模型公开私人 Chain-of-Thought。
- LLM-as-judge 不能单独当真相来源；要和固定 rubric、deterministic checks、抽样人工检查配合。

## 可见主线

1. `🎯` 这一关在解什么问题：进阶概念很多，但每次只挑跟眼前问题有关的 1–2 个。
2. `📌` 四个学习目标。
3. `🚪` 最短进入条件：完成 Stage 07，或已做过一个有工具、Eval 与停止条件的 Agent。
4. 六个粗体核心词：
   - **Work Boundary（工作边界）**：像地上的线，先说哪里可以碰、哪里不能碰。
   - **Contract（契约）**：像交作业规则，输入、输出与完成条件要写清楚。
   - **Reflection（反思／回看）**：做完先看证据，再决定要不要修一次。
   - **Autonomy（自主权）**：agent 可以自己决定到哪一步。
   - **Budget Gate（预算闸门）**：钱、token、时间或轮数到上限就停。
   - **Graceful Degradation（平稳降级）**：最好路径坏掉时，改走较简单但安全的路。
5. 一张亮色三语“问题 → 概念群 → 安全 gate”概念图。
6. 12 个概念的四组地图；每列只留白话定义与“什么时候用”。
7. 五种常见卡关的选择表：越界、交接漏资料、反复失败、成本失控、服务坏掉。
8. `🛠` 三分钟工作边界卡：直接复制四行，填入 `可以做／不能做／完成證據／停止條件`。
9. `🎯` 五笔精选阅读入口。
10. `📚` 24 笔完整学习资源、限制与五星编辑评分。
11. `✅` 短版自我检查与 Stage 08 入口。

## 12 个概念全部保留

改成四个问题群组，分类栏用真正 `rowspan`，不再用来源专案的 code layer 当通用座标：

| 群组 | 保留概念 | 初学者先问的问题 |
|---|---|---|
| 边界与契约（3） | Work Boundary、Contract-driven Hand-offs、Spec-driven Development | 谁能动什么？交出去的东西长什么样？ |
| 规划与合作（3） | Speculative／Parallel Exploration、Hierarchical Task Decomposition、Self-organizing Teams | 工作怎么拆？真的需要多人吗？ |
| 检查与学习（3） | Agent-as-Judge／Constitutional Review、Plan-Act-Reflect、Failure Injection／Chaos Eval | 怎么知道它做对？失败后怎么学？ |
| 控制与复原（3） | Autonomy Gradients、Cost-aware Budget Gates、Graceful Degradation | 怎么限制风险？坏掉时怎么安全退一步？ |

Constitutional AI、ReAct、Reflexion、Self-Discover、CAMEL、Voyager、Bitter Lesson、
Model–Harness Fit 仍保留正确名称与来源；不把它们全部拉进页首核心词。

## 预设收合

- 时间、先备条件与完整阅读方式。
- 三个 incident case study；修正年份并区分官方说明、当事人记录与媒体报导。
- 12 个概念的完整原理、限制与 canonical source。
- Harness Engineering 的 cross-vendor 整理；明写这是编辑整理，不是假装供应商共用同一套命名。
- OpenAI Harness Engineering codebase case study，包括该专案的 layer 架构。
- Coding-agent harness、Eval rigor、Dynamic Workflows、Model–Harness Fit、分工研究。
- 完整 reading decision tree。

所有 `<details markdown="1">` 预设关闭。Dynamic Workflows 的标题、既有 legacy anchor、
一句话定位与查核日期留在 `<details>` 外，确保既有深连结落在可见位置。

## 事实更新与来源规则

来源优先顺序：

1. 供应商正式文件与 release notes。
2. canonical GitHub repo／model card。
3. 原始 paper 或作者页。
4. 事故资料库与媒体只用于事件脉络，不能证明产品目前状态。

目前已确认的更新：

- Claude Code Dynamic Workflows：现行文件要求 v2.1.154+，适用范围、16 concurrent／
  1,000 total、`ultracode`、`/workflows` 与版本差异以官方 docs 为准；2026-05-28 与
  Opus 4.8 同日发布只作历史背景，不再放进标题或暗示模型绑定。
- OpenAI Agents SDK Sandbox Agents 仍是 Beta；workspace、session、manifest、snapshot、
  approval 与 sandbox client 是正式文件中的现行概念，但不能写成已 GA。
- AutoGen 已是 maintenance mode／community-managed；新读者导向 production-ready 的
  Microsoft Agent Framework，AutoGen 留在历史／迁移栏。
- Anthropic 2026 的 Context Engineering、Demystifying Evals、long-running harness 等新资料
  加入；Building Effective Agents 保留为 foundation，不独占最新实务。
- `70% planning／80% execution` 只保留在收合研究案例，清楚写成 Anthropic 对特定
  Claude Code 使用资料的平均观察，不写成所有人与所有 agent 的规则。
- 所有年份、版本、Preview／Beta／maintenance 状态在编辑前与 staging 前各查一次。

三语页加入同一个 90 天 freshness marker：

`scope=agent-patterns,harnesses,evals,dynamic-workflows,framework-status,research`

## 学习资源表

24 笔、五组，直接放在可见主线：

- 基础设计与 context：5。
- Orchestration／Contracts：5。
- Eval／Resilience：5。
- Research patterns：5。
- 中文／动手入口：4。

每组一个 `<tbody>`；分类用 `<th scope="rowgroup" rowspan="N">`，栏位用
`scope="col"`。三语 URL、顺序、限制与五星编辑评分一致。不放 GitHub star 数、
固定排行榜或“最强”结论。

候选现行专案与入口包括 Microsoft Agent Framework、LangGraph、OpenAI Agents SDK、DSPy、
Deep Agents、tau2-bench、SWE-bench、datawhalechina/hello-agents 与李宏毅课程；逐一用
GitHub API／官方 docs 验证 owner、archive、maintenance、release 与文件入口。

## 图片决策

现有五组三语图都已在地化，但一页五张仍过重；部分图把编辑分类画成通用事实。

- 重画并保留 `concept-cluster.{png,en.png,zh-Hans.png}`：改成四个问题群组，少字、亮色、
  每组三概念，图片只整理正文已先定义的关系。
- 重画并保留 `reading-decision-tree.{png,en.png,zh-Hans.png}`：改成“我卡在哪里 → 先读
  哪一组 → 做哪个小检查”，移除固定分钟数。
- `stack-4layer`、`failure-lifecycle`、`principle-dependency` 三组不再嵌入正文；扫完引用后
  删除九张 orphan 图，并同步删改 prompt 素材。Git commit 本身保留完整回溯。
- 使用 image 2.0 分别产出繁中、English、简中，不以同一张图混放两种语言。

## 旧元素落脚

| 旧内容 | 新位置／处理理由 |
|---|---|
| 10 个缩写表 | 只保留后文真的需要的缩写；放进时间／阅读收合区。 |
| Types → Config → Repo → Service | 移到 OpenAI codebase case study，标成特定架构，不再当整章主轴。 |
| Failure-mode lifecycle | 事件例子放进收合 case study；删除“事故必然自动消除”的过度结论。 |
| 12 概念 skeleton | 全数保留，改成四个问题群组与真正合并分类栏。 |
| 五个 OpenAI 原则 | 合并成 cross-vendor harness lessons；原文数字与 quote 仅在需要时短引。 |
| Coding-agent harness | 收合专题，连回 Stage 05／07／08，不和 12 概念抢主线。 |
| Eval rigor | 保留 pass^k、重跑、固定环境、hold-out、reward-hacking 警告；删除无法当通则的百分比。 |
| Dynamic Workflows | 保留可见 heading／legacy anchor／一句话定位；完整版本与限制收合。 |
| Model–Harness Fit／Bitter Lesson | 保留为“工具会过期”收合提醒，不另造无来源定律。 |
| 分工研究 | 保留装潢比喻；数字标示资料范围，不外推。 |
| Self-quiz prompt | 改成可直接复制的短版问题卡，不要求建立空白文件。 |

## Stacked 边界与预计文件

本层只处理 Stage 07.5：

- 三语 Stage 07.5。
- `stages/DESIGN.md`、`docs/TESTING_PLAN.md`、`CHANGELOG.md`。
- Final review 发现的直接全站矛盾：Stage 04 三语 AutoGen 状态与三语 catalog 的 production
  推荐改成 Microsoft Agent Framework；不借此改写其他 Stage 04／catalog 内容。
- Stage 07.5 reader-UX／content／freshness 测试与设定。
- 六张重画图、九张 orphan 图删除、直接相关 diagram prompt 文件。

不修改 Stage 08、README、ROADMAP、glossary 或可执行 examples；它们在各自 layer 处理。
若 strict anchor 或直接引用真的失效，只纳入最小相依修正并列入冻结清单。

用户已同意把完成的小层逐步 push 并开 PR；未经再次明确同意，不合并、不删远端
branch、不清理 worktree。

## 验收

- 三语 12 个概念全部存在、顺序与语意一致。
- 六个核心词第一次可见使用时粗体并有白话定义。
- 至少六个预设关闭 `<details>`，不得有 `open`。
- 不展开时仍看得懂选路、三分钟工作边界卡、自我检查与 Stage 08 入口。
- 24 笔资源、五个 rowgroup，`rowspan` 合计 24；URL、评分、限制三语一致。
- Dynamic Workflows legacy anchors 仍可见；AutoGen 明标 maintenance，MAF 为现行入口。
- 三语 freshness marker 日期一致，无未限定的过期产品状态。
- Stage 04 与 catalog 不再把 maintenance-mode AutoGen 当新 production 专案入口。
- 六张亮色图是六个不同文件；三语各自引用自己的版本。
- 被删图没有引用、产生器、prompt 或 `.gitignore` orphan。
- `python scripts/check-reader-ux.py`
- Stage 07.5 content tests、freshness tests。
- strict anchors、anchor slug parity、mirror parity、locale links、Hans／OpenCC、image locale、
  duplicate repos、catalog counts、repository snapshot。
- `python scripts/build-docs-tree.py`
- `python -m mkdocs build`
- `git diff --check`
- 最终 staged fingerprint 的独立 `code-reviewer` ACK；任何后续修改都使 ACK 失效。

## 执行结果与证据

### 读者体验

- 三语页都由 `638／636／636` 行整理为 299 行，12 个概念仍完整保留。
- 后续依全站规则把完整资源表移出选单；每页现有 8 个预设关闭的
  `<details markdown="1">`，没有 `open`。包含 24 笔资源的可见主线实测为
  `10,288／14,772／10,328` 个非空白字符。
- 六个核心词、四行工作边界卡、12 概念四组 `3／3／3／3`、24 笔资源五组
  `5／5／5／5／4`、Dynamic Workflows legacy anchors 与 Stage 08 入口都通过专属测试。
- 所有分类栏使用真正的 HTML `rowspan`；三语 URL、评分与顺序由测试锁定，限制栏则由
  人工语意镜像 review 复查。

### 事实与资源

- 查核日统一为 2026-08-28 UTC。AutoGen 明标 maintenance mode，现行入口改为
  Microsoft Agent Framework；OpenAI Sandbox Agents 保留 Beta；Dynamic Workflows 的版本、
  concurrency、run 上限与现行指令依官方文件限定，不外推成通则。
- 全站 GitHub snapshot 于 `2026-08-28T11:12:11Z` 重建，覆盖 261 个实际 repo 引用。
  Stage 07.5 新增的 `SWE-bench/SWE-bench` 已纳入，`verify-snapshot` 通过。
- 完整扫描另外找出 16 个不属于本层的既有问题：10 个 repo canonical redirect，以及
  Stage 08 三语共 6 处把 OmniParser 的 `CC-BY-4.0` 误写为 Apache 2.0。它们已记为
  Stage 08／全站 freshness 后续工作，没有混进本层偷偷修正。
- 第一轮独立 review 另抓到 AutoGen 的跨页状态矛盾、英文概念表三个“何时使用”翻译
  漂移，以及资源测试把第一语言误当 oracle。三项都已修正；24 组 URL＋评分现在使用
  明确常数，三语一起漂移也会失败。

### 图片与孤儿清理

- Image 2.0 分别产出繁中、English、简中两组共六张 `1672×941` 亮色图；六个文件
  bytes／hash 均不同，并由三语页各自引用自己的版本。
- `concept-cluster` 只画四个问题群；`reading-decision-tree` 只画五种卡关如何选 1–2 组。
  图中不放价格、版本、排行或固定效能数字。
- 引用扫描后删除 `stack-4layer`、`failure-lifecycle`、`principle-dependency` 三组共九张
  orphan 图，并同步缩减 generation prompts；Git history 仍可完整回复。

### 验证纪录

- `python -m pytest scripts -q`：435 passed。
- `python -m pytest scripts/test_stage075_content.py -q`：22 passed。
- reader UX、freshness strict、strict anchors、mirror parity、locale links、Hans 字符、
  zh-Hans localize、image locale、duplicate repos、catalog counts、repository snapshot、
  stage template required sections 与 `git diff --check` 全部通过。
- `python scripts/build-docs-tree.py`：staged 7 dirs + 29 root pages。
- `python -m mkdocs build`：exit 0。`python -m mkdocs build --strict` 仍因全站既有的
  i18n sibling／nav／`${CLAUDE_SKILL_DIR}` 等 warnings exit 1；本层不把既有 warning debt
  伪装成成功，也不在 Stage 07.5 混修全站建置设定。
- 依用户授权，final review 通过后 push 并建立以上游 Stage 07 examples branch 为 base
  的 stacked PR；不合并、不删 branch、不清理 worktree。最终 staged fingerprint 与
  `code-reviewer` verdict 记录在 commit body 与交付说明；review ACK 后不再修改本档，
  避免让已审 fingerprint 过期。
