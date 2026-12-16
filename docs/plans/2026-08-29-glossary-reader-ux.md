# 术语表读者体验实现计划

> **致 Codex：** 必需子技能：在逐任务实施本计划时使用 `technical-writer`。

**目标：** 将三语术语表改造成一个平静、面向初学者的查阅页面，同时不删除重要术语，也不破坏已发布的锚点。

**架构：** 保留每一个术语标题可见，使深层链接仍能落到可读的定义上。只把仅供维护者使用的术语表格、来源说明与次要细节放入折叠的 `<details>` 块中。从术语表中移除易变的模型快照与固定的 token 换算；这些事实改由 Stage 01 承载，而当前的产品与协议身份仍由新鲜度校验保护。

**技术栈：** Markdown、MkDocs Material `<details markdown="1">`、Python/pytest 内容契约、YAML 读者体验与新鲜度清单。

---

### 任务 1：冻结读者与锚点契约

**文件：**
- 创建：`scripts/test_glossary_content.py`
- 修改：`scripts/reader-ux-pages.yml`
- 修改：`docs/TESTING_PLAN.md`

**步骤 1：编写会失败的内容契约**

要求三种语言页面都保留：

- 一句可见的“如何使用本页”；
- 一张可见的 12 术语快速导图；
- 一张可见的五身份表，区分 Provider API、Router、Local Runtime、Coding Agent 与 Agent Framework；
- 所有现有的 68 个术语标题，加上新增的 **Model Runtime**、**Workflow Graph** 与 **Agent Harness** 标题；
- 分类标题、“未找到术语”路由，以及所有已发布的 Subagent 锚点；
- 恰好两个折叠 details 块，且不带 `open` 属性；
- 没有空 `""`、固定的 token 与字符换算、冻结的前沿模型列表，或无限定的历史产品事实。

**步骤 2：运行测试并确认失败**

运行：`python -m pytest scripts/test_glossary_content.py -q`

预期：失败，因为当前页面没有折叠披露、没有快速导图，并且保留了易变快照。

**步骤 3：将术语表纳入通用读者体验校验**

添加一个 `glossary` 页面契约，包含：

- 可见的章节顺序：`quick-map → identities → categories → missing-term`；
- 所有重要术语在首个可见定义处加粗；
- 两个必需的折叠 details；
- 允许的展开 details 数为零；
- 可见的最少 12 个内部跳转链接与五个官方身份链接；
- 三语 URL/日期/字面量对齐。

**步骤 4：为该校验编写文档**

将术语表契约与测试命令添加到 `docs/TESTING_PLAN.md`。

### 任务 2：构建当前官方事实包

**文件：**
- 修改：`scripts/freshness-models.yml`
- 测试：`scripts/test_glossary_content.py`

**步骤 1：记录规范事实**

对可变声明只使用第一方来源：

- OpenRouter FAQ 与提供商路由文档：路由器/统一 API，不是模型，也不是 coding agent；
- Ollama API 文档：模型运行时/API，不是 coding agent；
- OpenCode 文档与 Pi 规范仓库：终端 coding agents/harnesses；
- MCP 规范：hosts/clients/servers，以及 Prompts、Resources 与 Tools；
- A2A 最新规范：独立 agent 之间的通信；不要在读者正文中冻结版本号；
- Agent Skills 规范与当前 Anthropic 文档：一个 Skill 目录包含 `SKILL.md` 与可选的辅助文件；
- Claude Code 文档：Subagent、Hooks 与项目指令行为；不要冻结事件数量；
- OpenAI Harness Engineering、IBM Loop Engineering 与 Microsoft Agent Framework 工作流文档，用于当前职责边界。

**步骤 2：添加术语表专属的过时模式**

拦截：

- 固定的“每 token 字符数/词数”等式；
- 带日期的“前沿模型”名册、价格、上下文或可用性快照；
- A2A `v1.0` / `150+ organisations` 声明；
- 固定的 Claude Code hook 事件数；
- “Context Engineering 取代 Prompt Engineering”这类阶梯式表述；
- 声称 Harness、Loop 与 Graph 是互斥世代的说法。

**步骤 3：添加低调的新鲜度标记**

在三个页面上使用同一个 ISO 日期，范围为 `protocols,product-identities,terminology,official-links`，且 `max_age_days=90`。该日期放在折叠的来源说明中，而非可见的开头部分。

### 任务 3：改写繁体中文规范术语表

**文件：**
- 修改：`resources/glossary.md`

**步骤 1：用读者入口替换维护数据墙**

保持可见：

1. 术语表解决什么问题；
2. 一张 12 术语跳转导图；
3. 一张五身份对比表；
4. 所有分类与术语标题；
5. 返回课程的最后路由。

将 37 行的项目命名表移入一个折叠的维护者披露块，使用真正的 HTML 表格，并在分类重复处使用语义行组。

**步骤 2：以三层重写每条定义**

对每个重要术语：

1. 以**加粗的精确术语**开头；
2. 给出一句平实语言的解释；
3. 保留一个精确边界或示例，以及通往对应教学 Stage 的路由。

不要删除 Zero-shot/One-shot/Few-shot、Chain-of-Thought、Tool Schema/Call/Result、RAG/Memory 术语、MCP 原语、Subagent/Hook/Skill 边界、Eval/Observability/Guardrails，或 Agent 工程术语。

**步骤 3：移除易变的术语表快照**

- 将 token 换算估算替换为“tokenisation 取决于模型与文本；请使用提供方的 tokenizer/counter”。
- 将上下文窗口名册替换为稳定定义与 Stage 01 链接。
- 将前沿模型名册替换为稳定的“前沿会随时间变化”定义与 Stage 01 链接。
- 移除固定的分块大小、延迟、采用率、基准以及通用产品声明。

**步骤 4：厘清工程顺序**

将课程顺序与职责问题分开：

- 课程：Prompt → Agent Loop → Workflow Graph/Framework → MCP/Skills → Context/RAG → Production Engineering；
- 职责：Prompt、Context、Agent Harness、Agent Loop/Loop Engineering 与 Workflow Graph 可以重叠；
- Loop Engineering 不取代 Harness；
- Graph Engineering 是一个新兴标签，而 Workflow Graph 是 Stage 04 所教的稳定对象。

### 任务 4：镜像英文与简体中文

**文件：**
- 修改：`resources/glossary.en.md`
- 修改：`resources/glossary.md`

**步骤 1：镜像结构与含义**

保持相同的术语顺序、标题数量、官方 URL、快速导图目标、身份行、披露数量、新鲜度日期与技术边界。

**步骤 2：保留语言路由**

每个内部链接都必须指向其对应语言的同级页面。现有的外部深层链接到 Subagent 标题时必须继续可用。

**步骤 3：检查语言质量**

运行简体字字符与 OpenCC 残留校验。人工比对所有语言中的模型名、协议名、代码标识符、数字与状态词。

### 任务 5：记录可复用设计规则与发布证据

**文件：**
- 修改：`stages/DESIGN.md`
- 修改：`resources/style-guide.md`
- 修改：`resources/style-guide.en.md`
- 修改：`resources/style-guide.md`
- 修改：`CHANGELOG.md`

**步骤 1：添加参考页规则**

记录术语表/参考页与 Stage 页面的区别：术语标题与定义保持可见，以支持搜索与深层链接；只折叠维护表格、出处与可选深度内容。

**步骤 2：依据最终 diff 更新 CHANGELOG**

在暂存前立即使用 `api.github.com` 返回的 UTC 日期。只记录实际变更与已命名的事实更正。

### 任务 6：验证、审查，并作为叠加草稿 PR 发布

**文件：** 任务 1–5 中所有已冻结的文件。

**步骤 1：运行专项测试**

运行：

```powershell
python -m pytest scripts/test_glossary_content.py scripts/test_reader_ux.py scripts/test_2026_freshness.py -q
```

预期：全部通过。

**步骤 2：运行仓库校验**

运行 `git diff --check`、严格锚点、锚点对齐、镜像对齐、语言链接、简体字字符、图片语言、重复仓库、严格新鲜度、`python scripts/build-docs-tree.py`、完整 `python -m pytest scripts -q`，以及 `python -m mkdocs build`。

**步骤 3：冻结 diff**

只暂存明确路径。断言已缓存的路径数量等于写入的冻结列表，并记录暂存树指纹。

**步骤 4：运行一次独立审查**

对稳定的暂存指纹调用一次 `code-reviewer`，因为变更超过三个文件与 50 行。任何编辑都会使确认作废，并需要重新运行专项校验与审查。

**步骤 5：提交并开启下一个叠加草稿 PR**

提交信息：`docs(glossary): make key terms easy to find`

将草稿 PR 建立在 `codex/courses-reader-ux-stack` 上。未经用户明确批准，不要合并、关闭上游 PR，或清理分支/worktree。
