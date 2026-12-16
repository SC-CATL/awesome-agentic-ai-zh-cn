# Stage 03 工具使用与第一个 Agent 重整计划

> - 状态：PR 03A 已开启且 CI 全绿；PR 03B 正在补齐六题可执行资料夹与安全回归测试
> - 查核日期：2026-08-27 UTC
> - 工作分支：`codex/stage03-reader-ux`
> - 堆叠基底：`codex/track-a-reader-ux`（PR #147）
> - 发布规则：只建立堆叠 PR；未经用户明确同意，不合并、不删分支、不清理 worktree。

## 这一章真正要教什么

Stage 03 是读者第一次把“只会回答文字的模型”接到程序。读者要看懂一个完整来回：

1. 程序把可用工具和输入形状告诉模型。
2. 模型回传一张结构化的工具请求。
3. 程序检查请求并执行真正的函数。
4. 程序把结果送回模型。
5. 模型用结果回答，或再调用下一个工具。

本章不把 LLM 说成会自行执行程序。对 client-executed tool 而言，模型只提出请求；真正执行、验证、权限与错误处理都由应用程序负责。

## 已确认的缺陷

- 繁中页面约 23,855 个非空白字符，七个 `<details>` 中一个预设展开；第一眼同时出现概念、十多笔导读、六题程序、反思、专案与检查表。
- 六个练习虽然存在，长程序与补充观念仍和主线同一层；初学者不容易知道第一个动作。
- 缺少第一题前的可见核心词区。`ReAct`、`Structured Output` 等词先出现，后面才解释。
- 第一题示范只取得 tool call，没有真的执行工具、送回 tool result、取得最后答案；与“完整工具回圈”的叙述不符。
- 把 `LLM + tools + loop` 写成唯一的 Agent 定义；本章应明说这是学习地图采用的工作定义。
- 图片把 LLM 简化成只有 text-in/text-out，并用同一张混合语言图承担三语概念；现况已不准确。
- 把 ReAct 写成需要显示思维链。可观察的工具回圈可以是 ReAct-inspired，但不应要求或泄漏私人 chain-of-thought。
- 结构化输出被写成“保证正确”。Schema 可以限制外形，仍需处理 refusal、截断、语意错误与供应商差异。
- 错误处理教读者把 retry 全交给模型。正式应用仍须捕捉 transport、解析、schema 与工具执行错误，设定有限重试和停止条件。
- 固定预算数字互相矛盾，也没有输入／输出 token 假设。`$0 local` 只代表没有 API 费，不能代表硬体与电力完全免费。
- 多处用单次观察宣称某模型“几乎一定错”或另一模型“较稳”，但没有 eval；改成要求同一题、同一 schema、同一评分重跑。
- 精选资源表仍是 Markdown 空白分类格，混入会过期的 GitHub star 数字。
- `jxnl/instructor` 已由 GitHub 重新导向到 `567-labs/instructor`，应使用 canonical repository 名称。
- Stage 03 范例的 SDK 范围仍是 `openai>=1.50,<2.0`、`anthropic>=0.40,<1.0`；目前 PyPI 分别已到 OpenAI 3.x 与 Anthropic 1.x。这项程序层更新另放在下一层 PR，避免文件重整和 30 个范例档一次混在一起。

## 读者不展开选单时看到的主线

1. 一句话说明：工具像模型可以填写的工作单；真正做事的是程序。
2. `📌` 四到五个可验证的学习目标。
3. 第一题前可见的八个核心词，首次正文出现加粗：
   - Tool Use
   - Function Calling
   - Tool Schema
   - Tool Call
   - Tool Result
   - Agent Loop
   - ReAct
   - Structured Output
4. 一张短表分清“直接回答、结构化输出、工具调用”何时使用。
5. 五条可见安全底线：允许清单、参数验证、最小权限、高风险确认、有限回圈。
6. 六个练习的标题、既有 anchor、成果、第一个可复制动作。
7. 一个推荐小专案：安全的天气小帮手。
8. `✅` 短版自我检查与 Stage 04 入口。

核心词不是八个同义词。每个词都要说明它是什么、像什么、在本章做什么，以及不能混淆的限制。

## 预设收合内容

- 时间、先备知识、环境、模型与费用估算。
- `📚` 必修阅读的阅读顺序与完整说明；标题仍保持可见。
- AI／LLM／Agent 的补充框架与本章工作定义。
- 六题完整程序、Path A／Path B、逐步解说与排错。
- Structured Output 的供应商差异与 strict-mode 限制。
- Reflection、Reflexion、Self-Refine、CoT、Planning 的关系与后续路由。
- 完整精选资源表与其他专案灵感。

所有 `<details>` 预设关闭。练习标题、成果与第一步不得藏入选单。

## 六个练习的角色

1. **Function Calling**：完成一次 schema → call → execute → result → final answer。
2. **多工具选择**：让模型在数个安全工具中选一个；程序仍以 allowlist 派发。
3. **ReAct from scratch**：不用 framework 写有限次数的工具回圈。
4. **多步任务**：用同一个 loop 完成两个以上互相依赖的工具步骤。
5. **错误处理**：分开处理程序错误与可回传给模型的语意错误；不做无限 retry。
6. **Schema 设计**：比较坏 schema 与好 schema，使用固定 eval，不做无来源的模型排名。

练习 2–6 保留既有 `examples/stage-3/` 入口。练习 1 的 inline 范例保持可直接复制，范例硬化 layer 另补上 `examples/stage-3/01-function-calling/` 的双路径完整 round trip、README 与离线测试。

范例资料夹入口加入可见主线后，三语未展开实测为 `4,315／8,090／4,381` 个非空白字符；reader-UX 上限只保留 50 字余量，调成 `4,365／8,140／4,431`。这是让读者可以直接开档执行的必要导航，不以删掉入口来维持旧门槛。

## 2026-08-27 官方事实包

来源优先顺序是供应商正式文件、正式 SDK／PyPI、原始论文、官方或专案 model card；社群 repo 只证明教学内容与维护状态。

1. [OpenAI Function Calling](https://developers.openai.com/api/docs/guides/function-calling)：function calling 是模型与外部系统互动的结构化介面；应用程序执行函数。OpenAI strict mode 要求对象 `additionalProperties: false`，且 properties 全部列入 `required`。这不是所有 OpenAI-compatible endpoint 的通用保证。
2. [OpenAI Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)：schema 能限制外形，但仍要处理 refusal、截断与语意质量；以 eval 验证 schema 设计。
3. [Anthropic How Tool Use Works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)：client tool 的标准回圈是 `tool_use` → 应用程序执行 → `tool_result`；非 `tool_use` 的 stop reason 也必须明确处理。
4. [Anthropic Handle Tool Calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)：每个 tool use 都要有对应 result；错误用 `is_error: true`。工具结果可能含 prompt injection，应视为不可信资料。
5. [Anthropic Prompt Injection Guidance](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks)：工具输入与输出都要验证，正式上线前要用恶意内容 red-team。
6. [Gemini Function Calling](https://ai.google.dev/gemini-api/docs/function-calling)：模型产生函数名称与参数，应用程序负责执行并回传结果；可有平行与连续调用。
7. [Ollama Tool Calling](https://docs.ollama.com/capabilities/tool-calling)：官方示范 single、parallel、multi-turn agent loop。专案仍依用户已验证的安装保留 `qwen2.5:3b`，但不再宣称它永远稳定。
8. [Ollama OpenAI Compatibility](https://docs.ollama.com/api/openai-compatibility)：本章 Path A 是 OpenAI Python SDK 连到 Ollama 的 compatible endpoint；要明说不是调用 OpenAI 云端服务。
9. [ReAct paper](https://arxiv.org/abs/2210.03629)：原论文交错 reasoning traces 与 actions；本章只教可观察的 action／observation loop，不要求模型输出私人推理。
10. [Anthropic PyPI](https://pypi.org/project/anthropic/) 与 [OpenAI PyPI](https://pypi.org/project/openai/)：2026-08-27 查核时最新 major 已分别为 1.x 与 3.x，Python 需求皆至少 3.10；旧范例 pins 另案更新。

## 精选资源表

三语使用相同顺序、URL、状态与推荐度。表格使用六个 `<tbody>`，分类栏以 `rowspan` 合并。推荐度是本 Stage 的学习优先顺序，不是 GitHub stars：

| 分组 | 笔数 | 用途 |
|---|---:|---|
| 官方核心文件 | 6 | 先建立正确工具回圈、schema、安全与 ReAct 定义 |
| 官方课程与范例 | 4 | 跟着 notebook 或可部署范例学 |
| 从零实作 | 4 | 看懂 framework 藏起来的 loop |
| Framework／CodeAct 对照 | 3 | 完成本章后再比较抽象 |
| 中文章节式教材 | 2 | 需要长篇中文路线时深入 |
| Structured Output 工具 | 2 | 需要 typed／constrained output 时使用 |

总计 21 笔。移除所有 `★ 13k+` 类易变人气数字；保留 `⭐⭐⭐⭐⭐` 到 `⭐⭐` 的编辑推荐度。停滞专案明标“教学玩具／历史参考”，不包装成 production 选择。

## 图片处理

三张 `ai-ml-llm-agent-hierarchy*.png` 只被 Stage 03 三语引用，没有产生器、导览或其他文件引用。它们混合语言、文字太密，且把 LLM 限定成 text-only。这一层移除三张图及引用，改成可搜寻、可翻译、可被萤幕阅读器读取的短文字流程；不另外新增另一张容易过时的点阵图。

## 两层 stacked PR

### PR 03A：Stage 03 读者路径

**Branch:** `codex/stage03-reader-ux`，base 为 PR #147。

预计文件：

- 三语 `stages/03-tool-use-and-hello-agent*`
- 三语 `resources/glossary*`
- 三语 `resources/schema-design-cheatsheet*`（主章直接连出的规格补充）
- 三语根目录 `README*`（Stage 03 练习数 5 → 6 的直接一致性修正）
- `stages/DESIGN.md`
- `scripts/reader-ux-pages.yml`
- `scripts/freshness-models.yml`（Stage 03 官方事实包与 90 天三语 marker）
- `scripts/repository-freshness-snapshot.json`
- `scripts/test_stage03_snippets.py`（直接执行三语 Markdown 内的参数 guard regression）
- 本计划
- `CHANGELOG.md`
- 删除三张过时阶层图

冻结候选清单为 22 个文件。2026-08-27 重新扫描全部 298 个 repo 后，snapshot 确实有变更：Stage 03 已改用 `567-labs/instructor` 的正式网址，因此不再保留旧的 redirect key。第一次 review 又证明 AST 能 parse 不代表参数安全，因此新增一个只针对 Stage 03 Markdown 程序的 regression。任何其他依赖必须先写入本计划并重新计数，不能用 `git add .` 补进去。

全站扫描也找到 27 个既有错误，主要是其他章节的旧 repo 名称与 Stage 06／08 的授权标示。这些不是 Stage 03 新造成的问题，会在对应章节 PR 修正；本 PR 的要求是 snapshot 涵盖全部 298 个连结，且 Stage 03 自己没有 redirect、license mismatch 或遗漏。

### PR 03B：Stage 03 范例硬化

**Branch:** `codex/stage03-example-hardening`，base 为 PR 03A。

- 新增 `01-function-calling/`：Ollama／Anthropic starter、两个离线测试、requirements 与三语 README，共八个文件；Stage 3 六题因此全部有独立可执行资料夹。
- 六个资料夹的 SDK 范围更新为 2026-08-27 PyPI 已查核的 OpenAI 3.x／Anthropic 1.x，Python 最低需求皆为 3.10；Anthropic starter 使用固定 `claude-haiku-4-5-20251001`。
- 六题都把模型产生的工具名称与参数当成不可信资料：先做 allowlist、JSON／对象／必要栏位检查，再执行；解析、未知工具与参数错误都变成可观察结果，不让 Python 直接 crash。
- Exercise 3–5 的多轮路径明分正常完成与 `length`／`max_tokens`／其他停止原因，并保留 `max_iter`；Anthropic 的失败结果带原 call ID 与 `is_error: true`。
- 12 个既有 starter、10 个既有 mock tests、15 份既有 README、五个 requirements 全部对齐；新增一个结构 regression，锁住六资料夹、双路径、SDK major、固定模型、PowerShell、查核日期与 starter 自我检查。
- 三语范例索引改为 `folder 6`，Stage 03 第一题直接连到相同语言 README；DESIGN 与 style guide 同步留下日后章节可复用的安全范例契约。
- README 保持走查用途，不扩成另一章；深入内容仍路由到官方 Function Calling／Tool Use 文件。

PR 03B 的验收不是“旧测试仍绿”而已。每个 starter 至少有两个执行时 assert；12 个资料夹测试入口都要逐一跑，另在干净 Python 3.10+ 环境安装当次 requirements，确认目前 SDK major 可以 import 与执行 mock。三语 README 必须同 URL、同模型 ID、同价格公式、同查核日，且不能残留 Unix-only 第一指令、浮动 Haiku alias、无 token 假设的固定价格或没有 eval 的速度／质量排名。

两层都只开 PR，不合并。这能让内容设计与可执行程序各自回朔，也让 review 的 staged fingerprint 保持可理解。

## 验收标准

- 不展开任何选单，读者仍能说出工具回圈五步并开始练习 1。
- 八个核心词在第一题前可见、首次正文使用粗体，三语顺序与意思一致。
- `📌`、`📚`、`🛠`、`🎯`、`✅` 全部保留。
- 六个练习标题、anchor、成果与第一步保持可见；没有预设展开的 `<details>`。
- 第一题示范真的完成 tool call → 执行 → tool result → final answer。
- 没有把 private chain-of-thought 当必要输出；ReAct、CoT、Reflection、Reflexion、Self-Refine 与 Planning 均保留并正确路由。
- 没有无限 retry、未验证参数、任意函数派发或“模型自己执行工具”的错误教学。
- Ollama weather guard 会实际拒绝非对象、缺栏位、多栏位、数字／空白 city 与非 celsius unit；Anthropic 路径同样拒绝空白 city。
- 本机路径明说 API 费 `$0`，但不宣称硬体与电力零成本；云端费用使用公式与当次价格来源。
- 21 笔资源三语同 URL、同顺序、同评分、六个 rowgroup，`rowspan` 总和为 21。
- 无 volatile GitHub stars；redirect、停滞与授权状态依 2026-08-27 API metadata 标示。
- 三张被删图片没有孤儿引用。
- reader-UX、strict anchors、anchor slug parity、mirror parity、locale links、Hans、image locale、duplicate repositories、freshness、docs tree 与 MkDocs build 全通过。
- 最终稳定 staged diff 只做一次独立 `code-reviewer`；任何 review 后修改都使 ack 失效。
- commit、push、开 PR 后停下；未经用户明确同意，不 merge、不 retarget、不清分支。

## 本层验证纪录

- 三语未展开量测：繁中 `4,237`、英文 `7,975`、简中 `4,295` 个非空白字符；各有 12 个 `<details>`、0 个预设展开。
- 三语各有 21 笔资源；rowspan 固定为 `6/4/4/3/2/2`，URL 顺序与逐列推荐度一致。
- stage template、strict anchors、anchor slug parity、mirror parity、locale links、Hans、image locale、duplicate repositories、freshness、reader-UX 与 298-repo snapshot coverage 通过。
- `python -m pytest scripts -q`：312 passed，其中 6 条直接执行 Stage 03 三语 snippet guard。
- Stage 03 的 10 个 mock test 入口逐一执行，全部通过；因每个资料夹都使用同名 `test.py`／`test_anthropic.py`，不能用单一 pytest collection 当作同一个 package 收集。
- 三语页面的 9 个 Python fenced blocks 全部通过 `ast.parse`。
- `python scripts/build-docs-tree.py` 与 `python -m mkdocs build` 通过；build 只留下专案既有 warning，没有 Stage 03 新错误。
