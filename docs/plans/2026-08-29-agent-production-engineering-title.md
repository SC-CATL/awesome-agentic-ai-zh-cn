# Stage 7 Agent Production Engineering 章名与顺序计划

## 目的

让读者分清三件事：**Agent Framework** 是工具箱、**Workflow Graph** 是工作地图、**Production orchestration** 是把整条路做成可观测、可复原系统的上线工作；**Graph Engineering** 只保留为新兴替代称呼。同时让 Stage 7 的章名涵盖 Harness、Loop、Graph、Multi-Agent、Eval、Observability 与 Guardrail。

## 决定

- Stage 3 保留“工具使用与第一个 Agent Loop”。
- Stage 4 使用“Workflow Graphs & Agent Frameworks”，先教工作地图，再教实作它的工具箱；不直接改叫 Graph Engineering。
- Stage 7 使用上位名称：
  - zh-TW：`Stage 7 — Agent Production Engineering：Harness、Loop 與 Graph`
  - en：`Stage 7 — Agent Production Engineering: Harness, Loops, and Graphs`
  - zh-Hans：`Stage 7 — Agent Production Engineering：Harness、Loop 与 Graph`
- `Prompt → Context → Harness → Loop → Graph` 保留为五个控制问题，不再描述成严格五层；Harness 可以包含 Agent Loop，Workflow Graph 可以连接 Harness、固定程序、Loop 与人工核准。
- 课程维持“先做出来、再看见结构、最后做稳”：Stage 2 Prompt／Context 初识 → Stage 3 Agent Loop → Stage 4 Framework／Workflow Graph → Stage 5 Harness 实例 → Stage 6 Context 深化 → Stage 7 Production 整合。

## 图像决定

后续依 IBM、Anthropic、OpenAI Agents SDK 与 Microsoft Agent Framework 的一手定义重查后，原五层图仍会让人误读成 Harness、Loop、Graph 是严格阶层或替换世代，因此由 `agent-engineering-control-questions.{png,en.png,zh-Hans.png}` 取代：

- Prompt 与 Context 是进入 Harness 的两种输入设计。
- Harness 画成处理模型、工具、state、log、结果与下一步决定的工作台；权限、sandbox、错误与其他 production 细节留在紧接的正文检查表，避免图过密。
- Agent Loop 画在 Harness 内，表示一次 run 的模型／工具／证据回圈；Loop Engineering 另放在整个长任务尺度，表示 Goal／Action／Observation／Adjustment、预算与停止条件。两者不能混成同一个框。
- Workflow Graph 画成连接 Harness run、验证、返回路线、人工核准与完成状态的 production route。
- 图以 Harness 包住 Agent Loop 与上下两个尺度呈现责任重叠；标题明写“不是五层”，不暗示五代产品或章节顺序。
- 使用 Image 2.0 产生三语 PNG，尺寸与主页 README 图同为 `1672×941`。繁中先定稿，英语与简中以同一母版在地化；逐张以原尺寸人工核对字词、箭头、icon、格线与留白。

## 修改边界

- 更新 Stage 7 三语 H1、五层段落自称、README／index／PROGRESS／ROADMAP／MkDocs／mdBook、Stage 6 出口、Stage 7 examples 返回名称、DESIGN、TESTING_PLAN、CHANGELOG 与 regression。
- 保留 Stage 7 的九个核心词、五份必修阅读、20 笔五星资源、五题练习、六个预设关闭选单及所有既有 anchor。
- 不改 Stage 档名、Stage 编号、模型事实、价格或范例程序。因官方定义重查发生在 `2026-08-29`，Stage 7.5 三语 freshness 日期同步更新；六张会误导责任边界的旧 PNG 由三张同构 Image 2.0 PNG 取代。
- PR 开出后保持未合并；未经用户明确同意，不 merge、retarget、删 branch／worktree 或 prune。

## 验收

- 三语完整 H1 与所有直接路由一致，compact 首页卡仍保留附近的 Multi-Agent／production 说明。
- repo 非历史 Markdown 不再出现旧 Stage 7 完整章名。
- 控制问题图与正文一致，且不暗示 Harness、Loop、Graph 是互斥产品或替换世代；箭头不穿字、不压 icon、不越过无关卡片，同层元素依共同格线对齐。
- strict anchors、anchor slug parity、mirror parity、locale links、Hans、image locale、freshness、reader UX、全量 scripts tests 与三语 MkDocs build 通过。
- 最终 staged diff 经独立 `code-reviewer` APPROVE；任何 byte 修改都让旧 ACK 失效。
