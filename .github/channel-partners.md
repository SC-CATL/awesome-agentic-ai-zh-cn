# 渠道合作伙伴 — 外联追踪

> **awesome-agentic-ai-zh** 渠道合作伙伴外联的唯一事实来源。
> 各目标对象的推介模板位于 `.github/outreach/<slug>.md`。
> 维护者：@WenyuChiou（个人 maintainer；规则：每天最多发送 1-2 条）。

---

## 状态枚举

| 状态 | 含义 |
|---|---|
| `not contacted` | 已在 `outreach/<slug>.md` 中起草推介，尚未发送任何内容 |
| `contacted` | 已发出外联（issue/PR/邮件）——等待回复 |
| `replied-positive` | 合作伙伴已回复；正在讨论；尚无提交 |
| `replied-negative` | 合作伙伴婉拒或要求改投他处 |
| `merged-or-listed` | 交叉链接已落地（PR 合并 / 被推荐 / 被收录） |
| `ghosted` | ≥ 2 周无回复；发过一次提醒后便放弃 |
| `cooldown` | ≥ 30 天内不再联系（过度询问、正在重组等） |

## 外联矩阵

| # | 目标 | 渠道 | 状态 | 联系日期 | 结果 | 确认日期 | 备注 |
|---|---|---|---|---|---|---|---|
| 1 | [Datawhale](outreach/datawhale.md) | GitHub issue | not contacted | — | — | — | 我们的 cookbook 中已引用 Hello-Agents Extra05/08 |
| 2 | [liyupi/ai-guide](outreach/liyupi.md) | GitHub PR | not contacted | — | — | — | ★13k 大陆资源中心 |
| 3 | [HuggingFace 中文社群](outreach/huggingface-zh.md) | HF community/discuss | not contacted | — | — | — | 英文生态中心，中文板块正在增长 |
| 4 | [LangChain (kyrolabs/awesome-langchain)](outreach/langchain-ai.md) | GitHub PR | not contacted | — | — | — | Stage 4 涵盖 LangChain；§11 列出了 Langchain-Chatchat |
| 5 | [hesreallyhim/awesome-claude-code](outreach/awesome-claude-code.md) | GitHub **issue** | not contacted | — | — | — | ⚠️ 重组仍未完成（2026-05-21 核实：README 目录是占位符；资源现已迁至 `THE_RESOURCES_TABLE.csv` 和一个投稿模板）。继续搁置——暂时不要在这里耗费一次发送机会 |
| 6 | [punkpeye/awesome-mcp-servers](outreach/awesome-mcp-servers.md) | GitHub PR | contacted | 2026-05-09 | — | — | [PR #6135](https://github.com/punkpeye/awesome-mcp-servers/pull/6135)。2026-05-10：处理了机器人名称检查（[6f711ec](https://github.com/WenyuChiou/awesome-mcp-servers/commit/6f711ec3)）+ 回复了 glama/emoji 机器人警告（[评论](https://github.com/punkpeye/awesome-mcp-servers/pull/6135#issuecomment-4416517075)）。等待 punkpeye 人工审核。 |
| 7 | [Zhipu BigModel community](outreach/zhipu.md) | dev community / 知乎 | not contacted | — | — | — | 邀请他们向 §11 PR 一条智谱 agent 条目 |
| 8 | [Moonshot Kimi](outreach/moonshot.md) | dev community / 知乎 | not contacted | — | — | — | 邀请他们向 §11 PR 一条 Kimi agent 条目 |
| 9 | [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills) | GitHub PR | contacted | 2026-05-21 | — | — | [PR #754](https://github.com/travisvn/awesome-claude-skills/pull/754) 于 2026-05-21 提交——条目位于 `### Written Tutorials`，围绕 Stage 5（Claude Code 生态）构建。契合度中等（这是 Claude-Skills 专属列表）；等待维护者审核 |
| 10 | [WangRongsheng/awesome-LLM-resources](https://github.com/WangRongsheng/awesome-LLM-resources) | GitHub PR | contacted | 2026-05-21 | — | — | [PR #121](https://github.com/WangRongsheng/awesome-LLM-resources/pull/121) 于 2026-05-21 提交——条目已加入 `## 课程 Course`（紧邻 mlabonne/llm-course）。维护者活跃；等待审核 |
| 11 | [AiHubCN/Awesome-Chinese-LLM](https://github.com/AiHubCN/Awesome-Chinese-LLM) | GitHub PR | not contacted | — | — | — | ★22k，今天有推送，无许可证（黄牌警告）。目录很长——决定放入哪个章节前需要先浏览 README。因许可证不确定，优先级较低 |

## 发送节奏规则

**节奏：每天最多发出 1-2 条外联。** 理由：

- 回复需要及时处理。如果一天内把 8 条全部群发出去，我们无法在早期积极回复冷却之前逐一回应。

- 多个同时进行的对话会分散注意力；一次一个能保证质量。
- 如果第一周收到 5 个回复，那是幸福的烦恼；如果收到 0 个，我们也不会在弄清哪里行不通之前就把所有牌全部打光。

建议的第一周顺序（低风险 → 高风险，**2026-05-09 修订**，因上游目标审查发现了 awesome-claude-code 的重组）：

1. **第 1 天**：[#6 punkpeye/awesome-mcp-servers PR](outreach/awesome-mcp-servers.md)
   —— 有 `## Tutorials` 章节，★86k 仓库，互惠引用已存在。
   风险最低的具体行动目标。

2. **第 2 天**：[#5 awesome-claude-code **issue**](outreach/awesome-claude-code.md)
   —— 仓库正在重组，没有可提 PR 的章节；开一个 issue 先把提案挂起，
   等他们的新目录落地再说。

3. **第 3 天**：[#1 Datawhale](outreach/datawhale.md) —— 对简体中文
   覆盖面最具战略意义（我们引用了 Hello-Agents Extra05/08）。

4. **第 4 天**：[#2 liyupi](outreach/liyupi.md) —— 若被接受覆盖面很大（★13k
   资源中心）。

5. **第 5 天**：[#4 LangChain (kyrolabs/awesome-langchain)](outreach/langchain-ai.md)。
6. **第 6 天**：暂停——审视至今的回复。
7. **第 7 天+**：[#3 HuggingFace](outreach/huggingface-zh.md)，然后
   [#7 Zhipu](outreach/zhipu.md)、[#8 Moonshot](outreach/moonshot.md)，仅
   在消化了早期反馈之后再发。

8. **第 8 天+（2026-05-10 追溯补充）**：目标 9-11（`travisvn/awesome-claude-skills`、
   `WangRongsheng/awesome-LLM-resources`、`AiHubCN/Awesome-Chinese-LLM`）——发现它们从第一天起
   就在 `.github/launch-checklist.md` 上，但漏在了这个外联矩阵里。推介
   文件尚未起草；准备好后以 awesome-mcp-servers 模板为基础。优先处理
   travisvn（契合度最高，有明确的 Tutorials 章节）。

## 更新规程

- 每次联系 / 收到回复 / 关闭时，务必更新此矩阵。
- 使用 `git commit -m "outreach: status update for <target> (<status>)"`，便于
  日志可被 grep。

- 日期：ISO 格式 `YYYY-MM-DD`。
- 备注：最多 1-2 行——完整上下文位于各目标的 `outreach/<slug>.md`。

## 不要做的事

- ❌ 一天内向全部 8 个目标群发同一模板——看起来像垃圾邮件
- ❌ 以 star 数（★525）开头——对 ★1k+ 的合作伙伴来说太小；以内容广度开头
- ❌ 承诺我们不会交付的东西（例如“如果你们交叉链接，我们就加 X”）
- ❌ 对方回复一次后就追问——给对方 5+ 个工作日
- ❌ 除非明确受邀，否则不要通过 Discord 私信推介（遵循每个项目
  偏好的联系渠道；Discord 私信冷启动 = 招人烦）

- ❌ 修改推介模板却不把改动记录进文件的 git 历史

## 成功指标

按信号强度排序（越靠前越强）：

1. **交叉链接落地** 在他们的权威 README / 文档 / awesome-list 中
2. **公开提及**（他们的推文 / 帖子 / 博客引用了我们）
3. **互惠收录** 在他们的 tutorials/learning 版块中
4. **口头认可**——他们积极回复但没有具体行动

如果到 **2026-06-01** 全部 8 个目标都没有落地任何 #1-3 信号：暂停外联，
审查推介语气（很可能太像创始人自夸，技术细节不够）。


---

## 英文受众推广（2026-05-17 新增）

理由：14 天流量约 100% 来自中文社交渠道（Threads 是第 1 大外部
引荐来源）；英文开发者渠道零流入（没有 HN / Reddit / lobste.rs
/ newsletter）。英文内容 99.6% 为母语原创（实测 CJK 占 0.4%），但
推广不足。本轮已完成的前置条件：重新定位 README
（三语 / 英文完整维护）+ GitHub description/topics 去中文门槛（commit b4bb862）。草稿就绪——由维护者手动发布。

| # | 目标 | 渠道 | 状态 | 草稿 | 备注 |
|---|---|---|---|---|---|
| E1 | Hacker News | Show HN（一次性） | not contacted | [hacker-news.md](outreach/hacker-news.md) | 单次爆发潜力最高；工作日美东上午；作者首条评论预先回应“为什么又是一个列表”/“机翻垃圾” |
| E2 | r/AI_Agents | Reddit 自发帖 | not contacted | [reddit.md](outreach/reddit.md) | 首要子版；受众精准 |
| E3 | r/LocalLLaMA | Reddit 自发帖 | not contacted | [reddit.md](outreach/reddit.md) | 本地 LLM 角度变体 |
| E4 | r/ClaudeAI | Reddit 自发帖 | not contacted | [reddit.md](outreach/reddit.md) | 生态深度变体 |
| E5 | r/learnmachinelearning | Reddit 自发帖 | not contacted | [reddit.md](outreach/reddit.md) | 资源定位变体 |
| E6 | TLDR AI / Ben's Bites / Latent Space / LWiAI | Newsletter 投稿 | not contacted | [newsletters-en.md](outreach/newsletters-en.md) | 在获得 HN/Reddit 信号之后提交，以便引用 |
| E7 | kyrolabs/awesome-agents · Shubhamsaboo/awesome-llm-apps | GitHub PR | not contacted | [awesome-lists-en.md](outreach/awesome-lists-en.md) | 被动获客；PR 描述必须写明“三语/英文完整维护”，否则会被误归到 `-zh` 区。（e2b-dev/awesome-ai-agents 已于 2026-05-21 放弃——约 15 个月未更新，见 awesome-lists-en.md 的“不要做”） |

### 英文发送节奏规则

1. **首先**：README 定位 + GitHub 元数据（✅ 已完成 b4bb862）——
   没有这一步，每一次英文引荐都会因“这是中文专用”而流失。

2. 然后从 E1/E2 中选**一个**（HN 或 r/AI_Agents）——不要同一天都发；观察
   反响。
3. E3–E5 每天 1 个子版，间隔发送，每次单独定制（正文雷同 = 被标记 spam）。
4. E6 newsletter 仅在 E1–E5 已有信号之后（“已经在热传”）再发。
5. E7 awesome-list PR 随时可发（被动、低风险），排除上面
   已追踪的两个（punkpeye #6、travisvn #9）。

中文矩阵的同一套“不要做的事”规则同样适用：不要以 star 数开头，
不要夸大，不要索要点赞/star，回复评论约 24 小时，绝不群发相同文字。
