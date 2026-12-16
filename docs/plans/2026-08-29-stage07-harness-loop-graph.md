# Stage 7 Harness → Loop → Graph 教学顺序计划

## 要解决的问题

目前五层图已列出 Prompt、Context、Harness、Loop、Graph，但章名只突出 Loop／Graph，容易让初学者以为 Loop 是新版 Harness，或以为 Stage 4 的 Agent Framework 就等于 Graph Engineering。

## 读者第一遍要看懂的顺序

1. **Agent Production Engineering** 是本章上位名称；它不是跨供应商的正式标准名称。
2. **Harness** 管一次执行：工具、权限、sandbox、错误、状态与纪录。
3. **Loop Engineering** 管反复工作：目标、动作、观察、验证、记忆、预算、停止与人工升级。
4. **Graph Engineering** 管完整路线：节点、分支、平行、回程、checkpoint 与人工核准。
5. Harness、Loop、Graph 可能由同一套程序实作；这是责任边界，不是假装它们永远是三个产品。

## 本层修改

- Stage 7 三语章名改为 `Agent Production Engineering：Harness、Loop 與 Graph`，并同步直接写出完整章名的导览与返回连结。
- 保留现有九个核心词、五份必修阅读、Harness 八元件、五题练习、20 笔精选资源与五星评分。
- 新增可见的 Harness／Loop／Graph 边界表，以及一张三语同构亮色图。
- 新增三种 loop 的白话区分：程序回圈、单次执行内的 Agent Loop、Loop Engineering。
- 明说模型变强可能淘汰某个 workaround，但不会自动淘汰权限、安全、log、eval 或 recovery 边界。
- 更新 DESIGN、图稿重产 prompt、reader UX 与内容／路由 regression。

## 官方查证基准

- IBM Loop Engineering：`Goal → Action → Observation → Adjustment`，并要求可验证停止条件、成本与人工监督。
- OpenAI Harness Engineering：环境、工具、可读文件、机械式规则与 feedback loop 让 Agent 能可靠工作。
- Anthropic Managed Agents：session、harness、sandbox 可分开替换；harness 会调用模型并路由工具。
- Anthropic Harness Design：模型能力提升后，某些补丁可逐项移除；安全与质量边界仍要靠 eval 验证。

统一查核日期为 `2026-08-29`。只引用官方工程文章来支持可用性与工程定位；新兴词汇不冒充所有供应商共同标准。

## 图稿不变量

- 左到右只画 `Harness → Loop → Graph`，不画成版本升级或互相淘汰。
- Harness 卡片必须包含“一次执行”；Loop 必须包含“反复验证”；Graph 必须包含“完整路线”。
- Loop 包住 Harness 的一次执行；Graph 安排一个或多个 Loop／节点与人工核准。
- 不放模型名、版本、价格、benchmark、GitHub stars 或“官方／非官方”badge。
- 三语各自生成本地化图档，不在图片中混用繁中、简中与英文。

## 发布边界

本层叠在 Cookbook PR #186 上，独立 commit／PR，未经用户明确同意不合并、不删 branch、不清理 worktree。Stage 7.5 的 Model–Harness Fit 图另开下一层 PR。
