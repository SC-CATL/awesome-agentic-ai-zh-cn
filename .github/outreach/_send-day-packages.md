# 发送日资料包（可直接粘贴）

> **本文件是什么**：外联投稿可直接复制粘贴的运营源文件。发送日打开它，选一个目标，重新核对目标小节和链接，然后粘贴并提交。本文件夹里每个目标的 `.md` 文件存放的是*定位理由*（为什么选这个目标、切入角度）；**本**文件存放的是*要发送的确切内容*。
>
> **已核对并固定的信息（2026-08-29 UTC）**：
> - 三语：**繁中（基准版）/ English / 简中** —— 三种语言均为人工维护，不是机器翻译
> - 路线：Stage 0 → Stage 8，包含一条 CLI 支线和按角色划分的路径
> - **精选资源与可运行示例** · MIT · 每个 PR 都由 CI 校验链接、锚点与违禁词
> - 仓库：https://github.com/WenyuChiou/awesome-agentic-ai-zh · 文档：https://wenyuchiou.github.io/awesome-agentic-ai-zh/
> - 热度数字刻意省略，因为它们会变动。不要粘贴缓存的 star 数或流量统计。
>
> **节奏（不要群发轰炸）**：每个发送日只投一个目标，每天最多发 1–2 次。等到对方回复或大约 1 周后再进行下一个。所有投稿都由你本人（维护者身份）完成；我只负责准备内容。

---

## 状态看板

| # | 目标 | 渠道 | 小节 | 语言 | 契合度 | 状态 |
|---|---|---|---|---|---|---|
| A | Hannibal046/Awesome-LLM | PR | LLM Tutorials and Courses | en | 好 | 就绪（上一批） |
| B | HqWu-HITCS/Awesome-Chinese-LLM | PR | ### 7. LLM教程 | zh-Hans | 好 | 就绪（上一批） |
| C | kyrolabs/awesome-langchain | PR | Learn → Notebooks | en | 好 | 就绪 |
| D | liyupi/ai-guide | PR | AI 学习路线 / 相关资源 | zh-Hans | 好 | 就绪 |
| E | datawhalechina/hello-agents | **Issue** | （双向互链，不是目录条目） | zh-Hans | 好 | 就绪 |
| F | Jenqyang/Awesome-AI-Agents | PR | Related | en | 一般 | 就绪（契合度较松 —— 见备注） |
| — | AiHubCN/Awesome-Chinese-LLM | — | — | — | — | **跳过**（B 的 fork） |

**待跟进催办**（你已有的开放 PR —— 由你来发）：#121 WangRongsheng、#754 travisvn —— 见文末。

---

## A — Hannibal046/Awesome-LLM（PR）

**小节**：`## LLM Tutorials and Courses`（如果维护者更倾向，也可放在最接近的 "Other Awesome Lists" 子小节下）。
**条目行**：

```markdown
*   [awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh) - 三语（繁中 / English / 简中）agentic AI 学习路线图，从 LLM 基础到多智能体系统，附精选资源与可运行示例。
```

**PR 标题**：`添加 awesome-agentic-ai-zh（三语 agentic AI 学习路线图）`

**PR 正文**：

```markdown
你好 Hannibal046，

想把 awesome-agentic-ai-zh 加到 LLM Tutorials and Courses 小节（如果有更合适的位置，移动它即可）。

这是一份面向 agentic AI 的三语学习路线图 —— 繁体中文（基准版）、English 和简体中文，三种语言均由人工维护。学习路径从 Stage 0（什么是 LLM、token 如何工作）出发，经过 Stage 7（多智能体系统与生产工程），一直到 Stage 8（Agent Interfaces：Computer Use、Browser Use 与沙盒），并配有精选资源和小型可运行示例。采用 MIT 许可证；每个 PR 都会由 CI 检查链接与锚点。

感谢你维护 Awesome-LLM。

—— Wenyu Chiou（个人维护者）
```

---

## B — HqWu-HITCS/Awesome-Chinese-LLM（PR）

**小节**：`### 7. LLM教程`（嵌套格式 —— 必须完全照此匹配，这个仓库使用 项目名称 / 地址 / 简介）。
**条目块**：

```markdown
* awesome-agentic-ai-zh:
    * 地址:[https://github.com/WenyuChiou/awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh)
    * 简介:三语(繁中 / English / 简中)agentic AI 学习地图,共 10 个学习站（8 个主题 Stage + Stage 0 准备关 + Stage 7.5 阅读站）+ 2 条学习路线 + 分组整理的 curated 资源,附可跑的范例。MIT。
```

**PR 标题**：`添加 awesome-agentic-ai-zh(三语 agentic AI 学习地图)到 7. LLM教程`

**PR 正文**：

```markdown
你好,

想把 awesome-agentic-ai-zh 加到「7. LLM教程」。这是一份 agentic AI 的三语学习地图(繁中 canonical / 简中 / English,三语手工维护),共 10 个学习站（8 个主题 Stage + Stage 0 准备关 + Stage 7.5 阅读站）,并提供分组整理的 curated 资源与可运行练习,MIT 协议。

已按本项目格式提供链接与简介。觉得不合适直接关掉就好,谢谢维护这份清单。

— Wenyu(个人 maintainer)
```

---

## C — kyrolabs/awesome-langchain（PR）

**小节**：`## Learn → ### Notebooks` —— 放在现有 `liaokongVFX/LangChain-Chinese-Getting-Started-Guide` 那一行**正后方**（让两条中文学习资源相邻）。这里**没有** "Tutorials" 小节；不要新建。

**Diff**：

```diff
  - [LangChain Chinese Getting Started Guide](https://github.com/liaokongVFX/LangChain-Chinese-Getting-Started-Guide): Chinese LangChain Tutorial for Beginners ![GitHub Repo stars](https://img.shields.io/github/stars/liaokongVFX/LangChain-Chinese-Getting-Started-Guide?style=social)
+ - [WenyuChiou/awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh): 三语（繁中 / 简中 / 英文）agentic AI 学习路线图，共 10 个学习站：8 个主题阶段，加上 Stage 0 准备关和 Stage 7.5 阅读站。Stage 4 涵盖 Workflow Graphs、LangGraph、AutoGen、CrewAI 与 Smolagents，并配有动手练习 ![GitHub Repo stars](https://img.shields.io/github/stars/WenyuChiou/awesome-agentic-ai-zh?style=social)
```

**PR 标题**：`添加 awesome-agentic-ai-zh（三语学习路线图）到 Learn → Notebooks`

**PR 正文**：

```markdown
你好 kyrolabs 维护者们，

建议把 [WenyuChiou/awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 加入 **Learn → Notebooks**，放在现有 `liaokongVFX/LangChain-Chinese-Getting-Started-Guide` 条目旁边（同属中文学习入口）。

为什么契合：
- 三语（繁中基准版 · 简中 · 英文 —— 三种语言均由人工维护，不是机器翻译），填补了非英语学习者的空白。
- Stage 4（Workflow Graphs 与 Agent Frameworks）带新开发者走过 LangChain / LangGraph / AutoGen / CrewAI / Smolagents，配有前置条件、预计用时和动手练习。
- §11 目录收录了 7 个中文生态条目，包括 `chatchat-space/Langchain-Chatchat` 以及你们列表里已有的 LangChain Chinese Getting Started Guide。

采用 MIT 许可证，渲染文档在 https://wenyuchiou.github.io/awesome-agentic-ai-zh/。每个 PR 都会运行违禁词、死链和锚点完整性检查。热度指标刻意省略，因为它们会变动。

如果有更合适的小节，很乐意改投。感谢你维护 awesome-langchain。

—— Wenyu Chiou（个人维护者）
```

> **发送日数据刷新**：如果想用最新的访问数据，运行 `gh repo view WenyuChiou/awesome-agentic-ai-zh --json stargazerCount,forkCount` + `gh api repos/WenyuChiou/awesome-agentic-ai-zh/traffic/views`。

---

## D — liyupi/ai-guide（PR）

**小节**：“AI 学习路线”或“相关资源”(放哪边由 liyupi 决定). liyupi 偏好简体 + 大陆友善措辞,PR 用 zh-Hans。

**条目行**：

```markdown
- [WenyuChiou/awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh) — agentic AI 的三语学习地图（繁中 / English / 简中），从 Stage 0 的 LLM 基础，走到 Stage 7 的多 Agent 系统与稳定运作，再到 Stage 8 的 Agent Interfaces；包含 curated 资源与可运行范例，采用 MIT。和 ai-guide 互补：ai-guide 找 project，这份找学习顺序。
```

**PR 标题**：`添加 awesome-agentic-ai-zh(三语 agentic AI 学习地图)到「AI 学习路线」`

**PR 正文**：

```markdown
你好 liyupi,

想把 [awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 加到「AI 学习路线」或「相关资源」section(放哪边你决定)。

这份是 agentic AI 的三语学习地图（繁中 canonical / 简中 / English，三语手工维护，不是机翻）：从 Stage 0 的 LLM 基础，走到 Stage 7 的多 Agent 系统与稳定运作，再到 Stage 8 的 Agent Interfaces。每阶段标了预估时程、入门条件与该读什么，并提供分组整理的 curated 资源，采用 MIT 协议。

定位上和 ai-guide 互补,不是取代:ai-guide 是资源大全,这份补的是「该按什么顺序学」。常见读者是想学但不知道先学哪个的工程师,走完阶段后回 ai-guide 找具体 project 用。

觉得不合适直接关掉就好,谢谢你做的 ai-guide。

— Wenyu(个人 maintainer)
```

---

## E — datawhalechina/hello-agents（GitHub **Issue**，不是 PR）

> 这一个是在 hello-agents 仓库上的**双向互链建议 Issue**，不是目录条目。我们这边已经链了 Hello-Agents（无附加条件）；这个 issue 只是开启一次对等互链的对话。

**仓库**：https://github.com/datawhalechina/hello-agents → Issues → New issue
**Issue 标题**：`Cross-link 建议:一份会把读者导向 Hello-Agents 的结构化学习路线`

**Issue 正文**：

```markdown
你好 Datawhale 团队,

我在维护 [awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh) —— 一份 agentic AI 的三语(繁中 canonical / 简中 / English)10 站学习地图（8 个主题 Stage + Stage 0 准备关 + Stage 7.5 阅读站）,分组整理的 curated 资源,MIT。

我们这边已经把 Hello-Agents 放进了「走完前面阶段后的延伸阅读」(无条件,已经 ship)。读者主要是走完 Stage 4 之后想进 framework 跟 multi-agent 的人,Hello-Agents 正好是下一阶段最强的中文教材。

想问有没有可能做个双向 cross-link:
1. 我们已经 link 你们了。
2. 如果你们觉得合适,能不能在 Hello-Agents 的 README 或 docs 里提一句「想看更完整的学习路线可以参考 awesome-agentic-ai-zh」?
3. 或是 reverse PR:我们在中文圈那一节加 Hello-Agents 的正式 entry,你们 review。

不合适也完全 OK。谢谢你们把 Hello-Agents 做出来,这几年中文 agentic AI 学习的公共财都是你们扛的。

— Wenyu(PhD candidate · Lehigh,个人 maintainer)
```

> 备注：WeChat 是 Datawhale 主要互动 channel,但 GitHub issue 比较可追踪。一周没回就放着,他们团队很忙、不要 ping。

---

## F — Jenqyang/Awesome-AI-Agents（PR）

> **契合度备注（发送前必读）**：这个列表没有 Tutorials / Learning 类小节。最接近的位置是 `## Related`，但它可见的子小节是 "Paper-List Repo"，与学习路线图的匹配并不干净。只有在你接受较松的契合度时才发送；下面的条目开头就写了「很乐意移动位置」，维护者可以自行换位。请先查看仓库里的 `CONTRIBUTING.md`。

**小节**：`## Related`（具体子小节由维护者确认）。
**条目行**（符合对方的 `*   [Name](URL) - desc ![stars]` 格式）：

```markdown
*   [awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh) - 三语（繁体中文 / English / 简体中文）agentic AI 10 站学习路线图：8 个主题阶段，加上 Stage 0 准备关和 Stage 7.5 阅读站，附精选资源与可运行示例。[![GitHub Repo stars](https://img.shields.io/github/stars/WenyuChiou/awesome-agentic-ai-zh?style=social)](https://github.com/WenyuChiou/awesome-agentic-ai-zh)
```

**PR 标题**：`添加 awesome-agentic-ai-zh（三语 agentic AI 学习路线图）到 Related`

**PR 正文**：

```markdown
你好 Jenqyang，

建议把 awesome-agentic-ai-zh 加入 Related 小节 —— 很乐意移到最合适的位置，我不确定哪个子小节才对。

这是一份面向 agentic AI 的三语学习路线图：繁体中文（基准版）、English 和简体中文，三种语言均为人工维护，而非机器翻译。结构从 Stage 0（什么是 LLM、token 如何工作）出发，经过 Stage 7（多智能体系统与生产工程），一直到 Stage 8（Agent Interfaces：Computer Use、Browser Use 与沙盒），并配有精选资源和小型可运行示例。

它填补的空白是：大多数 agent 列表（包括你的）都是你清楚自己想要什么之后才去查的目录。而这份是给还没想清楚的人用的「从哪里开始、按什么顺序学」的那一层。采用 MIT 许可证；每个 PR 都会由 CI 检查链接与锚点。

如果不合适，完全没问题。感谢你维护这份列表。

—— Wenyu Chiou（个人维护者）
```

---

## 跳过 — AiHubCN/Awesome-Chinese-LLM

**不要提交。** 它的仓库名、小节结构（`7. LLM教程`）以及精确的嵌套条目格式都与 **HqWu-HITCS/Awesome-Chinese-LLM**（上面的目标 B）相同。这是 fork/镜像的特征。把同一条目同时投给两者会被看作重复/垃圾信息，并稀释真正重要的那一个。只发送 B（正牌的 HqWu-HITCS）。如果你以后确认 AiHubCN 确实独立，**并且**会积极合并外部 PR，可以直接原样复用 B 的资料包 —— 格式完全一致。

---

## 催办（你已有的开放 PR —— 在发送日发，间隔约 1 周）

两个都是你自己的 PR，所以由你来发。礼貌地轻催一次；如果再过一周仍无回复，就放着。

```bash
# PR #121 — WangRongsheng/awesome-LLM-resources (zh-Hans)
gh pr comment 121 --repo WangRongsheng/awesome-LLM-resources \
  --body "Hi,这个 PR 开了一段时间了,不知道有没有机会 review 一下?如果格式或 section 需要调整我随时改。谢谢!"

# PR #754 — travisvn/awesome-claude-skills (en)
gh pr comment 754 --repo travisvn/awesome-claude-skills \
  --body "你好，轻轻催一下这个 PR —— 如果需要调整条目或换到更合适的小节，我很乐意改。感谢你维护这份列表！"
```

---

## 提交之后

告诉我你投了哪个目标以及 PR/issue 的 URL，我会更新 `channel-partners.md` 里的矩阵（状态：已提交 → 日期 + 链接）。保持一次一个的节奏，这样它们看起来才不像协同群发。
