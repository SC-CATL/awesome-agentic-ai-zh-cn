# Track A3 渐进式重整、安全自动化与事实更新计划

## 目标

让第一次把 CLI agent 接进团队流程的读者，只先完成一件事：

> **把一个只读检查放进测试用 PR；它可以提出意见，但不能自己合并、部署或取得多余权限。**

读者不展开任何选单，也能分清 MCP、CI、observability，完成 CLI-9 至 CLI-12 的最小成果，并知道何时必须停下来请人检查。文字使用没有软件背景的人也能读懂的短句；技术名称、档名、命令、权限与安全限制保持精确。

## 现况诊断

查核日：**2026-08-27 UTC**（GitHub API response date：`Thu, 27 Aug 2026 10:37:10 GMT`）。

| 项目 | 繁中 | 英文 | 简中 | 问题 |
|---|---:|---:|---:|---|
| 未收合非空白字符 | 11,785 | 15,811 | 11,966 | 所有补充理论与资源一起摊开，第一遍找不到主线 |
| `<details>` | 0 | 0 | 0 | 时间、阅读、四个练习细节、七个 playbook 与资源全都可见 |
| H2／H3 | 8／11 | 8／11 | 8／11 | 章节层级看似整齐，但同时承担实作与 Stage 7.5 理论 |
| 外部连结 | 26 | 26 | 26 | 多个连结嵌在零碎 mini-table，缺少依用途整理的阅读顺序 |
| 资源表 | 9 笔／4 类 | 9 笔／4 类 | 9 笔／4 类 | 分类栏用空白假装合并，另有主观星等与即时 stars |

已确认的内容缺陷：

- `modelcontextprotocol/servers` 的 `github` reference server 已移到历史封存集合；现行 GitHub MCP 应指向 `github/github-mcp-server`。官方 reference servers 也明示不是 production-ready。
- 原文把 filesystem MCP 说成“读指定目录外的文件”，方向与最小权限相反。初学者应只授权一个可丢弃的 demo 资料夹。
- `1–2 分鐘出現 PR comment` 是不可靠的速度承诺；成功标准应是 workflow 完成并留下可检查的结果。
- GitHub Actions 的 `pull_request_target` 搭配 checkout 不可信 PR code 可能暴露 secrets 或写入权限；原文没有说明这条重要边界。
- `code-reviewer` 是官方文件中的自订 subagent 范例，不是每个 Claude Code 安装都固定存在的内建 agent。现行内建核心包括 `Explore`、`Plan`、`general-purpose`，而且会随版本与 session 设定改变。
- `plan.yml`／`max_cost_usd` 没有跨 Codex、Claude Code、Gemini CLI、OpenCode 的通用规格，不能当成可直接照做的成本控制方法。
- Prompt caching 目前不是只有单一“五分钟 reuse window”：Anthropic 文件同时说明预设 5 分钟与可选 1 小时 TTL。A3 不应把供应商细节写成永久规则。
- “Opus 挂了就 fallback Haiku”不是可靠的通用 production 策略。模型切换可能改变能力、价格、权限与输出，必须由用户明确设定并重新验证。
- CLI-11 的成本算式表达不清。input 与 output token 要分别乘各自单价；订阅方案、API 计费与工具显示的 usage 也不能混为一谈。
- 七个 playbook 全部可见，却又声称“其余折叠”，而且重复 Stage 7.5。A3 应教可执行的安全流程，再把理论导回 Stage 7.5。
- 简中下一步把 repo 规则档写成 `CLAUDE.md`；专案实际载入的 canonical 名称仍是 `CLAUDE.md`。

## 章节形状

### 不展开时看见

1. 一句话目标：先让 agent 在测试用 PR 做一个只读检查。
2. 四个学习目标。
3. 三个核心词的短表：
   - **MCP**：像转接头，让 agent 使用外部工具；转接头能碰什么，取决于你给的权限。
   - **CI**：像每次交作业都会自动出现的检查站。
   - **Observability**：像收据与行车纪录，告诉你做了什么、花了多少、哪里失败。
4. 一条可见安全阶梯：`只讀 → 最小權限 → demo repo → 人工 review → 才考慮寫入`。
5. CLI-9 至 CLI-12 的标题、固定 anchor、成果与最低完成条件。
6. 一个短版 production 安全回圈：先界定范围、执行、留纪录、人工判断、可复原。
7. 保留可见的 `Playbook 4：派遣 subagent 跑獨立任務` 标题与一句话成果，避免三个既有 cookbook 深连结落入收合区。
8. Track A 完成检查与下一条路径选择。

目标：三语未收合正文各降到目前约三分之一；繁中以 **3,600 字符以下**为 ratchet 起点，英文 **5,800**、简中 **3,700**。字数只是防回退门槛，仍要人工确认能从上往下完成任务。

### 预设收合

- 时间、先备条件、环境、费用与方案差异。
- 必修阅读与“先读哪一份”顺序。
- CLI-9 的 filesystem MCP、GitHub MCP 与权限测试步骤。
- CLI-10 的 Claude Code／Codex 官方入口、workflow 权限、安全事件与疑难排解。
- CLI-11 的 usage 记录、成本计算、订阅与 API 计费差异、observability 延伸。
- CLI-12 的 Skill repo／plugin 分享方式与工具差异。
- 七个 playbook 的完整解释与 Stage 7.5 对照；Playbook 4 的标题留在外面，细节收合。
- 完整学习资源表、替代工具与下一步说明。

所有 `<details>` 预设关闭，不使用 `open`。任何会直接决定安全、完成条件或下一步的句子不得藏入选单。

## 练习设计

### CLI-9：只连一个、只开一个资料夹

主线使用官方 filesystem reference server，但只让它接触新建的 demo 资料夹。成功标准是读出 demo 资料夹内的文件，并确认没有把 home、整颗磁碟、真正的专案或 secrets 一起授权。

GitHub MCP 放在进阶步骤，改用 `github/github-mcp-server`。第一次只开读取 PR／issue 所需能力；若工具支援 toolset 或 scope 限制，就从最小集合开始。`modelcontextprotocol/servers` 只当协定学习范例，不描述成可直接部署的 production server。

### CLI-10：让 PR 多一个只读检查员

读者选一条官方路径：Anthropic `claude-code-action` 或 OpenAI `openai/codex-action@v1`。第一轮只在自己控制的测试 branch／demo repo 执行；最小 `GITHUB_TOKEN` 权限、API key secret、trigger 与 sandbox 分开说明。

成功标准改为：workflow 成功结束，并以 PR comment、job summary 或 artifact 留下 review 结果。结果只供人阅读；不得 auto-merge、push fix 或 deploy。清楚禁止 `pull_request_target` checkout 不可信 PR code，并提醒所有第三方 Action 应依 GitHub 安全建议固定到完整 commit SHA；教学中的简短 tag 只能标成易读起点，不宣称是最高安全设定。

### CLI-11：先看收据，再定停止规则

先分清目前使用的是订阅方案还是 API 计费，再记录一个真实 task 的 provider／model、input usage、output usage、时间与结果。能取得单价时，使用：

`input tokens × input price + output tokens × output price`

若工具没有提供精确 usage 或该方案不是按 token 计费，就明写“这一栏无法由本次执行确认”，不要猜。停止规则使用工具真正支援的 spend limit、timeout、最大重试或人工 gate；不再虚构通用 `plan.yml`。

### CLI-12：把操作卡交给另一个人

把 A2 的 `review-changes` Skill 放进一个可版本控制的 team repo，附上安装位置、需求、权限与验证步骤。Claude Code 用户可再依官方 plugin 文件打包；其他工具依各自 Skill 路径安装。成功标准是第二个干净 demo repo 能找到 Skill，跑完仍没有非预期修改。

`CLAUDE.md`／`AGENTS.md` 等 project instructions 留在专案；它们不是所有工具都能通用安装的 plugin 内容。

## Playbook 收敛

- 第一遍只教一个安全回圈，不要求先理解十二个抽象概念。
- Playbook 1–3、5–7 收进“需要时再看”；移除每节重复的小型两栏表，改成短列点与单一来源连结。
- Playbook 4 标题与原有三语 slug 保持可见；正文改成：内建 agent 名称会依工具与版本不同，先列出目前可用 agent，再选只读或自订 reviewer。`code-reviewer` 只称为官方文件提供的自订范例。
- 多 agent、fallback、成本 gate、failure injection 的完整理论都导回 Stage 7.5，不在 A3 重写第二份。

## 学习资源表

完整表预设收合，改用 HTML `<table>`、五个 `<tbody>` 与真正 `rowspan`。栏位固定为：

`類型｜資源｜先看什麼｜何時使用｜來源`

分组与顺序固定为 **4／5／4／3／2，共 18 笔**：

1. **安全连接 MCP（4）**
   - MCP 官方“Connect to local servers”
   - MCP 官方 Security Best Practices（2026-07-28 revision）
   - `github/github-mcp-server`
   - `modelcontextprotocol/servers`（只标为 reference／非 production-ready）
2. **CI 与 PR review（5）**
   - GitHub Actions Security Hardening
   - Anthropic Claude Code GitHub Actions 文件
   - `anthropics/claude-code-action`
   - OpenAI Codex GitHub Action 文件
   - `openai/codex-action`
3. **观察与评估（4）**
   - `langfuse/langfuse`
   - `Arize-ai/phoenix`
   - `Helicone/helicone`
   - `promptfoo/promptfoo`
4. **分享 Skill／plugin（3）**
   - Anthropic Plugins 官方文件
   - `anthropics/claude-plugins-official`
   - `obra/superpowers-marketplace`
5. **目录与完整范例（2）**
   - `wong2/awesome-mcp-servers`
   - `obra/superpowers`

移除 `continuedev/continue` 的“CI pattern”定位；它是活跃且有价值的专案，但目前这一列不能直接证明 A3 的最小 PR review 流程。移除 stars、主观星等、排行榜与会自然变旧的数量。所有 repo 已于查核日确认 public、未 archived、未 disabled；新增的 `openai/codex-action` 必须加入 repository freshness snapshot。

## 官方事实基线

编辑前与 staging 前各重查一次：

- [MCP Connect to local servers](https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers)
- [MCP Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP Registry About](https://modelcontextprotocol.io/registry/about)（目前 preview；metadata 与 namespace 验证不等于替 server code 背书）
- [GitHub Actions Security Hardening](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
- [Claude Code GitHub Actions](https://docs.anthropic.com/en/docs/claude-code/github-actions)
- [Claude Code Subagents](https://code.claude.com/docs/en/sub-agents)
- [Anthropic Prompt Caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [OpenAI Codex GitHub Action](https://developers.openai.com/codex/github-action)
- [OpenAI Codex GitHub integration](https://developers.openai.com/codex/integrations/github)

易变事实只放在需要它的收合区，并显示 **2026-08-27 UTC** 查核日期。查核日只代表当天已检查，不保证永久最新。

## 预计修改范围

- A3 三语正文。
- `stages/DESIGN.md`：记录 A3 的固定阅读形状、安全阶梯、深连结与 18 笔合并资源表规则，并把旧的“多 CLI／plugin 打包”定位改回 A1／A2 与工具专属延伸。
- `scripts/reader-ux-pages.yml`：加入 A3 visible-path ratchet、CLI-9 至 CLI-12、Playbook 4 与完成检查的可见断言、资源 rowspans。
- reader UX tests：加入 A3 的 18 笔资源、五个 rowgroup、全关闭 details、安全禁语与三语 URL／数字一致性。
- `scripts/repository-freshness-snapshot.json`：由既有更新器完整重查 297 个 tracked repo，纳入本层新增的 `openai/codex-action`，并让所有列共用同一次批次完成时间；不手写 API 栏位。
- `CHANGELOG.md`：依最终 diff 记录实际移动、删除与事实修正。
- 本计划档。

不在 A3 层直接改写 Stage 5、Stage 7、Stage 7.5、subagent cookbook 或 README。已发现的“内建 agent 清单”“`max_cost_usd`”“MCP production 定位”会在对应章节 layer 重新查证；A3 只修读者此刻会直接照做的内容。若 A3 的新连结使 strict anchor 或直接入口失效，只做最小相依修正并列入冻结清单。

## 验收

### 机器检查

- `git diff --check`
- strict anchors、anchor slug parity、mirror parity、locale links。
- zh-Hans 字符、image locale、duplicate repositories。
- repository freshness strict gate 与相关单元测试。
- `python scripts/build-docs-tree.py`
- `python -m mkdocs build`
- A3 结构断言：
  - 三语 details 数量一致、全部预设关闭。
  - CLI-9 至 CLI-12 与 Playbook 4 标题、anchor、成果留在可见区。
  - 资源表正好 18 笔、5 个 rowgroup、`rowspan` 总和 18，三语 URL 与顺序一致。
  - 不得出现 `plan.yml`、`max_cost_usd`、固定 1–2 分钟承诺、把 `code-reviewer` 称为固定内建 agent、把 archived `github` reference server 当现行入口、`CLAUDE.md`、stars 或主观星等。
  - 安全阶梯、禁止 auto-merge／deploy、最小权限与不可信 PR 警告三语语意一致。

### 人工检查

- 不展开选单，读者能用自己的话分清 MCP、CI、observability。
- 不展开也能开始 CLI-9，知道只授权 demo 资料夹，而不是整台电脑。
- CLI-10 先产生只读建议；人类仍掌握 merge、push、deploy。
- CLI-11 不猜 usage、价格或“便宜／昂贵”模型；资料拿不到就明说拿不到。
- CLI-12 不把某一家工具的 plugin 格式讲成所有 CLI 通用。
- 每段先讲“现在做什么”，再补原因；第一次出现的技术词有一句白话解释。
- 同类资源真正合并；没有重复分类、空白分类格、散落 mini-table 或相互打架的推荐路径。
- 三个 cookbook 深连结仍抵达可见的 Playbook 4。

## Git 与发布

- A3 维持独立、可回退的 stacked layer：`codex/track-a3-reader-ux`，base 为已合并 A2 的 `origin/main@9f561ab6d5c941b9ebe297e569a7203e1e60f14c`。
- 先完成繁中内容与事实 gate，再同步英文与简中；主代理逐栏比对，不以翻译成功代替语意检查。
- 逐档 stage，冻结清单与 staged 档数必须一致。CHANGELOG 只对最终 diff 写。
- 稳定 staged fingerprint 执行一次独立 `code-reviewer`；任何修改都使旧 ack 失效。
- 所有 PR checks 全绿才安全合并；零 checks、PENDING、空状态或失败都停止。
- 合并后验证 main 对应 SHA 的 CI，再清理 A3 worktree／branch。Claude 若同时改到相同文件，先整合最新 main，不覆盖对方修改，并使既有 fingerprint 与 review ack 失效。
