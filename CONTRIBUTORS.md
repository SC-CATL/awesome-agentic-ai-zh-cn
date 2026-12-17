# 贡献者 / Contributors

谢谢每一个让这份 repo 变更好的人。

---

## 🛠 Maintainer

- [@WenyuChiou](https://github.com/WenyuChiou) — 创立、整体 curation、phase 1-5 主要作者

## 🌱 Stage 维护者 / Stage maintainers

> 每个 stage 都欢迎社群志愿者挂名**长期维护者**——有空时 review 一轮、处理该 stage 的 issue、把关 PR。没有强制节奏。
>
> 想担任 maintainer？开个 issue 自荐就好，不用承诺固定 review 期程——能做几次就几次。

### 共用基础（Stage 0-2）

<div align="center" markdown="1">

| Stage | Maintainer | 加入日期 |
|:---|:---|:---|
| Stage 0 — 基础准备 | （社群 PR 机会） | — |
| Stage 1 — LLM 入门 | （社群 PR 机会） | — |
| Stage 2 — Prompt 设计 | （社群 PR 机会） | — |

</div>

### Track A — CLI Power User

<div align="center" markdown="1">

| Stage | Maintainer | 加入日期 |
|:---|:---|:---|
| A1 — CLI Agent 入门 + 选择 | （社群 PR 机会） | — |
| A2 — CLI Workflow Patterns | （社群 PR 机会） | — |
| A3 — Integration & Production | （社群 PR 机会） | — |

</div>

### Track B — Agent Builder

<div align="center" markdown="1">

| Stage | Maintainer | 加入日期 |
|:---|:---|:---|
| Stage 3 — 工具使用与第一个 Agent Loop ⭐ | （社群 PR 机会） | — |
| Stage 4 — Workflow Graph 与 Agent 框架 | （社群 PR 机会） | — |
| Stage 5 — Claude Code 生态 ⭐⭐（两条轨共用） | （社群 PR 机会） | — |
| Stage 6 — Memory · RAG · 进阶 | （社群 PR 机会） | — |
| Stage 7 — Agent 上线工程：可测、可看、可停、可恢复 | （社群 PR 机会） | — |

</div>

## 🌳 Branch 维护者 / Branch maintainers

<div align="center" markdown="1">

| Branch | Maintainer | 加入日期 |
|:---|:---|:---|
| 🔬 for-researcher | （社群 PR 机会） | — |
| 💻 for-developer | （社群 PR 机会） | — |
| 🎓 for-teacher | **特别欢迎自荐**（学术引用待深化） | — |
| 📊 for-knowledge-worker | **特别欢迎自荐**（目前最薄） | — |
| 👥 for-everyday-users | （社群 PR 机会） | — |

</div>

## 💬 内容贡献者 / Content contributors

> 每次 merged PR 或实质 issue 修正都会在这里留名。第一次 contribution 不分大小都会列入。

<div align="center" markdown="1">

| Contributor | 贡献 / Contribution | First contribution |
|:---|:---|:---|
| [@scott0127](https://github.com/scott0127) | **Stage 6 RAG 教材** — chunking strategies guide ([#2](https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/2))、unit guide overview ([#5](https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/5)) · **for-teacher 框架** — 3-tier 教师 AI 应用情境 + 学术引用 (Chen 2020 / Mittal 2024) ([#6](https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/6)) | 2026-05-08 |
| [@xfq](https://github.com/xfq) | **i18n correctness audit** — flagged BCP 47 / W3C compliance issue (`zh-CN` → `zh-Hans`) and provided the script subtag rationale ([#9](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues/9)). [W3C i18n lead](https://www.w3.org/International/). | 2026-05-10 |
| [@demo112](https://github.com/demo112) | **中国生态 catalog** — 新增 whale (DeepSeek terminal assistant) + a-stock-data (A 股工具包) 到 Chinese ecosystem ([#14](https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/14)) | 2026-05-14 |
| [@Rain120](https://github.com/Rain120) | **zh-Hans 大陆在地化** — 系统盘点 zh-Hans 镜像的台湾用词,促成 `scripts/zh-hans-localize.py`(curated 台→陆词表 + 大陆引号,已套全 54 档并进 lint CI gate;贡献者挂 commit `7f73b8a` Co-Author)([#18](https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/18)) | 2026-05-16 |
| [@JunLin-Bobby](https://github.com/JunLin-Bobby) | **Stage 3 ReAct 练习 bug fix** — `trace.append` 移进 `for tc in tool_calls:` 回圈内(原本在外层、一步多 tool 只记录 `tool_calls[0]`)+ 为 question 内的 lookup key 加引号避免 LLM 跨语转译失败(qwen2.5:3b + gemini-3-flash-preview 双模型交叉验证)([#26](https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/26)) | 2026-05-24 |
| [@thebrierfox](https://github.com/thebrierfox) | **§12 Finance hosted-MCP example** — 新增 YIELD INTELLIGENCE MCP (hosted remote server) 到 §12 其他常用、tri-locale。catalog 第一个用 style-guide §1 非 repo entry exemption 的 hosted-service entry (`形式 = hosted MCP server` 取代 Stars/License)、为 Stage 5 学习者示范 hosted vs self-hosted MCP 架构差异 ([#28](https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/28)) | 2026-05-26 |

</div>

---

## 🤖 AI 工具贡献

这个 repo 有相当部分的繁体中文翻译、结构审查、license 验证、跨档一致性检查由 AI 工具协助完成：

- **Claude (Anthropic)** — 主要 curation、结构设计、zh-TW 翻译、跨 phase planning
- **Codex (OpenAI)** — 多轮审查（Phase 2-5 各一次 + cross-phase audit），抓出实质的 license 错标、overclaim 用语、文件 drift 问题
- **gh API** — 所有 entry 的 stars / license / pushed-at 都用 `gh api` 验证过，避免幻觉

人工 review 仍是 ground truth——AI 找出**疑似问题**，最终决定（接受、拒绝、改写）由 maintainer 拍板。

---

## 怎么上这份名单

1. **Bug report / 连结修正 / 内容更新**：开 issue 或直接 PR
2. **新增 project entry**：照 [`resources/style-guide.md`](resources/style-guide.md) 的 schema 加，[PR template](https://github.com/SC-CATL/awesome-agentic-ai-zh-cn/blob/main/.github/PULL_REQUEST_TEMPLATE.md) 会引导 checklist
3. **担任 stage / branch maintainer**：开 issue 自荐，讲清楚你愿意 commit 多久（建议至少一季）
4. **改善 walkthroughs / scripts / 文件**：直接 PR

每次合并 PR 后，maintainer 会在这份文件加你的 GitHub handle + 贡献摘要。

---

## License

本文件内容遵循 repo 的 MIT license。贡献即视为同意以 MIT 授权你的内容。
