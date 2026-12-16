# Stage 07 三语阅读体验与现行资讯计划

- 日期：2026-08-28 UTC
- Branch：`codex/stage07-reader-ux`
- 基底：`codex/stage06-reader-ux`

## 目标

让第一次接触 production Agent 的读者，不展开任何选单也能：

1. 先判断是否真的需要 Multi-Agent。
2. 说清七个核心词。
3. 看懂 Prompt／Context／Harness／Loop／Graph 的分工。
4. 用 Harness 八项检查表找出缺口。
5. 直接跑五个现有练习的离线测试。
6. 不被静态排行榜、GitHub stars 或工具名称混淆。

叙述采“先白话、再保留正确术语”，但不删掉 Handoff、Eval、
Observability、Guardrail、Idempotency、Reward hacking 等必要概念。

## 可见主线

1. 单一 Agent／Multi-Agent 选择。
2. `📌` 五个学习目标。
3. 七个粗体核心词。
4. `🚪` 最短进入条件。
5. `📚` 三份必读入口。
6. 五层工程分工与亮色三语图。
7. Harness 八项 production 检查。
8. OpenRouter／Pi／OpenCode／Orca／QM 角色辨识。
9. 五题 heading、成果与第一个 `python test.py`。
10. execution receipt 小专案。
11. Benchmark／Reward hacking 阅读纪律。
12. `🎯` 精选资源与 `✅` 自我检查。

## 预设收合

- 时间、环境、费用与敏感资料提醒。
- 完整阅读顺序。
- Loop／Graph／Multi-Agent 的选择细节。
- 回馈、复原、幂等、成本与 tracing 细节。
- 五题的付费路径与观察步骤。
- Benchmark 连结。
- 20 笔完整资源表。

所有 `<details markdown="1">` 预设关闭。既有五层、Harness 八元件、
五题练习、Benchmark 警告与 Projects 深连结保持可见。

## 事实与来源

优先采供应商正式文件与 canonical repo：

- OpenAI Agents SDK：manager／handoff orchestration、tracing、testing utilities。
- Anthropic：Building Effective Agents、evaluation、prompt caching。
- Microsoft Agent Framework：sequential、concurrent、handoff、group chat、human approval。
- OpenTelemetry：独立 GenAI semantic-conventions repo；规格仍在演进。
- GitHub canonical owner：Terminal-Bench／Harbor、Pi、OpenCode、Orca、QM、
  LangGraph、crewAI、promptfoo、OpenTelemetry GenAI、Langfuse、Phoenix、Opik、
  Claude Agent SDK、DeepSeek Harness、Grok Build、NemoClaw、BentoML、
  LongHorizon-Harness、Edict。

不保留固定 SOTA 分数、模型名次、GitHub star 数或“prompt caching 一定省 90%”。
Preview、Alpha、best-effort、新专案与已封存状态放在限制栏。

## 旧元素落脚

| 旧内容 | 新位置／处理理由 |
|---|---|
| “真的需要 Multi-Agent 吗？” | 移到页首选择表，先做决策再学工具。 |
| 回馈回路、复原、幂等与成本 | 合并进 Harness 八元件后的收合实作重点。 |
| 参考实作与常用工具推荐 | 依用途合并进 20 笔资源表；OpenRouter／Pi／OpenCode／Orca／QM 另有可见角色表。 |
| Exercise 6：Cost Optimization | 旧页只有标题、没有第六个范例资料夹；成本量测保留在 Harness 细节与 Exercise 4，不再假装有可执行第六题。 |
| 固定 SOTA 分数表 | 删除易过期数字；Benchmark 名称放进收合入口，Task／Environment／Grader／Trajectory／Hold-out 五个判读问题保持可见。 |
| “接下来” | 合并到短版自我检查后的 Stage 7.5／8 入口。 |

外部实际引用的五层、Harness、八元件、Benchmark 警告与 Projects heading
维持原本可解析的文字与 anchor；strict anchor gate 逐一验证。

## 资源表

20 笔、四组：

- Orchestration／Workflow：4。
- Eval／Observability：6。
- Harness／Sandbox／Deploy：5。
- Multi-Agent 案例：5。

每组一个 `<tbody>`；分类使用
`<th scope="rowgroup" rowspan="N">`，栏位使用 `scope="col"`。
三语 URL、顺序、五星编辑评分与限制一致。

## 图

保留既有档名以保护引用：

- `agent-engineering-5layer.{png,en.png,zh-Hans.png}`
- `inside-a-graph.{png,en.png,zh-Hans.png}`

六张图由暗色霓虹改为暖白底、亮色卡片与深蓝文字。繁中、英语、简中分开产出；
mirror 页不得再引用繁中 base 图。图只整理正文已定义的关系，不加入模型、
版本、价格、排行榜或时间估算。

## Stacked 边界

本层只处理三语教材、规范、freshness／reader-UX gate、图与内容测试。

下一层 `stage07-example-hardening` 才处理五个 `examples/stage-7/`：

- `qwen2.5:3b` 等模型与 SDK 更新。
- 直接 copy／run／change-one-thing 教学。
- Ollama／Anthropic 双路径。
- 固定价格／延迟叙述。
- 离线 behavior tests 与安全边界。

未经用户明确同意，不合并 PR、不删远端 branch、不清理 worktree。

## 验收

- `python scripts/check-reader-ux.py`
- `python -m pytest scripts/test_stage07_content.py -q`
- strict anchors、anchor slug parity、locale links。
- mirror parity、Hans 字符、image locale。
- freshness gate 与相关单元测试。
- `python scripts/build-docs-tree.py`
- `python -m mkdocs build`
- `git diff --check`

目前锁定：

- 三语可见字符：`5,770／9,925／5,863`。
- 七个预设关闭 details。
- 五个真实练习；没有虚构 Exercise 6。
- 20 笔资源、四个 rowgroup，rowspan 合计 20。
- 六张不同的三语亮色 PNG。
