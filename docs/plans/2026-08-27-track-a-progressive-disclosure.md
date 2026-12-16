# Track A（A1–A3）渐进式重整计划

> 查核基准：`origin/main` at `4ebb3a8940fbc8edf684226833feb59c73f68f3c`
> 官方资料与 GitHub API 查核日：2026-08-27 UTC
> 原则：先完成每章计划，再改繁中；繁中定稿后才同步英语与简中。

## 1. 成功长什么样

读者第一次打开页面，不需要展开任何选单，就能回答三个问题：

1. 这一章要帮我做什么？
2. 我现在只要做哪一件事？
3. 做对了会看到什么？

“五岁也看得懂”在这里是清楚度标准，不是幼儿语气。第一次出现的名词先用一句白话说明，再保留正确术语、命令、档名、安全限制与官方来源。

所有完整工具表与资源表都使用语意化 HTML table。相同分类只显示一次，使用 `<tbody>`、`scope="rowgroup"` 与真正的 `rowspan`；不以空白储存格假装合并。

## 2. 已确认的问题

| 页面 | 目前未展开可见字符 | `<details>` | 核心问题 |
|---|---:|---:|---|
| A1 | 4,243 | 0 | 工具身分混在一起；四个练习与完整排行一次摊开 |
| A2 | 5,285 | 0 | 旧 command 格式、错误的截断说法、资源与主练习混在一起 |
| A3 | 11,667 | 0 | 四个练习、七个 playbook、九个专案全部可见 |
| CLI 指南 | 5,555 | 0 | 主观排行、易变 stars、旧 repo 路径与未证实的精确数字太多 |

事实缺陷：

- OpenCode 的 canonical repo 是 `anomalyco/opencode`；现行 V2 专案规则使用 `AGENTS.md`，不再使用旧版 `CLAUDE.md` fallback，也不是 `OPENCODE.md`。
- goose 的 canonical repo 是 `aaif-goose/goose`，不应继续连到搬迁前路径。
- Claude Code 已把 custom commands 并入 Skills；`.claude/commands/` 仍相容，但新教学应使用 `.claude/skills/<name>/SKILL.md`。
- `CLAUDE.md` 不会因超过 100 行就截断。官方目前建议每份维持在 200 行内，并强调具体、简短、可验证。
- Pi 现在有正式文件与 canonical repo；它是可扩充的 terminal coding harness，不是模型、API provider 或 OpenRouter 的别名。
- `examples/README.*` 宣称 Track A 有 CLI-9／CLI-10 两个资料夹，但 repo 里没有 `examples/track-a/`；必须改成事实。
- A2、A3 的英语与简中缺少完整“进入条件”，现有 mirror 不是语意等价。

## 3. 先把五种东西分清楚

A1 用同一张短表建立全站共用心智模型：

| 种类 | 白话说法 | 例子 | canonical home |
|---|---|---|---|
| LLM | 会产生答案的脑 | Claude、GPT、Gemini | Stage 01 |
| Provider API | 直接通往模型公司的门 | Anthropic API、OpenAI API、Gemini API | Stage 01／setup guide |
| Router | 一个入口，替你转接多家模型 | OpenRouter | A1；Stage 07 讲 production routing |
| Coding agent / harness | 在终端机读档、改档、跑命令的工作台 | Claude Code、Codex、OpenCode、Pi | A1–A3 |
| Local runtime | 在自己电脑上把模型跑起来的引擎 | Ollama | Stage 01 |

身份表保持可见；各产品的安装、计费、provider、sandbox 与限制放进预设收合的详表。

## 4. PR 切法

不用一条跨 A1–A3 的长 stack。A1、A2 各自合并并验 main CI；A3 因内容量与安全风险较高，使用两层短 stack。

```text
A1 身分與第一次安全操作
  ↓ main CI 綠
A2 可重複規則與第一個 Skill
  ↓ main CI 綠
A3a MCP／CI／成本的最小安全主線
  ↓ dependent PR
A3b playbook、資源與進階查證
```

每个 PR 都能单独 revert。下层 merge 后，dependent branch 重新基于最新 `origin/main`，以 `--force-with-lease` 更新并重跑全部 gate。

## 5. A1：先认东西，再安全地跑一次

### 不展开时看见

1. 这条 Track 适合谁。
2. 三个学习目标。
3. 上面的五种身分短表。
4. “依你已经有什么”的短选择表，不做总排名。
5. CLI-1：在测试资料夹或 demo repo 内完成一次读取型任务。
6. CLI-2 的标题、锚点与一句话成果。
7. 三项成功检查与 A2 入口。

CLI-1 不再用“整理 Downloads 并移动文件”当第一个任务。第一步改成让工具说明 demo repo、找出测试指令、提出计划；读者确认后，才做一个可由 `git diff` 看见、可复原的小改动。

### 预设收合

- 时间、先备条件、费用与帐号。
- CLI-2 详细步骤。
- CLI-3 第二工具比较与 CLI-4 认证错误实验。
- 指向 CLI 指南完整九工具事实表的阅读入口。
- 完整学习资源与疑难排解。

CLI-1 至 CLI-4 的标题、锚点与一句话成果都留在 `<details>` 外，避免既有深连结失去落脚点。

### 工具表规则

- 不显示 stars，也不用五颗星评分。
- 栏位固定为：`類型｜工具｜現在適合誰｜模型／provider 選擇｜登入方式｜安全起手式｜狀態｜官方來源`。
- 状态只描述官方可证实的现况，不把“最新”“最强”“社群最快”当事实。
- A1 只保留短选择表与身分辨识；9 个现行 CLI 的完整事实表只在 CLI 指南维护，避免两页同步漂移。
- 完整表只保留两个真正共用的分类，使用 `rowspan` 合并：官方模型生态（4）、可换 provider（5）。Pi 的 minimal 特性与 Hermes 的多介面特性放在各自内容栏，不再为单笔资料制造分类储存格。
- Pi 列为 minimal／extensible；OpenRouter 放在 Router、Ollama 放在 local runtime，两者都不列成 CLI agent。

### 直接一致性范围

- A1 三语。
- CLI 指南三语。
- glossary 的五种身分三语。
- 直接写死旧 OpenCode／goose 路径或固定“8 家”的入口文字，改成不易漂移的“CLI 工具比较”。
- `examples/README.*` 的 Track A 现况改成 12 个 inline 练习、没有独立资料夹。
- `CLAUDE.md` 与 `docs/TESTING_PLAN.md` 的 Track A 现况列，移除已失真的行数与 8-CLI 说法。
- reader-UX config 与测试、CHANGELOG。

## 6. A2：把重复交代变成一张规则卡

### 不展开时看见

1. 一句目标：让工具每次进 repo 都先知道同一套规则。
2. 三个词：project instructions、Skill、单次 prompt。
3. CLI-5：写一份最小规则档，只含专案用途、不能做的事、测试指令、交付格式。
4. CLI-6：用目前推荐的 `SKILL.md` 格式做一个可重复 review Skill。
5. 成功检查与 A3 入口。

### 预设收合

- 时间与进入条件。
- 各 CLI 的规则档位置对照。
- legacy `.claude/commands/` 相容说明。
- CLI-7 任务拆解与 CLI-8 portable prompt 详细步骤。
- multi-agent 延伸、完整资源表、替代工具与常见坑。

### 事实修正

- 移除 30–50、50、100 行等无官方依据的硬门槛；只保留官方“每份建议低于 200 行”与“只留下会改变行为的规则”。
- 不再教新手先做 legacy command；改教 Skill，并用一句话说旧 command 仍可运作。
- 不宣称一份文字可原封不动跨所有 CLI；清楚区分共用内容与工具专属档名／权限。
- A2 三语补齐进入条件并做语意镜像比对。

本轮仍不新增 `examples/track-a/`。现有 repository contract 明确说 Track A 保持 inline；若 Stage 05 重整后要新增一个静态范例包，先另作设计决定，不在 A2 偷渡。

## 7. A3a：先完成一个小而安全的 production loop

### 不展开时看见

1. 一句目标：让团队能看见 agent 做了什么，并在危险动作前停下来。
2. 三个词：MCP、CI、trace。
3. 一个整合小专案：选一个低权限 MCP、在 PR 上跑一个只读／建议型检查、记录一次 token 与费用。
4. CLI-9 至 CLI-12 的标题、锚点与一句话成果。
5. 最小 production checklist。

### 预设收合

- 时间、完整先备条件与必修阅读。
- CLI-9 至 CLI-12 的 provider-specific 详细步骤。
- Secrets、权限、fork PR、提示注入、预算上限与失败复原。
- 完整工具比较表。

### 安全底线

- 第一个 MCP 使用最小权限；不以 Gmail、Slack、production DB 作新手第一步。
- GitHub Actions 范例不把未信任 PR 内容与高权限 secret 放在同一个 job。
- 不承诺固定“1–2 分钟”会出现 review comment。
- 不教用模型名称硬写“便宜／昂贵”；费用以当日官方价格与实际 usage 计算。
- CLI-9／CLI-10 不存在范例资料夹的说法修正为 inline exercise。

## 8. A3b：把七个 playbook 变成查问题的工具

不把七个 playbook 连续摊开。可见区只留一张“你遇到什么问题？”表：

| 问题 | 先看哪个 playbook |
|---|---|
| 任务越做越大 | Scope |
| 多个 agent 互相撞档 | Isolation／reconciliation |
| 不敢相信输出 | Review／eval |
| CI 太自由 | Approval／sandbox |
| 帐单失控 | Budget／cache |
| 规则慢慢失效 | Drift／failure injection |

完整 playbook、来源与专案表放进预设收合区。相同来源类别合并；第三方文章只作延伸阅读，不用来证明工具目前的认证、价格、权限或功能状态。

## 9. 每个 PR 的查核流程

1. 编辑前重查官方文件与 GitHub API UTC 日期；全量 repo snapshot 以整批扫描完成后取得的官方时间作 `checked_at`，不能把扫描期间的新资料标成更早已确认。
2. 繁中先完成主线、事实、锚点、表格与 `<details>`。
3. 主代理检查“不展开也能开始”后，才同步英语与简中。
4. 三语逐项比对工具名称、命令、路径、数字、状态、警告与 URL。
5. 跑 reader-UX、template、anchor、mirror、locale、Hans、freshness、docs tree 与 MkDocs gates。
6. 逐档 stage，记录文件数与 staged fingerprint。
7. 最终稳定 diff 只跑一次独立 `code-reviewer`；任何修改都让 ack 失效。
8. commit、PR、全绿后安全 merge；再验 main 对应 SHA 的 CI。

## 10. 验收标准

- A1、A2、A3 三语都加入 reader-UX ratchet；所有 `<details>` 预设关闭。
- 不展开仍看得到本章目的、第一个行动、完成条件与下一章入口。
- CLI-1 至 CLI-12 与七个 playbook 的既有深连结仍有可见落脚点。
- OpenRouter、OpenCode、Pi、Ollama 不再被放在同一产品类型。
- 所有资源表同类栏位真正合并，没有空白分类格与重复分类字样。
- Stage pages 不再维护 stars；完整表每列有官方来源与 2026-08-27 查核日。
- 三语没有不同的登入、sandbox、secret、费用或安全指引。
- `examples/README.*` 不再宣称不存在的 Track A 资料夹。

## 11. 官方事实来源

- [OpenRouter FAQ](https://openrouter.ai/docs/faq)
- [OpenCode documentation](https://opencode.ai/docs)
- [Pi documentation](https://pi.dev/docs/latest)
- [Claude Code documentation](https://code.claude.com/docs/en/overview)
- [OpenAI Codex documentation](https://learn.chatgpt.com/docs/codex/cli)
- [Gemini CLI documentation](https://google-gemini.github.io/gemini-cli/)
- [goose documentation](https://block.github.io/goose/)
- [Aider documentation](https://aider.chat/docs/)
- [Hermes Agent documentation](https://hermes-agent.nousresearch.com/docs/)
- [Grok Build repository and documentation](https://github.com/xai-org/grok-build)
