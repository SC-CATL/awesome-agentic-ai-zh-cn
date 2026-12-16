# Stage 00 回顾性读者体验计划

> **发布规则：** 这是叠加在 PR #142 之上、可审查的一层。创建 PR 并保留其分支与 worktree。在用户明确说出 `可以合併` 之前，不要合并、删除分支、移除 worktree 或进行清理。

## 目标

恢复在 Stage 00 改写过程中丢失的学习资源评级，用当前的原始来源替换三个较弱或过时的入口，并让初学者页面保持简洁，无需打开任何菜单即可浏览。

本轮不改写以删减概念，不更改主练习，也不重写其他阶段。

## 叠加边界

- 基线分支：`codex/stage02-shot-terms`（PR #142）
- 头部分支：`codex/stage00-retro-ux`
- 规范页面优先：`stages/00-foundations.md`
- 规范页面稳定后的镜像：
  - `stages/00-foundations.en.md`
  - `stages/00-foundations.md`
- 预期支持文件：
  - `scripts/reader-ux-pages.yml`
  - `scripts/check-reader-ux.py`
  - `scripts/test_reader_ux.py`
  - `scripts/repository-freshness-snapshot.json`
  - `CHANGELOG.md`
  - 本计划

如果最终文件列表有变，请在暂存前冻结新列表，并在 CHANGELOG 与 PR 中说明原因。

## 需要保留的读者契约

- 保留可见的 `何時可以跳過這個階段` 决策及其现有锚点。
- 保留 `📌`、`🛠`、`🎯` 与 `✅` 导航图标。Stage 00 可以在折叠的资源摘要中使用 `📚`，而不新增一个独立的必读章节。
- 保持主 GitHub API 练习完全可复制/粘贴/运行。
- 将次要的设置、术语、认证以及全部 18 个资源保留在折叠的 `<details>` 块中。
- 不要删除 Python、API、JSON、YAML、CLI 或 Git。用平实语言解释每个术语，同时保留精确的技术用词。
- 保留五个可访问的资源行组，使用真正的 HTML `rowspan`：`5 / 4 / 3 / 3 / 3`。
- 三种语言均保留恰好 18 个资源，且分组与行顺序相同。

## 评级契约

使用现有 `resources/style-guide.md` 推荐尺度，不重新定义它。这些星级衡量的是**学习优先级**，而非 GitHub 人气：

- `⭐⭐⭐⭐⭐`：必读；跳过它会阻碍完成本阶段。
- `⭐⭐⭐⭐`：强烈推荐，用于更深入地学习该主题。
- `⭐⭐⭐`：值得尝试或比较的扎实示例。
- `⭐⭐`：有用的可选参考。
- `⭐`：小众、进阶或为完整而保留。

Stage 00 已经说明学习者无需阅读全部 18 个资源。因此这些可选行都不应获得五星；请如实使用四星或三星。在表格中增加一列 `推薦度` / `Recommendation` / `推荐度`，并在其前添加一句简短说明。不要恢复易变的 GitHub 星标数。

### 冻结评级矩阵

| 分组 | 资源 | 评级 | 本阶段的理由 |
|---|---|---:|---|
| Python | Python Crash Course | ⭐⭐⭐⭐ | 对初学者友好的练习，但全书需付费。 |
| Python | Real Python | ⭐⭐⭐⭐ | 掌握基础后查主题的强有力资料。 |
| Python | Corey Schafer YouTube | ⭐⭐⭐ | 有帮助的英文视频路径，但不是最短的通用起点。 |
| Python | Boot.dev | ⭐⭐⭐ | 可交互，但完整路径需付费。 |
| Python | 官方 Python 繁体中文教程 | ⭐⭐⭐⭐ | 当前的原始参考；其引言本身即要求一定的编程基础。 |
| Git | Pro Git | ⭐⭐⭐⭐ | 免费、权威，且内容足够广，日后可继续使用。 |
| Git | Atlassian Git Tutorials | ⭐⭐⭐⭐ | 清晰的图解工作流说明。 |
| Git | Pro Git — Undoing Things | ⭐⭐⭐⭐ | 原始来源的恢复指导，附有明确的数据丢失警告。 |
| Git | git-flight-rules | ⭐⭐⭐ | 在学完官方基础章节之后，可用的更大的救援手册。 |
| CLI | The Art of Command Line | ⭐⭐⭐⭐ | 稳定、系统化的参考；比首个任务范围更广。 |
| CLI | Microsoft Learn — PowerShell | ⭐⭐⭐⭐ | 官方、有引导的起点，适合路线图中的 Windows 学习者。 |
| CLI | tldr pages | ⭐⭐⭐⭐ | 适用于 Linux、macOS 与 Windows 的简短可复制命令示例。 |
| REST API | MDN — HTTP | ⭐⭐⭐⭐ | 对练习背后协议的权威解释。 |
| REST API | Postman Learning Center | ⭐⭐⭐⭐ | 无需先写代码的可视化 API 练习。 |
| REST API | HTTPie | ⭐⭐⭐ | 友好的命令行客户端，但对主练习而言是可选的。 |
| YAML / JSON | YAML 官方网站 | ⭐⭐⭐ | 原始规范与语法入口。 |
| YAML / JSON | JSON 介绍 | ⭐⭐⭐⭐ | 对练习所用数据格式的简短原始介绍。 |
| YAML / JSON | jq | ⭐⭐⭐⭐ | 在终端中过滤 API 响应的实用后续学习。 |

## 2026-08-27 UTC 已核验的来源决策

仅替换以下三条：

1. `runoob.com Python 教學` → [Python 3.14.7 官方繁体中文教程](https://docs.python.org/zh-tw/3/tutorial/)。官方页面是当前的，并且明确说明它期望读者具备基础编程知识；请将其描述为完成初步练习后的官方参考，而非零基础课程。
2. `Oh Shit, Git!?!` → [Pro Git — Undoing Things](https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things)。官方 Git 书涵盖 `git restore`、取消暂存、修补提交，以及关于不可逆丢失的明确警告。
3. `explainshell.com` → [tldr pages](https://github.com/tldr-pages/tldr)。这个维护中的项目为各大操作系统上的常见控制台命令提供简短、经社区审阅的示例。

保留 The Art of Command Line 与 HTTPie 这类稳定的资源，即便它们更新缓慢。仅仅年岁久远并非缺陷；归档状态、失效重定向、不安全建议，或明显更好的当前学习入口，才是更强的替换信号。

## 实施顺序

1. 确认 GitHub API 的 UTC 日期、分支、干净的 worktree、基线提交，以及上游开放的 PR。
2. 在编辑前立即重新核对全部三个替换 URL 与仓库元数据。
3. 仅编辑繁体中文。运行 Stage 00 读者体验、锚点、行组、链接以及可见路径检查。
4. 将冻结的表格翻译为英文与简体中文，不改变 URL、顺序、评级、数量或含义。
5. 增加三语 URL 到评级行的对齐校验，使翻译无法在保持总数不变的情况下互换两个评级。
6. 通过仓库脚本刷新仓库新鲜度快照，使新加入的 tldr 仓库获得覆盖；不要手工编辑 API 证据。
7. 依据最终 diff 与 GitHub API 的 UTC 日期更新 CHANGELOG。
8. 运行所有相关的文档与新鲜度校验。
9. 暂存明确路径，断言确切文件数量，记录暂存指纹，并运行一次独立的 `code-reviewer`。
10. 提交并针对 `codex/stage02-shot-terms` 创建一个叠加 PR。等待非空的绿色检查。保留 PR、分支与 worktree 完整，以供用户审查。

审查者确认后的任何编辑都会使其确认作废，并需要重新运行相关校验与审查。

## 验收标准

- 未展开的页面仍能解释 Stage 00 是否必要，并让学习者运行主练习。
- 所有重要术语与四个导航图标均保留。
- 首条命令与 Python 程序仍可复制/粘贴/运行。
- 三种语言各自包含 18 个资源、18 个链接、五个行组，以及总和为 18 的 `rowspan`。
- 同一资源在三种语言中的评级相同。
- 评级是编辑性质的学习优先级；易变的仓库人气计数不再回归。
- 三个替换项使用经核验的原始或官方项目来源，并配有对初学者准确的描述。
- 默认不展开任何 `<details>`。
- 所有必需的仓库校验通过。
- PR 保持开放且可审查，但在用户明确批准之前保持未合并。
