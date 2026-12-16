# 课程现代化实施计划

> **致 Codex：** 每个交付 PR 都使用 `bounded-agent-harness`、`verification-before-completion`，并调用独立的 `code-reviewer`。编辑每一章之前先做规划。

**目标：** 一次一个可逆章节地现代化整张学习地图，同时保持主路径足够简单，让新学习者始终知道下一步该做什么。

**架构：** 采用迁移列车（migration train）：先由一个小型基础 PR 确立共享规则与门禁，然后各章节 PR 按约定顺序推进仓库。普通章节是一个自包含的三语 PR。高风险章节使用由两三个 PR 组成的短叠层，每个 PR 都可独立审查、可独立回滚。

**技术栈：** Markdown、MkDocs、mdBook、Python 校验脚本、GitHub Actions、原生 Git 叠层分支、GitHub PR。

---

## 1. 审计基线

- 基线：位于 `b5282ed682d2ecce19d208eafd380888cddce733` 的 `origin/main`。
- 审计 worktree，已提升为第一个交付分支：`codex/curriculum-reader-contract`。
- 用户的主工作区未被改动；其中先前就存在的 `stages/01-llm-basics.md` 修改属于并发的 Claude 会话。
- 已检查的仓库规模：234 个 Markdown 文件、684 个唯一 URL。
- 快速链接审计：验证了 361 个 GitHub URL，0 个失败，快速模式跳过了 323 个非 GitHub 或需登录的 URL。
- 既有的模板、镜像对齐与图片语言环境门禁均通过。这只证明结构没有退化；并不能证明页面易读或内容在语义上是最新的。

## 2. 阅读负担发现

下表中的数字是最终 reader-UX 检查器的保守 zh-TW 源码级代理指标：首次加载时可见的非空白 Markdown 字符数。默认展开的正文和围栏代码会计入；HTML 注释和收起状态的正文不计入。它是一项棘轮指标（ratchet metric），并非对浏览器 DOM 文本长度的断言。

| 页面 | 可见字符数 | `<details>` | 默认展开 | 初步结论 |
|---|---:|---:|---:|---|
| Stage 00 | 2,125 | 5 | 0 | 已迁移；作为前置条件网关的样板 |
| Stage 01 | 6,609 | 14 | 3 | 主路径已迁移，但仍有三条展开的代码路径，作为明确的基线保留 |
| Stage 02 | 13,702 | 8 | 4 | 下一个迁移对象；太多代码与配置可见 |
| Stage 03 | 17,377 | 7 | 1 | 需要面向初学者的核心内容，加上折叠的技术深度 |
| Stage 04 | 14,960 | 0 | 0 | 需要渐进式披露，并更新框架时效性 |
| Stage 05 | 53,437 | 1 | 0 | 阅读负担风险最高；必须使用短叠层 |
| Stage 06 | 38,465 | 2 | 0 | 研究综述与初学者教程混在一起 |
| Stage 07 | 24,856 | 0 | 0 | 生产概念与资源目录需要分离 |
| Stage 07.5 | 34,532 | 0 | 0 | 参考地图内容被呈现得像必读材料 |
| Stage 08 | 24,246 | 0 | 0 | 安全敏感且时效性极强；使用短叠层 |

其他高负担页面：

- 根目录 `README.md`：334 行、13,855 可见代理字符，无渐进式披露。
- Walkthrough：623 行、14,140 可见代理字符，无渐进式披露。
- Cookbook：606 行、14,760 可见代理字符，无渐进式披露。
- Glossary：472 行、17,798 可见代理字符，无渐进式披露。
- MCP / Skills 目录：1,136 行、30,774 可见代理字符，无渐进式披露。
- 五个读者分支：全部为零个 `<details>`；研究者与开发者路径既需要更新时效性，也需要更清晰的第一个动作。

## 3. 审计确认的跨项目缺陷

### 3.1 门禁不衡量读者体验

当前门禁可以让一个可见文本达 53,000 字符的页面通过。应新增一个只针对已迁移页面、逐步收紧的 reader-UX 门禁。它必须测量可见文本、默认展开的 details、可见的深链标题、资源分组结构以及三语对齐，同时不能仅因时间流逝就让未改动的页面失败。

### 3.2 贡献者契约与新的阅读规则冲突

`CLAUDE.md` 要求每个 Ollama Path A 代码块都使用 `<details ... open>`。`stages/DESIGN.md` 和风格指南也保留了这一例外。Stage 02 说明了无条件例外为何过于宽泛：在读者理解章节之前，就有四个大型代码块可见。

用以下决策取代无条件规则：

- 练习标题、结果和第一个动作保持可见。
- 长代码和故障排除保持折叠。
- 仅当 Path A 是唯一即时动作且其渲染正文较短时，才可以展开。
- Path B 保持折叠。

### 3.3 学习路线表达不一致

- `README.md` 将 Track A 列为 A1、A2、A3，然后是共享的 Stage 5。
- `PROGRESS.md` 与最短路线句子使用 A1、A2、Stage 5、A3。
- `learning-map.png` 在视觉上使用 A1 → A2 → A3 → Stage 5，且遗漏了 Stage 7.5。

用户要求的顺序被视为**编辑顺序**，而不是自动成为学习者路线。在最终一致性阶段，选定一条规范学习者路线，先更新文本，再重绘图片。

### 3.4 工具身份零散分布

OpenRouter 和 OpenCode 出现在 Stage 1 示例、Track A、安装配置、cookbook、glossary 和 CLI 对比页面中。Pi 没有稳定的学习地图条目。初学者需要一张共享的身份卡片：

| 事物 | 通俗角色 | 规范的详细主页 |
|---|---|---|
| LLM | 生成答案的大脑 | Stage 01 |
| Direct provider API | 通往某一家模型公司的直连门 | Stage 01 / 安装配置指南 |
| OpenRouter | 跨提供商的统一 API 与计费/路由层 | Stage 01 简短卡片；Stage A1 详细对比 |
| OpenCode | 可选用不同模型的开源编码智能体 / harness | Track A1；从 Stage 05 交叉链接 |
| Pi | 极简终端编码 harness，可通过 packages、skills、prompts 和 providers 扩展 | Track A1；Stage 05 中的进阶 SDK 说明 |

官方身份来源：

- [OpenRouter FAQ](https://openrouter.ai/docs/faq)
- [OpenCode 文档](https://opencode.ai/docs)
- [Pi 文档](https://pi.dev/docs/latest)

### 3.5 资源表混淆学习层级

许多页面把教程、生产框架、历史仓库和灵感清单放进同一张排名表。星级数量吸引注意力，却不能说明从哪里开始。对于各阶段页面：

- 保留一份可见的“从这 3 个开始”清单。
- 折叠完整资源表。
- 用独立的 `<tbody>` 块和 `scope="rowgroup"` 表头对行分组。
- 使用 `best for`、`start here`、`status`、`license` 和 `verified on`，而不是星级数量。
- 历史项目只放在明确标注的历史分组中。
- 让目录（而不是每一章）承载易变的人气元数据。

## 4. 迁移列车与 PR 方法

### 4.1 规则

1. 绝不在一根分支里重写整个站点。
2. 每个合并的 PR 必须自身有用，并且一次 revert 即可回滚。
3. 普通章节：一个三语 PR，包含 glossary/index/changelog 的直接更新。
4. 大型或高风险章节：两到三个叠层 PR，绝不跨多个章节形成长叠层。
5. 叠层 PR 针对前一个主题分支开放。自底向上合并。下层 PR 合并后，将下一个分支 rebase 到 `origin/main`，用 `--force-with-lease` 推送，重新指定目标分支，并重新运行所有门禁。
6. 审查者的确认对应一个暂存指纹（staged fingerprint）。任何文件改动都会使其失效。
7. 每个 PR 做 squash，使每个迁移层都有一个干净的回滚提交。
8. 在合并后的 SHA 的主干 CI 通过之前，不要开始下一个章节。

### 4.2 计划中的列车

| 顺序 | 交付 | 形态 | 原因 |
|---:|---|---|---|
| F0 | 读者 UX 契约与棘轮门禁 | 一个 PR | 在 Stage 02 之前解决 Path A 规则冲突 |
| F1 | 仓库链接健康与声称时效性 | 一个 PR | 在新增更多 Stage 02 资源之前升级现有提示性检查 |
| 02 | Prompt engineering | 两 PR 短叠层 | 先做读者路径；第二个做可运行的 prompt-eval 示例 |
| A1 | CLI 身份与首次选择 | 一个 PR | 补充 OpenRouter/OpenCode/Pi 的区别与最新配置 |
| A2 | 可复用的 CLI 工作流 | 一个 PR | 简化命令、规则与可迁移的 prompt 概念 |
| A3 | CLI 集成与生产 | 一到两个 PR | 大量快速变化的工具以及安全/成本声明 |
| 03 | 工具使用与第一个智能体 | 一个 PR | 核心路径可与进阶变体分离 |
| 04 | 智能体框架 | 一个 PR | 时效性负担重，但只有 235 行规范文本 |
| 05 | Claude Code 生态 | 三 PR 短叠层 | 947 行、91 个 GitHub 链接、107 个版本标记、图表重写 |
| 06 | 上下文、RAG 与记忆 | 三 PR 短叠层 | 初学者路径、研究附录，然后是示例/资源 |
| 07 | 多智能体与生产 | 两 PR 短叠层 | 核心生产循环，然后是基准测试/资源 |
| 07.5 | 进阶概念阅读地图 | 两 PR 短叠层 | 简化入口地图；将深度研究移入折叠参考 |
| 08 | 接口与安全 | 两 PR 短叠层 | 计算机/浏览器/沙箱事实以及安全审查 |
| X1 | 读者分支 | 五个小 PR 或两个短叠层 | 研究者、开发者、教师、知识工作者、日常用户 |
| X2 | Cookbook、glossary、catalogs | 按资源划分的 PR | 保持可搜索性；不要盲目折叠定义 |
| X3 | 完整 walkthrough | 一到两个 PR | 保留端到端价值，同时逐步暴露检查点 |
| X4 | 最终一致性 + README + 图表 | 两 PR 短叠层 | 先规范路线/文本；再图片和首页 |

## 5. 各阶段审计备注

### A1–A3

- 三个页面都没有任何渐进式披露。
- A1 仍链接旧的 `sst/opencode` 路径，同时又声明仓库已经迁移；直接使用 `anomalyco/opencode`。
- 只有在确认 `pi.dev` 及其当前 package/repository 身份之后，才添加 Pi。
- 比较产品之前，先区分模型提供商、路由器、订阅、编码智能体、IDE 和本地运行时。
- 安全默认值、身份认证、本地模型支持和订阅复用需要按官方来源核查。

### Stage 03–04

- Stage 03 仍把 CoT 定义为暴露推理过程，并指向 Stage 02 的旧练习；在 Stage 02 之后更新。
- Stage 03 包含 42 个外部链接和 21 个 GitHub 仓库；保留一条简短的规范路线，并折叠备选内容。
- Stage 04 没有 `<details>`，且包含快速变化的框架/API/版本声明。编辑示例之前，先根据官方文档和仓库发布信息核实每个框架。

### Stage 05

- 项目中可见文本负担最高。
- “7-layer”图包含一个 `Layer 2.5`，其 Prompt/Context/Harness 括号对初学者来说难以对应。
- 将工作拆分为基础/定制、子智能体/工作流，以及 SDK/图表这几个层次。
- 将 Claude 专用命令、功能成熟度、模型名称、身份认证、权限和插件结构视为时效敏感内容。

### Stage 06–08

- Stage 06 重复了本应属于 Stage 01 的当前模型对比；链接到 Stage 01，而不是维护两张当前模型表。
- Stage 06 有 151 个外部链接和 109 处年份引用。让一条简单的 RAG/记忆路径保持可见，并把研究综述移入面向研究者的附录。
- Stage 07 有 34 处星级声称且没有渐进式披露；将生产检查清单与基准测试全景分开。
- Stage 07.5 是一张阅读地图，而不是一章长度的必读教程。让“你遇到的是哪个问题？”的决策可见，并折叠 12 个概念的参考内容。
- Stage 08 安全敏感。关于浏览器/计算机使用、沙箱、权限和数据处理的声明必须使用最新官方来源。

### 读者分支与资源页面

- 给每个角色分支添加一个可见的“今天从这里开始”动作。
- 研究者内容需要有最新的研究工作流工具、证据边界、引用核实和隐私指南。
- 开发者内容需要有最新的 CLI/IDE 智能体身份、规划/审查/回滚工作流和安全默认值。
- 教师内容需要更强的证据以及年龄/隐私/学术诚信指导。
- Cookbook 食谱应先展示结果；安装配置、变体和故障排除折叠在下面。
- Glossary 应保持可直接搜索。先给简短定义，折叠示例/历史，而不是隐藏术语本身。
- 1,137 行的目录需要分类导航、状态/时效元数据，或许还需要生成的筛选器；不要将每个条目都变成独立的 `<details>` 块。

## 6. 图表决策日志

| 图表 | 当前决策 | 最终动作的触发条件 |
|---|---|---|
| 主学习地图 | 稍后重绘 | 在确定规范 Track A 顺序与共享枢纽路线之后 |
| 分支决策树 | 暂时保留 | 仅当角色名称或分支边界变化时重绘 |
| Stage 05 架构 | 随 Stage 05 一起重绘 | 当前层数与学科边界令人困惑 |
| Stage 07.5 概念簇 | 移至进阶/折叠区域；如有需要创建更简单的入口地图 | 在 12 个概念重新验证之后 |
| Stage 06 小型流水线图 | 在 Stage 06 期间重新评估 | 若每张图能直接帮助一个可见任务则保留 |

当文本或语义化 HTML 能以无障碍方式表达关系时，优先使用它们。只有在空间关系能实质性地提升理解时，才生成本地化图片。

### 仓库时效性是独立门禁

现有自动化已经检查失效链接、星级漂移和新增仓库元数据，但它不能证明每一条写下的状态、许可证、版本或推荐仍然为真。在 F0 之后以独立 PR 交付 F1：

- PR 检查仅查询新增或变更的仓库链接，并在硬性矛盾处失败，例如仓库缺失/私有、仍被积极推荐的项目已归档，或声明的许可证与 GitHub 元数据不一致。
- 定时任务清点每个唯一的 `github.com/owner/repo` 链接，跟进仓库迁移，记录 `archived`、`disabled`、`pushed_at`、最新发布、默认分支和 SPDX 许可证，并同时上传 JSON 证据与可读报告。
- 仅凭时间久远只算警告。稳定的规范可以很旧而并不过时；绝不能把 `pushed_at` 当作唯一的删除规则。
- 产品能力、模型价格、API 可用性以及其他非仓库声明，使用针对页面的官方来源事实包和 ISO 验证日期。GitHub 元数据无法验证这些声明。
- 临时 API 故障、次级速率限制和 GitHub 宕机应产生明确的“未验证”结果并保留先前的快照。它们绝不能伪装成一次干净的扫描。

详细设计：[`2026-08-27-repository-freshness-gate.md`](./2026-08-27-repository-freshness-gate.md)。

## 7. 新增验收门禁

### 任务 1：添加 reader-UX 棘轮

**文件：**

- 创建：`scripts/check-reader-ux.py`
- 创建：`scripts/test_reader_ux.py`
- 创建：`scripts/reader-ux-pages.yml`
- 创建：`scripts/requirements-reader-ux.txt`
- 修改：`.github/workflows/stage-template-check.yml`
- 修改：`CLAUDE.md`
- 修改：`stages/DESIGN.md`
- 修改：`resources/style-guide.md`
- 修改：`resources/style-guide.en.md`
- 修改：`resources/style-guide.md`

**检查：**

- 已迁移页面有配置好的最大可见字符数。
- 必需的深链标题保留在 `<details>` 之外。
- 未超过页面特定的默认展开额度。
- `<details>` 绝不为了时间、前置条件、成本、长表格、故障排除或可选阅读而使用 `open`。
- 资源行组使用 `<tbody>`、`scope="col"` 和 `scope="rowgroup"`。
- 三种语言环境使用相同的 reader-UX 配置和章节标识。
- 过期的审查日期在定时任务中发出警告；它们不会仅因时间流逝而破坏一个无关的 PR。

### 任务 2：为每个章节 PR 运行标准门禁

按以下顺序运行：

```powershell
git diff --check
python scripts/check-reader-ux.py
python scripts/check-stage-template.py
python scripts/check-anchors.py --strict
python scripts/test_anchor_slug_parity.py
python scripts/check-mirror-parity.py
python scripts/check-locale-links.py
python scripts/zh-hans-localize.py --check
python scripts/check-hans-chars.py
python scripts/check-image-locale.py --strict
python scripts/check-duplicate-repos.py
python scripts/check-2026-freshness.py
python scripts/build-docs-tree.py
python -m mkdocs build --quiet
```

然后运行章节专属的示例测试，执行元素落点审计，对比三语语义，并在最终暂存指纹上调用一位独立的 `code-reviewer`。

## 8. 停止条件

出现以下情况时，停止当前章节并征求方向：

- 两个官方来源相互矛盾，且较新的来源并未明确取代较旧来源；
- 某个术语或项目名称有歧义，例如“Pi”，且没有确认的官方 URL；
- 某项改动会改变规范学习者路线，而不仅仅是澄清它；
- 某个叠层 PR 若不削弱门禁就无法独立通过；
- 并发的 Claude 编辑触及相同字节，且无法在不做二选一的情况下整合。
