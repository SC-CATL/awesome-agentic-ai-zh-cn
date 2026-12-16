# Stage 02 渐进式披露实施计划

> **致 Codex：** 使用 `bounded-agent-harness`，先写 zh-TW，核实来源包，然后只用 Luna 或 Terra 处理边界明确的翻译/机械性工作。父会话负责事实、语义对齐、审查、提交和 PR。

**目标：** 将 Stage 02 改造成一条简短、现代的 prompt 设计路径：初学者能写出一个有用的 prompt，在示例上测试它，改进它，并知道何时 prompt 并不是合适的工具。

**架构：** 保持三个练习及其结果可见。折叠安装配置、成本、代码、可选技巧、完整资源以及故障排除。先交付读者路径，然后在一个依赖 PR 中添加一个小型可运行的 prompt-eval 示例。

**技术栈：** Markdown、Python、通过 OpenAI 兼容 SDK 使用 Ollama、Anthropic SDK、基于 mock 的测试、MkDocs、mdBook。

---

## 1. 当前页面已确认的缺陷

- 最终 reader-UX 代理指标在首次加载时统计到 13,702 个非空白 zh-TW 字符，因为四条默认展开的代码路径确实可见。
- 四个 Path A 长代码块默认展开。
- 必读内容以一大堵链接墙开头，并且编号重复（`3.` 出现两次）。
- 页面重复了 glossary 链接和入门导航文本。
- 它把 `Let's think step by step` 当作核心的现代技巧；当前的推理模型通常需要不同的引导方式。
- 法律人格示例要求模型引用法条，并展示了一个未经核实的法条编号，教给学习者易产生幻觉的行为。
- JSON 练习捕获 `JSONDecodeError` 后静默 `pass`，导致无效 JSON 看起来像是成功。
- 教授“Return JSON”时，没有清楚地把严格 schema 路由到 Structured Outputs/tool schemas。
- 项目表混合了教程、cookbook、框架、灵感合集和一个已归档库。
- 易变的星级数量主导了表格，尽管它们并不能告诉初学者从哪里开始。
- `microsoft/prompt-engine` 已归档，应作为历史项目，而非生产推荐。
- `f/awesome-chatgpt-prompts` 现在重定向到 `f/prompts.chat`；它的 pattern 合集属于可选灵感，而非核心学习资源。
- 没有 `examples/stage-2/` 可运行示例，尽管 `ROADMAP.md` 将这一点记录为已知缺口。
- 当 Stage 02 修正后，Stage 03 的 CoT 定义和交叉链接将变得过时。

## 2. 来源包与教学决策

按以下顺序使用官方指导：

1. [Anthropic prompt engineering 概览](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)：在优化 prompt 之前，先定义成功标准和经验性测试。
2. [Anthropic prompting 最佳实践](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)：关于清晰度、示例、结构、思考与智能体系统的最新指导。
3. [OpenAI prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering)：消息角色、Markdown/XML 边界、few-shot 示例、固定模型行为以及评估。
4. [OpenAI evals](https://developers.openai.com/api/docs/guides/evals)：测试 prompt 行为，而不是相信某一次成功输出。
5. [Google prompt 设计策略](https://ai.google.dev/gemini-api/docs/prompting-strategies)：清晰的指令、一致的示例、prompt 组成要素以及模型特定的注意事项。

教学决策：

- 主公式：**Goal → Data → Rules → Output**。
- 将 eval 定义为“一张小小的答案纸，让我们检查 prompt 是否做到了我们所要求的事”。
- 一次只教一个改动：基线、改动一个 prompt 元素、重跑相同用例、对比。
- Few-shot 仍是核心，因为当前官方来源仍然推荐用示例说明格式和边界情况。
- 不要求隐藏的 chain-of-thought。需要时，要求给出最终答案、简短理由，或可外部验证的工作过程。
- 解释推理模型和普通聊天模型对同一个 prompt 可能做出不同反应。
- 将粘贴的文档和网页文本视为**数据**，而不是更高优先级的指令；完整的 prompt-injection 安全内容交给 Stage 08。
- 对于严格的机器可读输出，路由到 Stage 03 的 Structured Outputs/tool schemas，而不是假装仅靠散文就能保证有效 JSON。

## 3. 目标可见路径

不打开任何菜单，读者看到：

1. 一句话：“本阶段教你说明你想要什么，展示好的结果长什么样，并检查结果。”
2. 四个学习目标。
3. 四个核心术语，配以通俗定义、一个日常类比和正确术语：
   - instruction / system 或 developer message；
   - 输入数据；
   - 示例 / few-shot；
   - eval。
4. 四格 prompt 配方：Goal → Data → Rules → Output。
5. 练习 1：把一个含糊请求改写成四格 prompt。
6. 练习 2：添加示例并测试六个固定用例。
7. 练习 3：改动一处，重跑相同用例，并记录得分。
8. 一个推荐的小项目：带有可复现 eval 集的客服消息分类器。
9. 简短自检以及 Stage 03 链接。

目标：在最终 reader-UX 源码级代理指标下不超过 3,200 个 zh-TW 字符。

## 4. 默认折叠内容

- 时间、前置条件、环境和成本。
- 必读内容与阅读顺序。
- 每个练习的 Ollama 与 Anthropic 代码。
- 完整资源表。
- 可选的推理模型对比。
- 可选的安全 prompt-injection 演示。
- 结构化输出说明以及 Stage 03 路由。
- 故障排除和模型特定备注。
- Prompt / context / harness 分层对比。

所有练习标题、锚点、一句话结果和第一个动作都保持在 `<details>` 之外。

## 5. 练习

### 练习 1：构建四格 prompt

**可见任务：** 将“summarize this”改写为 Goal、Data、Rules 和 Output。在同一段短文上运行含糊版本和结构化版本。

**成功标准：** 学习者能指出四个部分，并解释输出中一个可见差异。

不要使用法律建议或编造的引用。使用低风险的客服消息或会议纪要示例。

### 练习 2：给出示例并检查六个用例

**可见任务：** 将六条简短的客服消息分类为 `billing`、`bug` 或 `other`。对比 zero-shot 与三个示例。

**成功标准：** 两个版本都在同样的六个用例上运行；学习者记录得分，并注意示例是否改善了格式或边界情况的一致性。

不要断言 few-shot 必然总能提高准确率。

### 练习 3：运行 prompt-eval 循环

**可见任务：** 选一个失败用例，只改一个 prompt 元素，重跑全部六个用例，并写下修改前后的得分。

**成功标准：** 学习者有了一次微型可复现实验，而不是“这个答案感觉更好”的主观意见。

### 可选练习 4：推理模型对比

对比简洁的高层指导与明确的程序性指导。要求给出最终答案加一个简短、可核查的理由；不要要求学习者暴露或依赖私有 chain-of-thought。

### 可选练习 5：数据不是指令

在 `<input_data>` 中放入一个无害的矛盾句子，并验证顶层任务仍然优先。解释标签有助于组织数据，但不是完整的安全边界。把生产环境的 prompt-injection 防御路由到 Stage 08。

## 6. 精选资源

保留三个可见的起点：

1. Anthropic 互动教程。
2. OpenAI prompt engineering 指南。
3. Google prompt 设计策略。

将完整表格放入折叠区域，并使用可访问的分组行：

| 分组 | 资源 | 数量 |
|---|---|---:|
| 官方课程 | `anthropics/prompt-eng-interactive-tutorial`、`anthropics/courses`、Anthropic 文档、OpenAI 文档、Google 文档 | 5 |
| 官方 cookbook | `anthropics/claude-cookbooks`、`openai/openai-cookbook`、`google-gemini/cookbook`、`GoogleCloudPlatform/generative-ai` | 4 |
| 通过示例学习 | `dair-ai/Prompt-Engineering-Guide`、PromptingGuide.ai、`NirDiamant/Prompt_Engineering`、李宏毅的当前课程 | 4 |
| 评估与优化 | `promptfoo/promptfoo`、`microsoft/promptflow`、`stanfordnlp/dspy`、`UKGovernmentBEIS/inspect_ai` | 4 |
| 仅限历史 | `microsoft/prompt-engine` | 1 |

总计：18 个资源。使用五个 `<tbody>` 分组，行跨度分别为 `5 / 4 / 4 / 4 / 1`。不要在阶段页面显示 GitHub 星级数量。

截至 2026-08-27 UTC 已验证的仓库状态：

- 活跃：Anthropic tutorial/courses/cookbooks、OpenAI cookbook、两个 Google cookbook、DAIR guide、NirDiamant、Promptflow、DSPy、Promptfoo、Inspect AI。
- 已归档：`microsoft/prompt-engine`。
- 许可证必须从官方仓库元数据复制。如果 GitHub 报告 `NOASSERTION`，写“仓库元数据未声明 SPDX 许可证”；不要推断非商业条款。

## 7. 短叠层 PR

### PR F0：读者 UX 契约

**分支：** `codex/curriculum-reader-contract`

**文件：**

- 修改：`CLAUDE.md`
- 修改：`stages/DESIGN.md`
- 修改：`resources/style-guide.md`
- 修改：`resources/style-guide.en.md`
- 修改：`resources/style-guide.md`
- 创建：`scripts/check-reader-ux.py`
- 创建：`scripts/test_reader_ux.py`
- 创建：`scripts/reader-ux-pages.yml`
- 创建：`scripts/requirements-reader-ux.txt`
- 修改：`.github/workflows/stage-template-check.yml`
- 修改：`scripts/README.md`
- 修改：`CHANGELOG.md`
- 新增：`docs/plans/2026-08-27-curriculum-modernization-audit.md`
- 新增：`docs/plans/2026-08-27-stage02-progressive-disclosure.md`
- 新增：`docs/plans/2026-08-27-repository-freshness-gate.md`

**目的：** 解决无条件的 Path A `open` 规则，并为已迁移页面新增棘轮。

### PR F1：仓库时效性门禁

**分支：** `codex/repository-freshness-gate`，基于已合并的 PR F0。

**目的：** 升级现有的提示性 PR 审计与定时链接扫描，使每个唯一 GitHub 仓库在 Stage 02 新增或重新分类学习资源之前都有机器可读的健康证据。参见 [`2026-08-27-repository-freshness-gate.md`](./2026-08-27-repository-freshness-gate.md)。

### PR 02A：Stage 02 读者路径

**分支：** `codex/stage02-reader-path`，基于已合并的 PR F1。

**文件：**

- 修改：`stages/02-prompt-engineering.md`
- 修改：`stages/02-prompt-engineering.en.md`
- 修改：`stages/02-prompt-engineering.md`
- 修改：`resources/glossary.md`
- 修改：`resources/glossary.en.md`
- 修改：`resources/glossary.md`
- 修改：`stages/03-tool-use-and-hello-agent.md`
- 修改：`stages/03-tool-use-and-hello-agent.en.md`
- 修改：`stages/03-tool-use-and-hello-agent.md`
- 修改：`CHANGELOG.md`

**目的：** 交付现代初学者路径、资源，以及修正后的 CoT/推理定义。

### PR 02B：可运行的 prompt-eval 示例

**分支：** `codex/stage02-prompt-eval-example`，基于 PR 02A。

**文件：**

- 创建：`examples/stage-2/01-prompt-eval-loop/starter.py`
- 创建：`examples/stage-2/01-prompt-eval-loop/starter_anthropic.py`
- 创建：`examples/stage-2/01-prompt-eval-loop/test.py`
- 创建：`examples/stage-2/01-prompt-eval-loop/test_anthropic.py`
- 创建：`examples/stage-2/01-prompt-eval-loop/requirements.txt`
- 创建：`examples/stage-2/01-prompt-eval-loop/README.md`
- 创建：`examples/stage-2/01-prompt-eval-loop/README.en.md`
- 创建：`examples/stage-2/01-prompt-eval-loop/README.md`
- 修改：三个 Stage 02 页面，添加示例链接
- 修改：`examples/README.md`
- 修改：`examples/README.en.md`
- 修改：`examples/README.md`
- 修改：`ROADMAP.md`
- 修改：`ROADMAP.en.md`
- 修改：`ROADMAP.md`
- 修改：`docs/TESTING_PLAN.md`
- 修改：`CHANGELOG.md`

**目的：** 关闭已知的 Stage 02 示例缺口，同时不让阶段页面再次变长。

## 8. 实施任务

### 任务 1：冻结事实与引用

1. 记录 GitHub API UTC 日期。
2. 重新打开所有官方 prompting 指导。
3. 查询全部 18 个资源的仓库元数据。
4. 记录重定向、归档标记、最后推送和许可证。
5. 扫描所有指向 Stage 02 的入站锚点和 Stage 03 的 CoT 引用。
6. 冻结 PR F0 的预期文件清单。

### 任务 2：实现并测试 reader-UX 门禁

1. 为可见字符上限、禁止的 open 类别、可见锚点和三语配置编写失败的单元测试。
2. 运行 `python scripts/test_reader_ux.py` 并确认失败。
3. 实现最小检查器。
4. 在不修改内容的前提下，将 Stage 00 和 Stage 01 添加为已迁移基线。
5. 运行测试并确认通过。
6. 更新贡献者契约和三份风格指南。
7. 运行所有现有文档门禁。
8. 暂存明确列出的文件，审查最终指纹，提交、开放 PR F0，并等待合并后的主干 CI。

### 任务 3：起草 zh-TW Stage 02

1. 尽可能保留现有公开练习标题和锚点。
2. 先写可见路径。
3. 将长代码、阅读、成本、进阶概念和故障排除移入收起的 details。
4. 替换法律示例。
5. 用真实失败替代静默的 JSON 成功，或路由到结构化输出。
6. 添加 18 个资源的分组表。
7. 使用 `check-reader-ux.py` 测量，并将 zh-TW 代理指标保持在 3,200 或以下。
8. 翻译之前运行严格锚点检查。
9. 提交 zh-TW 供用户审查。

### 任务 4：翻译与镜像

1. 给 Luna 一个边界明确的材料包，包含已批准的 zh-TW 页面、来源 glossary、精确 URL、锚点、表格行顺序，以及禁止的语义变更。
2. 翻译英文和 zh-Hans。
3. 独立对比每个数字、URL、模型行为陈述、状态和安全说明。
4. 运行 Hans 字符、语言环境链接、锚点 slug 和镜像门禁。
5. 任何语义变更都先回到 zh-TW，然后再同步所有镜像。

### 任务 5：构建 prompt-eval 示例

1. 为两种 SDK 响应形态编写基于 mock 的测试。
2. 在实现之前确认测试失败。
3. 实现 prompt 构建器、六个固定用例、评分器以及修改前后报告。
4. 提供无需凭据即可运行的 fixture 模式，让每位学习者都能看到 eval 循环。
5. 让每个 starter 接近仓库 70–150 行的目标。
6. 添加明确的单次运行与阶段预算说明。
7. 添加 `CLAUDE.md` 要求的深入学习提示框。
8. 运行两个测试套件和 fixture 模式。
9. 若安装了 Ollama，运行一次实时冒烟测试；标注其非确定性，不要让 CI 依赖输出质量。

### 任务 6：最终审查并逐层合并

对每个 PR：

1. 在暂存之前立即复核官方来源。
2. 运行标准门禁和相关示例测试。
3. 只暂存明确列出的路径。
4. 将暂存文件数与冻结清单对比。
5. 记录暂存指纹。
6. 恰好调用一位独立的 `code-reviewer`。
7. 若发生任何改动，使确认失效并重复门禁。
8. 不使用 `--no-verify` 提交。
9. 针对前一个分支开放叠层 PR。
10. 仅当检查为绿色且非空时自底向上合并。
11. 在重新指定下一个 PR 目标前，验证合并后 SHA 的主干 CI。

## 9. 验收标准

- 读者无需打开菜单即可理解本章并开始练习 1。
- 最终 reader-UX 代理指标报告不超过 3,200 个 zh-TW 字符。
- 除非已批准的 reader-UX 规则明确允许一个简短的即时动作块，否则没有 Stage 02 `<details>` 默认展开。
- 三个核心练习在标题、锚点、结果和第一个动作方面保持可见。
- 没有任何练习教授编造的法律引用。
- 无效 JSON 不能静默通过。
- CoT 不被呈现为当前推理模型的普遍要求。
- 页面教授 基线 → 一处改动 → 相同 eval 用例 → 对比。
- 全部 18 个资源在三种语言中按相同顺序和分组出现。
- 已归档的 Microsoft prompt-engine 仅作为历史项目。
- 阶段页面不包含易变的 GitHub 星级数量。
- Stage 03 和 glossary 使用相同的更新版 CoT/推理定义。
- 可运行示例通过两个 mock 测试套件和 fixture 模式。
- 所有现有仓库门禁和新的 reader-UX 门禁均通过。
- 审查者确认与最终暂存指纹一致。

## 10. 有意不做的非目标

- 不将 OpenRouter、OpenCode 或 Pi 添加为 Stage 02 教学内容；如需提及，Stage 02 只说明模型、提供商、路由器与 harness 之间的一般区别。
- 除直接的 CoT/推理交叉引用外，不改写 Stage 03。
- 不在 Stage 02 的叠层中重绘主学习地图。
- 不把本仓库变成一章长度的 prompt engineering 教材；将读者路由到 18 个精选资源。
- 不为了节省 PR 开销而将两个 Stage 02 PR 合并成一个大 squash 提交。
