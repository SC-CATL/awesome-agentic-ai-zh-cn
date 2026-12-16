# Track A2 渐进式重整与事实更新计划

## 目标

让第一次接触 CLI agent 的读者，先看懂三件事：

1. **专案规则**像贴在工作室墙上的共同守则，每次进来都要看。
2. **Skill**像放在工具箱里的操作卡，需要做那件事时才拿出来。
3. **单次 prompt**像今天临时交代的一句话，用完不必留下。

读者不展开任何选单，也能完成 CLI-5、CLI-6，知道自己是否可以进 A3。技术名称、档名、命令与安全限制保持精确；白话说明要让没有软件背景的人一次读懂。

## 现况诊断

查核日：**2026-08-27 UTC**。

| 项目 | 繁中 | 英文 | 简中 | 问题 |
|---|---:|---:|---:|---|
| 未收合非空白字符 | 5,295 | 8,086 | 5,505 | 第一遍阅读负担过高 |
| `<details>` | 0 | 0 | 0 | 时间、阅读、资源与进阶练习全部摊开 |
| 资源列 | 7 | 7 | 7 | 分类栏以空白代替真正合并，另有 2 个工具散在表外 |
| 练习 | CLI-5 至 CLI-8 | CLI-5 至 CLI-8 | CLI-5 至 CLI-8 | 没有显式 anchor；旧 slash command 仍是主教学 |

已确认的内容缺陷：

- `CLAUDE.md` 的 30–50、50、100 行门槛不是跨工具的官方规则。Anthropic 目前只对自己的 `CLAUDE.md` 建议每份低于 200 行；Codex `AGENTS.md` 使用的是可设定的 byte 上限，不能混成同一条规则。
- Claude Code 已把 custom commands 并入 Skills；`.claude/commands/` 仍相容，但新手主线应改用 `.claude/skills/<name>/SKILL.md`。
- Codex、Claude Code、Gemini CLI、OpenCode 都支援 Skill，但原生搜寻位置与额外 frontmatter 不完全相同。只能说“核心 `SKILL.md` 内容可共用”，不能说整个资料夹可原封不动跨所有工具。
- OpenCode V2 目前只把 `AGENTS.md` 当作 project instructions；旧版 `CLAUDE.md` fallback 说明不能写成所有版本都成立。
- 现有“同一 prompt 在每个 CLI 都能通”说法太强。档名、权限、sandbox、tool 名称与启用方式都可能不同。
- 英文的 self-check 有语法错误；三语大量中英混排，且 A3 的进入条件仍要求旧 slash command。
- stars、五颗星评分与“90% 都通”“必备 daily driver”属于易变或主观资讯，移除。

## 章节形状

### 不展开时看见

1. 一句话目标：让 CLI agent 每次进 repo 都先读到同一套规则，重复工作则放进 Skill。
2. 三个核心词的“白话说法／正确术语／何时使用”短表。
3. 三个学习目标。
4. CLI-5 的标题、成果与最小规则卡。
5. CLI-6 的标题、成果与最小 review Skill。
6. CLI-7、CLI-8 的标题、固定 anchor 与一句话成果。
7. 短版成功检查与 A3 入口。

目标：三语各自的未收合正文控制在目前约一半以下；不以硬字数代替人工可读性检查。

### 预设收合

- 时间、先备条件、环境与费用。
- 必修阅读与建议顺序。
- 四个 CLI 的 project-instructions／Skill 位置对照。
- CLI-5、CLI-6 的完整步骤与验证方法。
- CLI-7 任务拆解与 CLI-8 portable prompt 的详细步骤。
- Claude Code legacy `.claude/commands/` 相容说明。
- multi-agent 延伸、替代工具、疑难排解与完整资源表。

所有 `<details>` 预设关闭，不使用 `open`。练习标题、anchor、成果与最低完成条件留在外面。

## 练习设计

### CLI-5：做一张最小专案规则卡

读者只放四类内容：

- 这个专案做什么。
- 哪些事情不能做。
- 用哪一条命令验证成果。
- 完成时要回报什么。

不再要求“角色扮演”，也不预设一定要 commit。读者先用自己的主工具原生档名；完整对照表放在收合区。

### CLI-6：把重复检查做成 Skill

主线使用 `SKILL.md`，做一个只读的 `review-changes` Skill：读取目前 diff、列出风险、回报 `PASS` 或具体问题，不自动 commit、push 或部署。

范例只使用各家共同的最小 frontmatter：`name`、`description`。工具专属栏位放在补充说明，避免制造“全部通用”的错觉。

### CLI-7：把大任务切成看得见的小步骤

保留标题、anchor 与一句话成果；完整比较流程收合。例子缩小为可复原的文件任务，不要求一次翻译 50 个文件。

### CLI-8：分开共用内容与工具差异

让读者把需求、范围、成功条件写成共用核心，再另外记录档名、权限、sandbox、命令等工具差异。不承诺零修改搬家。

## 表格规则

- Markdown 表格若同一分类跨多列，不用空白储存格假装合并；改用 HTML `<table>` 与真正的 `rowspan`。
- 第一遍只显示“专案规则／Skill／单次 prompt”三列短表，不把完整工具矩阵放在主线。
- 完整资源表预设收合，栏位固定为：`類型｜資源｜先看什麼｜適合何時使用｜官方／repo 來源`。
- 分组固定为：官方专案规则（4）、官方 Skill 文件（4）、标准与可读范例（4）、索引与 prompt 练习（2）、repo-context 工具（2）。三语 rowgroup 数量、顺序与 URL 完全一致。已搬家的 `f/awesome-chatgpt-prompts` 不留在 A2，改用未封存的 Anthropic 官方互动式 prompt 教学。
- 不显示 stars、主观星等、排行榜或会自然过期的数字。

## 官方事实基线

执行前与 staging 前各重查一次：

- [Codex：`AGENTS.md`](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Codex／ChatGPT：Build skills](https://learn.chatgpt.com/docs/build-skills)
- [Claude Code：`CLAUDE.md`](https://code.claude.com/docs/en/memory)
- [Claude Code：Skills 与 legacy commands](https://code.claude.com/docs/en/slash-commands)
- [Gemini CLI：`GEMINI.md`](https://geminicli.com/docs/cli/gemini-md/)
- [Gemini CLI：Agent Skills](https://geminicli.com/docs/cli/using-agent-skills/)
- [OpenCode V2：Instructions](https://opencode.ai/v2/docs/instructions)
- [OpenCode V2：Agent Skills](https://opencode.ai/v2/docs/skills)
- [Agent Skills 开放标准](https://agentskills.io/specification)

若 V1／V2 或不同产品文件冲突，正文只教目前正式版本；旧版行为放入清楚标示的相容说明，不混写成一般规则。

## 直接一致性范围

本层预计修改：

- A2 三语正文。
- A3 三语的进入条件与直接接续步骤：由 legacy slash command 改为 CLI-5 规则卡、CLI-6 Skill，以及 plugin-root 的 `skills/<name>/SKILL.md`。
- README 三语的 A2 摘要：改成 project instructions、Skill、任务拆解。
- Glossary 三语与 `docs/TESTING_PLAN.md` 的直接相依叙述：旧 `.claude/commands/` 只标成相容路径，新范例使用 Skill。
- Track A 设计计划与必要的 reader-UX 结构断言。
- 最终 diff 对应的 CHANGELOG。

不在本层改写 Stage 05、Stage 07.5、cookbook 或 glossary 的长篇内容；只修会让 A2 读者立刻走回旧格式的直接相依句子。其余盘点到的过期行数规则与 Skill 说明会登记给各自章节处理，避免 A2 PR 失控。

## 验收

### 机器检查

- `git diff --check`
- strict anchors、anchor slug parity、mirror parity、locale links。
- zh-Hans 字符、image locale、duplicate repositories。
- freshness gate 与既有单元测试。
- `python scripts/build-docs-tree.py`
- `python -m mkdocs build`
- 新增 A2 结构断言：三语 details 数量一致且全关闭；CLI-5 至 CLI-8 anchor 可见；资源表 16 笔、5 个 rowgroup、`rowspan` 总和 16；三语 URL／命令／数字一致；不得出现旧的 30–50／50／100 行硬门槛。

### 人工检查

- 不展开任何选单，读者能说出 project instructions、Skill、单次 prompt 的差别。
- 不展开也能开始 CLI-5，并知道 CLI-6 的成果长什么样。
- 每段先说“要做什么”，再补“为什么”；一句只交代一件事。
- 技术词第一次出现时有白话说法，但命令、档名与安全边界不模糊。
- 同类表格栏位真正合并；没有重复分类、空白分类格或散落在表外的同类清单。
- 四家工具的规则档、Skill 路径与相容限制有官方来源，三语没有讲成不同的事。
- A3、glossary 与测试计划不会把读者带回 legacy `.claude/commands/`；新流程统一使用 Skill，plugin 只打包 plugin-root 内的 `skills/<name>/SKILL.md`。

## Git 与发布

- A2 保持单独、可回退的 stacked layer：`codex/track-a2-reader-ux`。
- 只逐档 stage；冻结清单与 staged 档数必须一致。
- 稳定 staged diff 执行一次独立 `code-reviewer`；任何修改使 ack 失效。
- 所有 checks 全绿才安全合并；零 checks、PENDING、空状态或失败都停止。
- Claude 若同时改到相同文件，先重新整合最新 main，不覆盖对方内容，并重跑全部相关 gate。
