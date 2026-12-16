# 测试计划 — T3+ 验证记录

> 更新于 2026-09-13。开头的表格是历史 T3+ 基线；后续章节分别记录
> 当前逐章现代化层。
> 旧分支 `t3-stage-4-6-7-unverified` 已合并进 `main` 并删除，
> 但较新的层只有在它自己的分支到达 `main` 后才算已发布。

## 当前自动化清单

在 2026-09-13，仓库包含 58 个受跟踪的 `scripts/test_*.py`
模块，并且 `python -m pytest scripts --collect-only -q`
收集到 1,145 个测试。这是
带日期的清单，不是永久的徽章。任何后续更改之后，必需的 PR 门禁和一次全
新的测试收集运行才是事实来源；下方历史练习数量不得被引用为当前全仓库总数。

## 已审计的首次使用术语

首次使用层覆盖九个章节系列中的 50 个经人工检查的术语/
页面对，包含 150 个语言区域用例。它不会检测每一个全
大写词元，也不声称站点中的每一个缩写都已被审计。每次首次出现
都显示其经核实的全名和简短的学习者释义。现有的标题锚点、
代码、来源链接、产品名称、原始图像和资源事实保持稳定。例
如，LoRA 即 Low-Rank Adaptation（
低秩适配）：小型可训练矩阵适配冻结模型。RL 仍是更广泛的
基于奖励的学习方法；RLHF 则专门使用人类反馈或偏好。

`scripts/test_first_use_acronyms.py`
使用现有的固定版本 Markdown 依赖和一个
仅供测试使用的标准库 HTML 解析器，渲染有限的已登记输入
。它拒绝出现在后面位置的术语定义以及仅出现在代码、注释、折叠
内容、隐藏元素、属性或图像 alt 文本中的名称。未改动的
短标题可以使用紧邻其旁的可见定义。模型生命周期训练的固定样例复
用同一个辅助函数。单独的图像位置用例要求在手动检查的训练图之
前显示可见图例。原始图像哈希使经审查的训练图和横幅图稿保持
稳定，但不证明语义。人工审查仍会检查含义和实际显示的图像标签。

README 导航头部对 CLI 和 MCP 是一个狭窄的例外：它以
横幅和项目标题开始，不带独立的术语段落。
`scripts/test_main_readme_content.py` 保护这个干净的头部
及其可见的语言区域正确路由（通往 Track A1 和术语表），包
括把任一术语定义放回横幅之前或之后的变异用例。Track A1 中
的 CLI 和术语表中的 MCP 仍登记在上文未改动的首次使用检查中
。其他 README 术语以及所有教学页面/图像检查保留原有规则。

现有的读者用户体验字符计数器保持不变。Stage 1 的限制仅从
8197 / 12475 / 8222 刷新为 8569 /
13193 / 8599（zh-TW / en / zh-Hans）
，术语表限制从 14161 / 24446 / 14471 刷新
为 14380 / 24657 / 14690。这六个上限等于最
终测得的代理长度，没有余量。单独的英文 README 源长度上限
从 14000 变为其精确测得值 14277 个字符；其基础源为
13979，因此净增加为 298。在刷新之前，仅对新添加的名称
/含义进行了压缩。中文 README 源上限仍为 14000。所
有其他页面上限以及现有的披露/资源/标题棘轮保持不变。这是针对
新要求的可见定义的有界契约刷新，并不声称旧的大小指标没有变化，也不
是对阅读质量的衡量。发布版本会发布繁体中文、简体中文和英文说明
，不生成或附加 PDF。下方 PDF 检查仅适用于独立手动导出。

## 独立 PDF 导出布局检查（发布流程之外）

`scripts/build-pdf.sh` 将具有八个或更多表头列的生
成表格标记为 A4 横向页面。课程文本、URL、自然列宽以及现有的
8.5pt 表格字体保持不变。`scripts/test_release_manifest.py`
检查分类和故障关闭的几何规则。
`release_manifest.py validate-pdfs` 使用
`pdftotext -bbox-layout` 检查所有三个版本中每个物理页
面的文本边界，包括横向页面。这检测页面外文本，而不是单元格重叠、图像裁剪
或可读排版。发布重建的资产之前，检查代表性的已渲染宽表、封面和普通页面。

## 可见的必读内容与资源契约

重要阅读内容、精选项目以及完整的带评级学习资源表是学习者路径的一部分，因此折叠的
`<details>` 块不能是它们唯一的落点。全局的
`forbidden_closed_summary_terms` 列表在每个已登记语言区域中阻止诸如 “
Required reading”或“Learning resources”之类的披
露摘要。每个页面还在 `scripts/reader-ux-pages.yml`
中为相关可见章节配置 `visible_section_minimums`，包
含 `min_links` 和 `min_ratings`。检查器渲染可见
Markdown，然后统计真实文本链接和可见评级文本。它接受行内、引用式、自动链接和
HTML `<a href>` 条目，但忽略折叠披露内容、代码示例、仅图像链接、
图像 alt 文本、链接目标、仅片段导航、隐藏 HTML 以及只是看起来像条目
的属性。长设置说明、替代方案、成本和故障排除可以保持折叠。一个专门的超大目录是唯
一的刻意例外：其类别选择和安全边界保持可见，而数百个单独条目可以按类别按需展开。

折叠摘要门禁适用于全部 25 个已登记页面。精确的章节最低数量保护已现代化的章节和
角色路径，包括 Stage 0–8、Stage 7.5、Track A1–A3 以及 Researcher 和 Developer
路径。这使规则可衡量：现在移除或重新隐藏一个带评级行会在审查之前失败，而不是
依赖记忆。
使用 `pip install --require-hashes -r scripts/requirements-reader-ux.txt` 安装其
固定版本的本地依赖。

## 公共入口路由契约

`scripts/test_site_route_coherence.py` 现在将 README 和 docs 落地页视为课程的一部分，
而不是装饰。三语 README 必须列出八个主题阶段加上 Stage 0 准备检查以及 Stage 7.5
阅读停靠点，展示结果优先的路由表，并将所有时长数字保留在一个折叠的时间估计披露中。
测试阻止旧式的阶段数量简写、固定的前沿年份窗口、近似代码行数声明以及旧式空白文件
重写练习。

每个落地页必须按从 Stage 0 到 Stage 8 的顺序展示十张卡片，包括
Stage 7.5。仅 README 使用的横幅实验在同一 `1672×941`
画布上使用三个自包含动画 SVG 和三个匹配的静态 PNG；现有图像预算未
提高。可复现性契约记录 Track A 为 A1 → A2 → Stage 5 →
A3 → Stage 8，Track B 为 3 → 4 → Stage 5
→ 6 → 7 → 7.5 → Stage 8，位于角色路径之前。它禁止易变的时
长、价格、版本、年份和星标指标。人工审查仍会检查文本渲染、对齐和箭头／图标重叠。

`scripts/test_banner_svg.py` 锁定原始嵌入图稿哈希、共享
路由拓扑、18 秒时间线（2 / 6 / 8 / 2）、安全的 SVG 表面、精确
重新生成、匹配的 PNG 像素以及本地化静态链接。叠加坐标遵循各语言的原始本地化插图
；图稿现有的排版、图标、颜色和构图不重绘。站点/PDF 支持测试覆盖 PNG 替换
、预加载（eager loading）和本地化控件。浏览器验收检查 320 /
375 / 768 / 1440 px、浅色/深色模式、减少动态效果、无 JavaScript
、停止/播放、即时导航，以及来自两条路由和循环边界处的帧。GitHub
README 播放与其原始 SVG/文件预览分开验证；不支持的动画仍保持一幅完整地图。

图标动效后续层复用每种语言的 13 个原始图稿裁剪：基础元素、两个 CLI 光标、
两个工具图标、两个 Hub 箭头、一个检查清单以及五个角色图标。测试将 SVG `use`
引用限制为单一固定图稿，检查裁剪边界和共享动效窗口，并让最后 2 秒保持静止。
浏览器检查必须证明全部 39 个本地化图标区域确实发生变化，检查裁剪边缘和文本间隙，
比较静止帧，并确认减少动态效果同时禁用图标动效及其底层。静态 PNG 和 PDF 横幅
保持不变。

`scripts/test_main_readme_content.py`
保护 README 的渐进式阅读路径。它要求主路由、角色选择、重要
术语、必读内容以及十个带评级学习资源保持可见。只有四个次要分组可以以折
叠状态开始。资源表必须保留三个真实行组（`3／3／4`），并且三个语言区
域必须保持相同的链接、顺序、评级和含义。大小限制防止入口慢慢再次变得拥
挤。这些检查保护形态；最终人工审查仍会确认简洁的措辞没有删掉重要思想。

## 历史 T3+ 基线（在 `main` 上）

| 批次 | 内容 | 验证方式 | 修复的缺陷 |
|---|---|---|---|
| Phase 3 — Stage 1 + 3 文件夹重命名（6 个文件夹） | `starter.py`（Ollama）/ `starter_anthropic.py` / 两个测试套件 | 每个文件夹运行 `python test.py` + `python test_anthropic.py` | 0 |
| Phase A — `stages/03-tool-use-and-hello-agent.md` 行内 `<details>`（练习 2-6） | 5 个简化行内块 + zh-Hans 漂移 | `wc -l` 行数对齐，`grep` 确认无残留繁体字 | 0 |
| Phase B — `examples/stage-5/tool-calling-tutor/` 技能 | SKILL.md + 3 个三语参考 + 可执行离线契约 + 三语 README | frontmatter、安装安全参考、相对链接、五条路由、安全措辞、PowerShell 优先安装以及离线检查器均经过回归测试 | 0（有意不声称实时模型质量） |
| Phase C — 交叉引用 | stages/03 + stages/05 + CLAUDE.md 链接 | `grep -c` 确认 7 个文件中共 10 处引用 | 0 |
| **Stage 4（5 个示例）** | LangGraph + CrewAI + LangGraph 工作流 + Smolagents + Pydantic AI | 8/8 测试套件验证通过；ex2 CrewAI 在 Python 3.14 上受安装阻塞（tiktoken/regex wheel）——代码未修改发布 | 3（ex3 中的 i18n 键不匹配 + ex4 中 Smolagents 文档字符串的 `Args:` 要求 + ex5 测试中的 Pydantic AI 版本回退） |
| **Stage 6（5 个示例）** | 嵌入 + ChromaDB + 分块 + 完整 RAG + 长期记忆 | 10/10 测试套件验证通过 | 2（ChromaDB `kb` 集合名对 Chroma 1.0+ 来说太短；`EphemeralClient` 状态在测试夹具之间泄漏） |
| **Stage 7（5 个示例）** | 多智能体辩论 + 评估 + 可观测性 + 流式/缓存 + FastAPI 部署 | 10/10 测试套件验证通过 | 1（运算符优先级：fake_agent 调度器中 `and` 比 `or` 结合更紧） |

**仅针对此表的历史结果：** 28/30 个测试文件运行通过，其中有一个
CrewAI 在 Python 3.14 上的安装注意事项，以及一个当时待定的实时技能自动加载检查。
此数字早于当前必需门禁，并非当前仓库测试总数。

**修复的缺陷总数**：6— 全部位于提交 [`50c3bf8`](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commit/50c3bf8)。

## ✅ Stage 2 提示词评估示例（2026-08-27）

`examples/stage-2/01-prompt-eval-loop/` 现在为初学者提供一个小的、可重复的循环：运行相同的六条客服消息，在提示词中添加三个示例，重新运行，并比较两个分数。

- `python starter.py` 和 `python starter_anthropic.py` 都在没有模型或 API 密钥
 的情况下运行确定性夹具。可见的 `3/6 → 6/6` 结果解释了机制；它**不是**模型基准，也不承诺少样本示例总能改进结果。
- `python test.py`：提示词构建、严格标签评分、全部六个用例以及 Ollama/OpenAI 兼容响应形态均为 **4/4 通过**。
- `python test_anthropic.py`：Anthropic 文本块处理和请求构建为 **2/2 通过**。
- 实时 Ollama 和 Anthropic 质量是可选的学习者自行检查内容。CI 不依赖非确定性模型分数，也不花费 API 费用。

## 🟢 教学法 v1 也已发布（2026-05-13）

在会话后期才认识到：每个 `starter.py` 都是一个**完整解答**，而不是 TODO 骨架。克隆并运行 `python test.py` 的学习者无需编写任何代码就能通过。

v1 修复（仅文档，无代码重命名）：

- `docs/HOW_TO_USE.md`— 完整的主动与被动学习方法（约 200 行，zh-TW）
- 22 个练习 README—🎓 提示框曾教过“重命名并重写”快捷方式并链接到 HOW_TO_USE；2026-08-30 的读者用户体验层用“运行 → 改动一处 → 重新测试”取代了该快捷方式
- 主 README × 3 种语言— 在顶层呈现元指令

已发布于提交 [`d598e37`](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commit/d598e37) + [`2cf99fe`](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commit/2cf99fe)。

## ⚠ 仍存在于 `main` 上的已知注意事项

1. **CrewAI 练习（Stage 4 ex2）**未在 Python 3.14 上测试——tiktoken + regex 尚无 wheel。代码未经更改发布；Python 3.11/3.12/3.13 上的用户应当没问题。如有需要，在 `examples/stage-4/02-multi-agent-roles/README.md` 顶部为未来学习者记录这一点。

2. ~~**tool-calling-tutor 技能仅做过结构验证**~~—**已于 2026-08-28 解决**。05B 层修复了复制命令，使每个捆绑引用通过 `${CLAUDE_SKILL_DIR}` 解析，用 `python evals/check_evals.py` 替换无效的 promptfoo 配置声明，并执行五个离线行为契约。回归还检查三语 frontmatter、引用路径、相对链接、安全边界、移除不支持的基准以及 PowerShell 优先安装。它不调用实时模型，也不声称模型质量分数；直接 `/tool-calling-tutor` 调用仍是诚实的人工产品检查。

3. ~~**Walkthrough 中的 Python 从未执行过**~~—**已于 2026-08-10 解决**。`walkthroughs/build-first-agent-in-7-steps.md` 中全部 9 个 python 代码块（304 行）被提取为文档所称的文件名，并在 Python 3.14 的干净 venv 中执行，使用 mock 的 `Anthropic` 和 `requests`（无 API 密钥，无花费）：Stage 1-6（6 个块）加上 Stage 7 provider、可观测性包装器和 FastAPI 服务。在全部三个语言区域中发现并修复了**四个**真实缺陷，外加两个甚至无法解析的 zh-Hans 块（`
` 展开为真实换行，因此 Stage 1 和 `reflect` 抛出 `unterminated f-string literal`—— 简体中文读者遇到的第一个脚本就崩溃了）：Stage 6 的向量记忆根本没有存储任何东西（空数据库提前返回意味着 `store_paper` 从未被到达，再加上硬编码的 `"..."` id 被 `collection.add()` 静默忽略）；`compare_with_memory` 的 `comparison` 被丢弃，因为 `State` 从未声明它；并且 `import step2_paper_summary` 在模块级别发出计费 API 调用，后续每个阶段都继承了它。修复后实测：记忆计数从 1→2→3，`comparison` 在状态中保留，四个被导入的模块进行 0 次 API 调用；Stage 6 现在存储每篇论文自己的摘要，而不是三个逐字节相同的 `[Reviewer verdict: PASS]` 字符串——`compare` 节点读取 `messages[-1]`，那是 `reflect` 的裁决，不是摘要。2026-08-10 完成：可观测性导入已更正为包级 `observe`，FastAPI 端点经检查确认 HTTP 200 和缺失字段 HTTP 422 行为。**仍未完成**：针对实时 API 密钥的端到端输出质量尚未测试—— 目前每次运行都 mock 了模型。

2026-08-31 的一致性层新增了 `scripts/test_walkthrough_coherence.py`。它锁定三个语言区域页面使用相同的当前官方来源和新鲜度标记；从学习者路径中移除已弃用的 LangGraph `create_react_agent`、不安全的 arXiv HTTP／无超时抓取、全局 Promptfoo 安装以及版本历史散文；并要求可见的 20 用例 Eval 种子、当前 Langfuse LangChain 回调／基础 URL／刷新契约、Human Approval／Checkpoint／Resume／Idempotency／Recovery 契约、非 root 只读本地容器、语言区域正确的 Safe Execution 链接、Stage 8 最小接口表以及 `needs_review` 安全退出。回归使用假图执行纯当前智能体包装器，以证明 Memory 摘要／比较保留、回调和递归预算到达图、不允许的来源故障关闭，以及图预算耗尽返回类型化安全退出。结构和假边界测试仍不声称实时模型质量、托管追踪投递、提供商 token／成本报告、提示注入抵抗力或生产隔离。

4. ~~**完整解答教学法缺口**~~—**已于 2026-08-30 解决**。`docs/HOW_TO_USE.md` 和 39 个三语 Stage 1–4 练习 README 现在教授一个小循环：运行提供的 starter，恰好改变一处，重新运行现有测试，然后如果失败就修复或撤销这一处改动。受维护的示例仍可直接运行；学习者无需重命名文件或在开始前重建整个解答。

5. ~~**🎓 提示框的三语镜像不完整**~~—**已于 2026-08-02 解决**。🎓 提示框和 📚 深入材料块现在位于 **22 个**练习 README 中 **21 个** 的 `.en.md` + `.md` 镜像中（202 行块引用）。第 22 个 `examples/stage-1/04-cross-provider` **不是提示框缺口**—— 它是唯一一个**完全没有镜像文件**的示例文件夹，因此它首先需要完整的三语翻译，而不是提示框移植。阻塞性 CI 门禁（`scripts/check-mirror-parity.py`）现在阻止此类缺口再次出现。

较温和的 `scripts/check-mirror-sync.py` 提醒也将 `/` 和 `\` 视为同一仓库路径。`scripts/test_mirror_sync.py` 向它提供 POSIX 和 Windows 两种路径拼写，因此同步的三件套不会仅因为贡献者在 Windows 上运行门禁就被报告缺失。Mirror Sync 工作流同时监视检测器及其回归文件，然后在检测 PR 缺口之前运行无依赖测试。

6. ~~**试点练习漂移**~~—**已于 2026-08-02 解决**。`examples/stage-3/03-react-from-scratch/README.en.md` + `.md` 缺少整个免费本地 Path A（Ollama），并在 Anthropic 标题下运行 Ollama 脚本；现在两者都与双路径规范一致。

## 🔵 Stage 5 + Track A — 当前覆盖范围

### Track A1-A3 CLI 轨道 — **大纲已完成，刻意不设 `examples/` 文件夹**

在 `tracks/cli/A{1,2,3}-*.md` × 3 种语言中记录了 12 个动手练习（zh-TW 规范约 367 行）：

| 文件 | 行数（zh-TW） | 练习 |
|---|---|---|
| `tracks/cli/A1-cli-intro.md` | 157 | CLI-1 安装与第一次唯读任务 / CLI-2 项目指令 / CLI-3 第二个 CLI 重跑 / CLI-4 假凭证与安全失败 |
| `tracks/cli/A2-cli-workflow.md` | 221 | CLI-5 项目指令 / CLI-6 Skill / CLI-7 多步骤拆解 / CLI-8 可移植提示词 |
| `tracks/cli/A3-cli-production.md` | 241 | CLI-9 MCP server 接 CLI / CLI-10 GitHub Actions / CLI-11 成本跟踪 / CLI-12 plugin 跨团队分享 |

**未构建 `examples/track-a/` 文件夹—— 这是有意为之**。CLI 练习是：

- Bash 命令（`ollama pull`、`claude` 安装、MCP 服务器安装）
- Markdown 编写（项目指令文件和 `SKILL.md`）
- YAML / JSON 配置（GitHub Actions `.yml`、`plugin.json`、`marketplace.json`）
- **不是 Python SDK 代码**，因此双路径 Ollama/Anthropic 的 `starter.py` + `test.py`
 模式不适用。

Track A 的学习者做什么：在他们自己的真实仓库（其工作代码库，而非示例）上遵循大纲文档中的每个编号练习。`tracks/cli/A*.md` 文件包含用于自检的成功标准。

**核心参考**：[`resources/cli-agents-guide.md`](../resources/cli-agents-guide.md)—9 个 CLI 的身份、提供商、登录和安全参考；完整对比默认折叠。

**潜在 v2**（尚未提交）：可以发布 `examples/track-a/`，包含示例项目指令文件、`skills/review-changes/SKILL.md` 和示例 GHA 工作流 yml。低优先级—— 当前大纲是自包含的。

### Stage 3–4 — 已覆盖从 Agent Loop 到 Workflow Graph 的桥梁

Stage 3 是第一个 **Agent Loop** 章节。它的三个本地化标题、开篇定义和可见核心术语使用精确序列 `model → tool call → execute → tool result → model`。三篇必读内容、全部六个练习结果和首个可执行行动，以及完整的 21 行带评级资源地图保持可见。十一个折叠披露容纳设置、预算、长代码、提供商特定细节、故障排除和可选深度。

Stage 4 在标题中保留 **Agent Frameworks**，并将 **Workflow Graphs** 放在首位；它并未被重命名为 Graph Engineering。五行可见桥梁区分 Agent Loop、Agent Framework、Workflow Graph、Loop Engineering 和 Production orchestration。契约将框架视为工具箱，将 Workflow Graph 视为用这些工具构建的节点／边／分支／状态地图，将 Production orchestration 视为使路由可观测、可恢复且可安全操作的 Stage 7 工作。Graph Engineering 仍是新兴的替代标签，而非跨供应商标准。契约还拒绝旧暗示，即 Agent 框架需要多个 Agent。四个必读步骤（含五个官方链接）、五个练习条目以及完整的 18 行带评级项目地图保持可见；六个披露容纳设置和次要细节。

`scripts/test_stage04_content.py` 锁定三个本地化 H1、两个阶段中精确可见的循环序列、五行桥梁、新旧框架标题锚点、Agent 框架边界、必读 URL、21／18 资源计数与评级、mdBook 摘要标签，以及直接受影响的示例 README 中的本地化 Stage 3／4 返回标签。`scripts/test_agent_engineering_route.py` 锁定 Stage 3 → Stage 4 → Stage 7 术语路线。`scripts/test_site_route_coherence.py` 还锁定 README、index、PROGRESS、Stage 2 出口、示例总览、全部六个 Stage 3 示例文件夹、Stage 5 工具调用导师和模式设计速查表中的相同本地化标题；它要求 README 区分学习顺序与重叠的 Prompt／Context／Harness／Loop／Graph 职责，并扫描非历史 Markdown 中的旧完整标题字符串。`scripts/check-reader-ux.py` 要求恰好 `11／6` 个折叠披露、零个默认展开披露、可见资源最低数量以及本地化章节顺序。这些标题更改不改变可执行行为、文件名或旧锚点。

### Stage 5 — 已覆盖读者路径；元示例加固待定

Stage 5（`stages/05-claude-code-ecosystem.md`）有五个累积练习和八个参考章节（5.1–5.8）。它保持每个练习结果、首个可复制行动、完整必读顺序以及全部 35 个带评级学习资源可见。十四个披露容纳设置、语法、可选深度和故障排除。

| 领域 | 当前证据 |
|---|---|
| 5.1 `CLAUDE.md` | 阶段页面中可复制的最小规则卡和手动成功检查 |
| 5.2 MCP | 受限目录练习和明确的路径内外成功条件 |
| 5.3 Skills | 可复制的 Skill 以及 [`examples/stage-5/tool-calling-tutor/`](../examples/stage-5/tool-calling-tutor/)；该示例接受其自己的 05B 加固层 |
| Hooks | 可复制的仅观察用 `PreToolUse` 记录器、合成事件冒烟测试、`/hooks` 落点检查，以及无提示词/无秘密日志边界 |
| 5.5 Subagents | 只读审查练习，具有隔离输出和可见成功条件 |
| 5.6–5.8 | 当前 Dynamic workflows／Worktree／Agent-loop／Agent SDK 参考路径；可选深度保持折叠 |

`scripts/test_stage05_content.py` 永久性地用合成的 `PreToolUse` 事件执行 Hook 记录器，断言只写入时间戳／事件／工具元数据，将三个语言区域的代码块锁定在一起，并编译当前 Python Agent SDK 的 `AssistantMessage.content`／`TextBlock` 示例。它还要求完整阅读和项目章节保留在 `<details>` 之外，锁定三个不同的 `1672×941` 5.1–5.7 关系图、它们在 5.1 之前的可见位置、语言区域正确的引用，以及官方 `modelcontextprotocol/servers` 仓库的首次提及链接。图示将上下文、行动、事件检查、上下文隔离、文件树隔离和打包区分为不同角色；它们不会把 Worktree 变成完整沙箱、把 Plugin 变成运行时步骤，或把 Plugin 打包变成与 Worktree 的连接。这些检查不调用实时模型，也不声称实时输出质量。

05B 层验证 `tool-calling-tutor` 的 frontmatter、已安装和仓库相对链接、翻译、评估契约、模型／SDK 措辞以及离线行为。它与 05A 保持分离，以便读者重写和可执行示例迁移可以独立审查和回滚。

### Stage 6 — 读者路径和可执行加固在独立层中覆盖

Stage 6（`stages/06-memory-rag.md`）现在保持七个核心术语、四篇必读内容、五个累积练习结果、首个可复制 PowerShell 行动、一个 RAG + Memory 迷你项目、18 行带评级资源表和 Stage 7 检查可见。时间、设置、高级 RAG 模式、记忆分类法、分块、反思和评估深度默认保持折叠。

`scripts/test_stage06_content.py` 将三个语言区域锁定到相同的新鲜度标记、概念、五个练习标题、109 个旧标题别名、四个可见必读 URL、18 个可见资源 URL 和评级、五个无障碍行组（`4／5／4／3／2`）、不同的 `1672×941` 本地化图像、当前项目所有者/状态、练习 5 中诚实的临时存储边界，以及不存在陈旧或混合语言文本。`scripts/check-reader-ux.py` 排除空兼容锚点，因为它们不渲染任何读者可见文本，以 `7,482／11,546／7,530` 个非空白字符衡量首屏路径，每个语言区域仅允许 50 个字符的增长，并阻止任何将四篇必读内容或 18 个带评级资源隐藏在披露中的尝试。

`scripts/test_stage06_rag_pipeline.py` 单独锁定详细的折叠披露图：三个不同的高分辨率语言区域图像、精确的语言区域引用、双泳道措辞、可选步骤语言、与向量数据库无关的检索、2 步／Agentic／Hybrid RAG 区分、当前 Qdrant／Weaviate URL，以及 Microsoft GraphRAG 的维护模式注意事项。图示的箭头几何和本地化字形仍需视觉检查；提示日志记录了更正后的检索落点和简体中文清理。

`scripts/test_stage06_examples.py` 在其独立加固层之后锁定五个示例文件夹：模型驱动的文件夹保留 Ollama／Anthropic 路径，Chroma 集合彼此隔离，`overlap >= chunk_size` 被拒绝，长期记忆使用磁盘持久化，并且教学测试针对行为离线运行，而不是针对实时模型质量。跨进程检查证明保存的记忆在全新的 Python 进程中仍然存在。实时端到端答案质量仍未验证，不得从这些离线检查中推断。

### Stage 7 — 读者路径和可执行加固在独立堆叠层中覆盖

同步的 Stage 7 标题是 **Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable**（及其本地化对应标题）。它是学习地图中生产职责的总括术语，并不声称每个供应商都使用某个正式标准名称。十九个术语保持在一个分组表格中可见，并遵循教学顺序：Agent Harness、Agent Loop、Workflow Graph、Orchestration、Multi-Agent、Handoff、Evaluation／Eval、Outcome、Trajectory、Grader、Evaluation Harness、Trace、Observability、Guardrail、Human Approval、Checkpoint、Resume、Recovery 和 Idempotency。

Stage 7（`stages/07-multi-agent-production.md`）保持单 Agent／多 Agent 决策、一个可见的 `6／7／6` 分组表格中的 19 个加粗核心术语、六篇必读内容、一个可见的 Harness／Loop／Graph／Eval 关系图、八部分 Harness 检查清单、各自分离的 Harness、Loop、Graph、Eval、Observability 和 Approval／Recovery 章节、OpenRouter／Pi／OpenCode／Orca／QM 角色分工、按 Eval → Observability → Approval／Recovery → Deploy 顺序的四个核心练习、两个可见的高级选项入口、带收据的研究助手迷你项目、基准阅读纪律、21 行带评级资源地图以及自检可见。它全程使用一个三源研究助手故事，区分程序循环、Agent Loop 和 Loop Engineering，并说明 Eval 可以影响 Loop、Graph 和 Harness，而不会变成仅一个 Graph 节点，也不会使 `Harness + Eval` 等于一个 Loop。七个折叠披露容纳设置、延伸阅读、恢复／成本细节、Graph／多 Agent 深度、完整练习步骤和基准链接。必读内容、项目、带评级资源、核心术语和完成检查保持可见。

`scripts/test_stage07_content.py` 将三个语言区域锁定到同一个无障碍 `6／7／6` 表格中的相同 19 个生产术语，包括 Grader 位于 Evaluation Harness 之前，并且没有重复的加粗项目符号术语表；它还锁定完整 Eval Case 字段、Outcome → Eval Case → Eval Suite → Reviewed Eval Set → Golden／Reference 的标签顺序、三个 Loop 范围、四个 Harness／Loop／Graph／Eval 职责、六个可见必读 URL、21 个资源 URL、四个无障碍资源行组（`4／6／6／5`）、21 个编辑评级、七个折叠披露、六个真实示例目录、四个有序核心命令、两个不含主线命令的可选入口、匹配的 Docker 入口句、安静的 `2026-09-13 UTC` 验证日期、当前规范项目所有者，以及不存在冻结的 SOTA 分数、陈旧重定向、GitHub 星标数、旧的“project teaching term”标签或空引用伪影。它验证关系图和 Eval Case 三元组中的六张不同的 `1672×941` 本地化 PNG；内置生成器不暴露可选择的模型 ID，因此来源记录不声称精确引擎。英文图示和散文不得包含未翻译的 CJK。

`scripts/test_agent_engineering_route.py` 将 Stage 3 锁定为 Agent Loop 入口，将 Stage 4 锁定为 Workflow Graph／Agent Framework 入口，将 Stage 7 锁定为整合 Harness、Loop、Graph 和 Eval 的 Agent Production Engineering 章节。它还锁定术语表边界：Loop Engineering 可以发生在一次长运行中或跨会话进行，Graph 指执行／工作流图而不是 GraphRAG，并且职责名称没有被歪曲为某个正式跨供应商标准。术语表必须将课程顺序与重叠职责分开，并且不得退回到旧的仅 Harness 或仅 Loop／Graph 的 Stage 7 标签。

`scripts/check-reader-ux.py` 用狭窄的实测上限棘轮约束每个语言区域的可见主线，要求至少六个可见必读链接加上 21 个可见资源链接和评级，并锁定全部 19 个核心术语定义位于核心练习 1 之前。`scripts/check-image-locale.py` 确保英文和简体中文页面使用它们各自的明亮图像变体。本地化关系图将 Harness 显示为工作环境，将 Loop 显示为重复并检查的节奏，将 Graph 显示为分支路线，将 Eval 显示为使用 Grader 跨越系统检查 Outcome 和 Trajectory，而不暗示产品生成顺序。本地化 Eval Case 图将输入显示为完整用例中的一个字段，而不是整个 Golden／Reference Set。

示例加固层让六个文件夹保持独立，并使用 `scripts/test_stage07_examples.py`。它锁定 18 个三语 README、每个模型驱动文件夹通往章节级材料的带评级 `hello-agents` 路由、五个当前主版本 requirements 文件、`qwen3.5:4b`、固定的 `claude-haiku-4-5-20251001` ID、PowerShell 优先的隔离设置、折叠披露、有序 URL／价格一致性，以及不存在旧的固定成本／延迟／缓存声明。第六个文件夹是不使用模型的安全执行练习，带有检查点、审批、账本对账、恢复和故障关闭测试。共享示例指南和三份设置指南分别保留用于 Stage 3–6 函数调用练习的 `qwen2.5:3b`／`llama3.2:3b` 和用于 Stage 7 生产机制的 `qwen3.5:4b`，因此“Stage 3+”无法静默选择两个默认值，也无法在示例文件夹之外保留 `$0/run` 措辞。

全部 11 个直接可执行的离线入口点在干净的 `python:3.11-slim` 容器中通过，使用解析得到的当前软件包。它们的行为测试覆盖空输出和纯空白输出拒绝、精确的 Debate／Eval Judge 契约、不保留含秘密原始消息的净化异常类别、提供商使用量记录、刻意高于 Haiku 4.5 的 4,096 token 最低值的缓存演示、检查点／账本不一致、记录副作用之后的延迟拒绝、FastAPI 输入边界、秘密标记日志回归，以及 200／422／429／502／503 行为。Debate 角色分离是一种示例形态，不是更多智能体减少偏见或提高正确性的证据。部署镜像还从零构建，以 UID `10001`（`appuser`）运行，在只读挂载、临时 `/tmp` 和仅回环主机端口下返回 `{"status":"ok"}`。这些检查不调用实时模型，不证明输出质量，也不把容器变成沙箱。

### Stage 7.5 — 已覆盖渐进式阅读地图；没有示例层

Stage 7.5 现在假定读者已具备 Stage 7 基础，而不是重新教授它们。其可见路径保持一个 Stage 7 返回、一个 `2／2` 分组核心术语表中的四个加粗高级概念、四条简短边界说明、一个五模式证据选择器、一份可直接复制的最小决策记录、一个可见的 Model–Harness Fit keep／simplify／remove 决策、五篇优先阅读、完整的 24 条带评级资源表以及简短完成检查。四个折叠披露容纳 Bitter Lesson／人类分工、Dynamic Workflows 细节、失败案例和基准纪律。

`scripts/test_stage075_content.py` 将三个语言区域锁定到一个可见核心术语表中的四个特色概念，包含两个真正的 `rowspan="2"` 组、相同的本地化表头和旧标题锚点，以及按相同顺序排列的五个可选模式。它要求第一张决策图只出现在全部九个术语解释完毕之后，保留可见的基于证据的 Model–Harness Fit 表、24 个可见资源 URL/评级对、五个资源行组（`5／5／5／5／4`）、一个匹配的新鲜度标记、四个折叠披露以及旧的 Dynamic Workflows 锚点。嵌套深度回归要求资源标题、表格、每个 URL 和文档末尾保留在 `<details>` 之外。它还拒绝旧的 Replit/Voyager 年份、固定的上下文/代码大小/吞吐量声明、空引用伪影、未翻译的英文片段，以及 AutoGen、Microsoft Agent Framework、Sandbox Agents 和 Dynamic Workflows 的当前状态漂移。

六张不同的语言区域 PNG 覆盖四个并行高级选项以及 keep／simplify／remove Model–Harness Fit 决策。测试要求六个不同哈希、`1672×941` 尺寸和精确的语言区域引用；`scripts/check-image-locale.py` 提供全仓库镜像检查。`scripts/check-reader-ux.py` 棘轮约束渐进主线，保持全部四个概念在决策记录之前定义，并把可见资源表计入阅读预算而不是将其隐藏。Stage 7.5 是阅读地图，因此刻意没有可运行示例加固层。

### Stage 8 — 已覆盖接口选择与安全地图

Stage 8 保持八个加粗核心术语、四个并行接口选择、四项安全检查、
两个可立即复制的最初行动、全部四个练习标题和结果、五个精选条目、完整的
22 条带评级资源表以及简短自检可见。九个折叠披露容纳当前 Computer
Use 契约、OSWorld 基准纪律、Browser Use 信
号、Sandbox 术语、Track A／B 深度、安全案例和未来接口
。四张选择卡是按任务需要选择的替代方案；测试拒绝把它们变成阶梯的措辞。

`scripts/test_stage08_content.py` 将三个语言区域锁定
到相同的八个术语、九个折叠披露、22 个可见资源 URL/评级对、带范围的内容检查日
期、Cortex 类型化 MCP 描述和 gRPC 仅模式限制、五个无障碍行组（
`5／6／4／5／2`）、一个匹配的新鲜度标记、全部旧 H2／H3 锚点、安全的
`example.com` 练习、当前工具和许可证事实，以及完全相同的官方来源顺序。它拒绝旧
的 Computer Use 预览契约、不受支持的模型排名、易变的 GitHub 星
标、固定的代码行/启动声明、笼统的 Gemini 可用性、OmniParser
Apache 声明、不安全的凭证任务以及空引用伪影。测试还执行可复制的策略示例：只有针
对精确白名单主机的显式低影响 HTTPS 操作才能通过；混合大小写的高影响操作会询问
，而未知操作、userinfo、非 HTTPS 方案以及外观相似的主机均故障关闭。资
源检查要求 Cloudflare Sandbox SDK 在 v1.0 之前继续标记
为 Beta 且 API 可能变化，以免实时仓库被误认为稳定产品。嵌套深度回归要求资
源标题、检查日期、表格、每个 URL 和文档末尾保留在 `<details>` 之外。

六张特定语言区域的 PNG 覆盖接口选择和四项安全检查。测试要求可读尺寸、六
个不同哈希和精确的语言区域引用；`scripts/check-image-locale.py`
提供全仓库镜像检查。`scripts/check-reader-ux.py`
将渐进主线（包括可见资源表）锁定在 `8,931／12,471／9,016`
个非空白字符，每个语言区域仅允许 50 个字符的余量，并要
求全部八个核心术语位于练习 1 之前。新鲜度门禁单独执行 Computer Use
、Browser Use、沙箱、可用性、基准和安全方面的 90 天事实包。

### 角色路径 — 渐进入口、当前身份与安全的首个任务

全部五个已登记角色路径在可选细节之前保持下一个安全行动可见。Researcher 路
径以八个证据术语和公开论文引用检查开始。Developer 路径以八个编码安全术
语和一个可复制的
`read-only plan → small change → diff → test → human approval → rollback`
练习开始，该练习明确不授予 push、merge 和 deploy 权限。Teacher
路径以八个教学术语、五条安全规则和一个虚构的课程审查任务开始。Knowledge
worker 路径以九个术语和一个虚构的会议到行动表开始。Everyday
user 路径以九个术语和一份将复制的事实与仍需确认的细节分开的虚构草稿开始。

当前结构契约是：

| 路径 | 核心术语 | 折叠披露 | 带评级资源 | 无障碍行组 |
|---|---:|---:|---:|---|
| Researcher | 8 | 3 | 15 | `3／4／5／2／1` |
| Developer | 8 | 3 | 14 | `4／6／2／2` |
| Teacher | 8 | 5 | 12 | `3／3／3／3` |
| Knowledge worker | 9 | 3 | 15 | `4／4／2／3／2` |
| Everyday user | 9 | 3 | 15 | `4／4／4／2／1` |

`scripts/test_role_paths.py` 在结构上比较五个角色路
径和三个语言区域，而不是按关键词计数。它锁定每个资源行的身份、表面、状态、许可证
或服务类型、安全限制、URL 和评级；上表中的五种行组形态和披露数量；新鲜度标
记；复制块步骤；以及语义旧锚点落点。变异测试证明一行不能借用其上一行的表面或安
全事实。它还拒绝易变的 GitHub 星标、维护者自我推广、固定行数安全规则、
当前使用已归档的 `open_deep_research` 或 Roo Code
，以及不含 Gemini Notebook 的旧 NotebookLM 名称。
Developer 检查将核心身份与多值表面分开：Cursor、Cline 和
Continue 即使暴露 IDE、CLI、云、SDK 或 CI 表面，也仍是编码智
能体产品；OpenRouter 仍是路由器，Ollama 仍是本地模型运行时。

Everyday user 契约移除了旧的分层升级阶梯，并锁定四个基于任务的入
口：Chat surface、App／Connector、CLI Agent
和 Local LLM／Runtime。它要求在一个虚构可复制练习之前有九个
加粗术语、六篇可见官方必读内容、三个折叠披露，以及一个包含 `4／4／4／2／1`
无障碍行组的 15 行带评级资源表。它拒绝易变星标和设置时间、不受支持
的产品排名、陈旧的提示词链接、高风险的医疗／法律／金融入门工作流，以及笼统的
本地隐私声明。Ollama 云模型和 LM Studio 云功能必须与本地执行
保持区别；写操作和 CLI 变更保留 Approval Gate 和人工确认。

该门禁覆盖 `scripts/reader-ux-pages.yml` 中登记
的 researcher、developer、teacher、
knowledge-worker 和 everyday-user 页面，横跨全部三个语言区域。
软件包和仓库标识保留其已发布名称。Cookbook、术语表、README 以及
其他全站表面有单独的契约和发布层；通过角色路径门禁并不声称这些表面已经迁移。

### 公共资源入口与 MCP／Skills 目录

`scripts/test_public_entry_resources.py` 覆盖全部三个语
言区域中的 `RESOURCES`、资源索引和 MCP／Skills 目录。它保持任务选择、核
心定义、安全起点和精选资源可见；要求全部 16 个精选链接和评级保留在折叠披露之外，并验证无障
碍的 `4／3／4／4／1` 行组；要求当前 Notion、Google Workspace、
GitHub、Atlassian、Linear、Slack、Canva、MCP Registry
、reference-server 和 Anthropic Skills 入口点；并拒绝已被
替换的 Linear 和 Slack 社区默认值。每种语言区域的事实矩阵锁定 Developer
Preview、专用产品服务器、OAuth 2.0／2.1、最小权限 token、Streamable
HTTP、只读选项、已登录用户权限和人工审批，而不是仅检查 URL 和评级。资源索
引在全部三个语言区域中镜像规范、官方来源、未知值、评级和下一步规则。Gemini Notebook
是显示名称，除非 NotebookLM 是某个精确软件包、URL 或历史标识符的一部分。

目录契约要求 17 个可见类别落点、17 个折叠披露、零个默认展开披露，
以及跨所有语言区域匹配的条目录 URL／编辑评级顺序。它拒绝易变的
GitHub 星标、宣传性的目录总数、流行度排名、固定的集成或上下文数量
、陈旧的最后提交声明、免费计划承诺以及永久的模型任务分配。针对性的语义
断言在每个语言区域保持最小权限、来源版本检查、有界委托、财务免责声明和
新鲜度警告的人工审查。`scripts/check-catalog-counts.py`
可以报告机器计数，但阻止面向读者的总数和按类别计数
标签。其全仓库扫描还拒绝当前 README、站点卡片、外联文案和仓库契约
中的 `NN+` 以及近似项目／资源／集成总数、精确用例类别计数和陈旧
的 Stage 7／8 路由声明。外联还拒绝缓存星标、stargazers
、分叉、克隆数、浏览、访客以及其他流量快照，使用的是与文件级回归相同
的共享门禁函数；更新日志历史、实施计划和测试夹具仍是证据而非当前宣传。

仓库健康是单独的事实层。`Required / pr-gate` 检
查 PR 上的更改行，而 `content-health.yml`
对所有唯一 GitHub 仓库执行计划性全量扫描。它记录规范所有者、
重定向、归档／禁用状态、许可证元数据、发布和推送信号。硬矛盾可以阻
塞；缺失发布元数据或较旧活动仍是人工审查警告，绝不会自动删除条目。
普通 URL 检查器继续覆盖非 GitHub 文档和托管服务链接。

### 设置指南 — 选择一个入口并完成一个结果

`resources/setup-guide*` 保持五个并行入口选择、七个加粗
核心术语、五个带评级必读起点、A–E 标题、首个行动、安全规则、完成检查以及语言
区域正确的下一步路由可见。七个折叠披露容纳时间和前置条件、完整产品目录、
Provider 替代方案、平台特定安装回退、故障排除、`CLAUDE.md` 和完
整 Skill 示例。三张 HTML 表格使用无障碍行组 `4／4／5／7`、
`2／1／1／1` 和 `7／1`；即使完整目录是次要内容，必读内容仍保持可见。

`scripts/test_setup_guide_content.py` 锁定精确的新鲜度标记、外部
URL 顺序、原生 Claude Code 安装器、Python 3.12／`uv`、
`claude-sonnet-5-5`、可复制的秘密设置、真实行组、编辑评级和 README 路由。它拒绝旧的 Node
18／npm 优先路径、固定的设置时间、冻结的价格、促销积分、陈旧的桌面端可用性、易变的 GitHub
星标以及空引用伪影。读者用户体验、严格锚点、镜像／语言区域检查、新鲜度以及三语站点构建在它旁边运行。

### 资源中心索引 — 已覆盖任务优先导航

`resources/README*` 是路由器，而不是另一个冗长目录。其
可见路径现在询问学习者卡在哪里、用加粗平实的语言定义五种资源类型、展示全
部 11 个受维护的参考文件、指回 Stage 0／Track A1／
Stage 3，并以 30 秒检查结束。完整参考表保持可见，因为它是该页面
的导航。只有关于为何文件保持分离的说明以及维护者规则位于两个折叠披露中。

`scripts/test_resource_index_content.py`
锁定 11 个文件清单、任务路由链接、五个核心标签、五个无障碍行组（
`4／2／2／2／1`）、两个折叠披露、三个语言区域的文件覆盖，以及不存在陈旧的近
似行数、前七文件声明和旧 NotebookLM 产品名称。
`scripts/check-reader-ux.py` 登记这个页面组，保持全部五个定义位于可
见表格之前，并将每个语言区域棘轮约束到其实测主线加上仅 50 个非空白字符。

### 课程地图 — 先学习，后证书

`resources/courses*` 保持五个加粗凭证术语、一个任务优先选择器、13 门带评级课程、一张可复制的五行工作
证据卡，以及通往 Stage 3／4／7 的可见返回链接。两个披露仅容纳证书注意事项和维护者规则。主表使用四个无障碍行组（
`3／6／2／2`）；每门课程行有一个主 URL，而 Datawhale 配套内容留在表格之外，以便类别和评级语义保持无歧义。

`scripts/test_courses_content.py` 锁定 13 个
URL／评级对、完整的 24 链接顺序、精确的新鲜度标记、折叠披露数量、作品集卡片
、语言区域正确的阶段链接，以及当前事实，例如 Hugging Face 的 80%
Unit 1 门槛、Microsoft／Datawhale 的无证书状态、
DeepLearning.AI Pro 边界、Claude 测验徽章以及 Alibaba
身份条件。它拒绝旧的分层标签、Skilljar 入口、Edureka／Huawei
行、冻结价格、易变星标、空引用伪影和通用验证日期填充。新鲜度配置单独将课程
可用性、成本、证书、评估和仓库状态列入 90 天审查周期。临时的 W&B 移除保留
了访问资格条件，而不声称永久停用；失效 URL 不会出现在选择器、表格和事实包中。

### 术语表 — 可见定义与稳定事实

`scripts/test_glossary_content.py` 保持全部 71 个术语标题
及其最短定义可见，包括旧 Subagent 深链接目标。它锁定一个 12 术语快速地图、
Provider API／Router／Model Runtime／Coding Agent or
Harness／Agent Framework 之间的五方区分、恰好两个折叠的维护者披露，以及无
障碍术语行组 `2／17／9／5／4`。三个语言区域必须使用相同的外部 URL 和新鲜度标记。

术语表拒绝固定 token 换算、冻结的前沿模型名册、陈旧的 A2A 组织数量
、固定的 Claude Hook 事件数，以及声称 Context
Engineering 取代 Prompt Engineering 的替代阶梯。易变的价
格、模型上下文、可用性和协议状态会路由到受新鲜度门禁约束的章节或第一方来源，
而不是被复制到永恒定义中。`scripts/check-reader-ux.py`
、严格锚点、镜像检查、语言区域链接检查和新鲜度门禁在专用内容测试旁边运行。

### 全站点学习者路线一致性

`scripts/test_site_route_coherence.py` 在重绘图示之前将文本
导航视为事实来源。它将 Track A 锁定为 `A1 → A2 → Stage 5 → A3 → Stage 8`
，要求 A2 移交到 Stage 5，要求 Stage 5 将 Track
A 分流到 A3、将 Track B 分流到 Stage 6，并要求 A3 将 Stage 5
的 Track A 核心列为前置条件。它还保持 Stage 8 被推荐给 Track A，而不使
其成为 Capstone 入口要求，并拒绝任何语言区域中已完成或陈旧的 ROADMAP 缺口声明。

## v2 路径（推迟）

项目范围的学习者工作流是：先运行提供的 starter，恰好改动一个小地方，重新运行现有测试命令，如果测试失败就撤销或修复那一处改动。面向学习者的练习 README 不得指示重命名文件或重写整个解答。将当前可运行的 starter 和测试文件保留为受维护示例。

## 历史：未验证分支上曾有什么

在验证之前，Stage 4 + 6 + 7 的提交位于分支 `t3-stage-4-6-7-unverified`（原因：编写时框架依赖尚未 pip 安装，存在 API 漂移风险）。在 2026-05-13 实际验证后：

```
50c3bf8 fix(examples): 6 bugs found while verifying Stage 4/6/7 tests
9f60759 Stage 7 練習 5 (FastAPI deploy)
1a8ba16 Stage 7 練習 4 (streaming + caching)
128ca7a Stage 7 練習 3 (observability)
8119de0 Stage 7 練習 2 (eval)
5ff3ce3 Stage 7 練習 1 (multi-agent debate)
8150881 Stage 6 練習 5 (long-term memory)
7633874 Stage 6 練習 4 (full RAG pipeline)
7a8af9b Stage 6 練習 3 (chunking comparison)
b83a5e5 Stage 6 練習 2 (vector DB)
7d2c1b7 Stage 6 練習 1 (embeddings)
ab6d358 Stage 4 練習 5 (Pydantic AI)
6316d83 Stage 4 練習 4 (Smolagents CodeAct)
ea9c14a Stage 4 練習 3 (LangGraph branching)
dbe7c91 Stage 4 練習 2 (CrewAI multi-agent)
8051861 Stage 4 練習 1 (LangGraph + CrewAI)
```

全部通过 [`cdb0ae3`](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commit/cdb0ae3) 合并进 `main`。合并后已从 origin 删除分支。


### Haiku 5.5 当前指引（2026-10-08）

`scripts/test_haiku55_content.py` 锁定三语当前模
型行、10 月 7 日发布与 10 月 8 日验证、固定 ID、1M/128K 限
制、两个提示词长度价格档位、Sonnet cache-read 更正以及未改动的
完整表格验证日期。它使用 thinking 优先的 mock 内容执行 Stage
1 首次调用片段，并检查请求设置、文本选择、100,000/100,001
token 定价边界，以及仅费率的跨模型成本标签。不进行付费 API 调用，也不声
称实时质量。`scripts/test_haiku_compatibility_notes.py`
检查九个共享 examples/Stage 2/3 通知以及现
有的可运行模型默认值。较旧的 Haiku 4.5 示例仍是兼容性基线；后续迁移需
要框架、token 预算、签名 thinking 重放、仅追加对话和拒绝处理测试。

### Stage 1 — Ollama Path A 响应守卫（issue #314, 2026-10-12）

`scripts/test_stage01_ollama_path.py` 在所有三个语言区域页面中使用假的 OpenAI 兼容客户端执行练习 1 和练习 2。它检查每个请求都设置 `reasoning_effort="none"`，并且只有 `finish_reason="stop"` 且内容非空白时才能在记录输出 token 样本之前通过。模拟的 `length`、空内容和纯空白响应必须故障关闭。该测试不进行任何 Ollama 或付费 API 调用，也不确立超出所报告的 `gemma4:e4b` + Ollama 0.34.2 设置之外的兼容性。

`scripts/reader-ux-pages.yml` 中的 Stage 1 可见字符上限按测得的开放代码增量（zh-TW/en/zh-Hans：212/169/208）增加。该计数器是源级阅读代理指标，不是渲染页面测量值。
