# Project Memory — awesome-agentic-ai-zh-cn

> 适用于任何在本仓库工作的 AI agent（Claude、Codex、Gemini）的长期说明。在改动练习或模型推荐之前，请**先**阅读本文。

本项目是一个简体中文单语衍生项目：所有文档只保留简体中文（`*.md` 无语言后缀），不再维护繁体中文或英文镜像。

## 📍 仓库定位 — 添加任何内容前先阅读

**本仓库的角色**：**学习路线图 + 精选资源 + 简单的示意案例。**

**作为“我们不是什么”的参照**：[`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents) 是权威的章节式深度教程（16 项生产级能力，章节形式）。**我们不与它竞争，而是将读者引导到它那里。**

**贡献时的含义**：

| 决策 | 规则 |
|---|---|
| 新增 Stage 级练习文件夹 | 可以，前提是它提供**一个路线图节点 + 双路径 SDK 演示 + 一句话要点**。70-150 行的 starter 是合适的大小。 |
| 将 starter 扩展到约 150 行以上 | **应予反对**。如果它正逐渐变成章节长度，请改用 📚 提示框指向 hello-agents。 |
| 在 README 中添加第 5 个 `extension` | 收益递减。保持 README 精简（约 200 行以内）；额外的深度放到 📚 提示框中。 |
| 新资源（库 / 论文 / 工具 / 框架） | 只有在它具备清晰的教学作用、当前的文档、经核实的许可证或官方来源，并且在相关章节有足够的实际采用度时才添加。新的第三方 GitHub 仓库在审查时必须至少有 1,000 个 star；官方提供方文档、标准、模型卡和不可替代的权威来源可豁免。精选本身才是核心价值。 |
| 在本仓库内新增章节长度的教程 | **应予反对**。如果该主题值得写成章节长度，正确的做法是：写 1 页摘要 + 简单的示意案例 + 📚 提示框指向权威来源（hello-agents / Anthropic Cookbook / 框架自己的文档）。 |
| 文档语言规则 | 本项目只维护简体中文（`*.md` 无语言后缀），不再保留繁中/英文镜像；同一 PR 内同步更新受影响的简体中文文档。 |

**一句话总结**：**引导到深度内容，而不是重新发明**。每个练习文件夹都包含一条可见的路径，返回其所属 Stage 的资源或合适的更深入材料。

**该模式的现有示例**（核实于 2026-09-13）：

- Stage 3 / 4 / 6 / 7 的示例 README 都包含可见的学习资源和返回 Stage 的路径
- 主 README 在目的说明部分附近陈述了路线图定位
- `tracks/cli/` 有意只保留大纲（CLI 练习是 bash/markdown/配置，不是 Python SDK；不适合双路径框架——这是正确的）

## 规范的 Ollama 模型（已根据用户的 `ollama list` 和官方 Ollama 库核实）

| 模型标签 | 何时使用 | 备注 |
|---|---|---|
| **`gemma4:e4b`** | Stage 1 + 2（普通聊天、prompt engineering） | 有效 4B 参数；官方 Ollama 标签页在 2026-08-30 显示下载量为 9.6 GB。**`e4b` 标签很重要**——不是 `gemma3n:e4b`，不是 `gemma3:4b`，也不是 `gemma4:latest`。 |
| **`gemma4:e2b`** | 较小的 Stage 1+2 备选模型 | 官方 Ollama 标签页在 2026-08-30 显示下载量为 7.2 GB；实际内存需求因运行时和硬件而异，因此不要承诺它能在所有 4 GB 机器上运行。 |
| **`qwen2.5:3b`** | Stage 3–6（工具调用 / agent / ReAct） | 1.9 GB，**可靠的 tool-use 支持**（OpenAI function-calling 格式），当前函数调用练习的默认模型 |
| **`qwen3.5:4b`** | Stage 7（辩论 / 评估 / 可观测性 / 流式 / 部署机制） | 官方 Ollama 标签为 3.4 GB。这些练习不依赖函数调用；这一行不能替代 Stage 3–6 的 tool-use 默认模型。 |
| **`llama3.2:3b`** | `qwen2.5:3b` 的 tool-use 备选模型 | 2.0 GB，能力相近 |
| **`mistral-nemo:12b`** | 更高质量的本地后备模型 | 7.1 GB，质量更接近云端模型 |

**我此前误用过的错误标签**（现已通过 `.ai/.../rename_gemma.py` 在 13 个文件中修正）：

- ❌ `gemma3:4b` — 旧命名，已于 2026-05-12 替换
- ❌ `gemma3n:e4b` — 错误的模型家族，已于 2026-05-12 替换
- ✅ `gemma4:e4b` — 正确（依据用户的 Ollama 安装截图）

如果不确定，请让用户运行 `ollama list` 并核实。

## 规范的 Anthropic 模型

| 模型 | 用例 | 定价（每 1M tokens） |
|---|---|---|
| **`claude-fable-5-2`** | 广泛发布的最高 Claude 层级；1M 上下文、128K 最大输出，长时程 agentic 工作能力更强 | $8 输入 / $40 输出；$0.20 缓存读取；快速模式 $16 输入 / $80 输出 |
| **`claude-mythos-5-2`** | 与 Fable 5.2 相同的模型，访问权限仅限经过审核的网络安全和生命科学用户 | $8 输入 / $40 输出；$0.20 缓存读取；快速模式 $16 输入 / $80 输出 |
| **`claude-haiku-5-5`** | 当前面向限定任务的小模型层级；1M 上下文 / 128K 输出。Stage 1 的练习 1 和 3 使用 5.5；其他练习保留 Haiku 4.5 兼容性默认值，待参数、thinking-block 和 token 预算迁移完成 | prompt ≤100K：$0.10 输入 / $0.50 输出；>100K：$0.50 / $2.50 |
| **`claude-haiku-4-5`** | 现有练习的兼容性基线，并非最新或最便宜的 Haiku | $1 输入 / $5 输出 |
| **`claude-sonnet-5-5`** | 新工作的生产默认模型；在修改现有 tool-calling 示例前，先阅读 [Sonnet 5.5 迁移指南](https://platform.claude.com/docs/en/models/sonnet-5-5/migration-guide) | $2 输入 / $10 输出；$0.10 缓存读取 |
| **`claude-opus-5-5`** | 多数工作负载当前的 Opus 级默认模型；当评估结果仍有不足时使用 Fable 5.2 | $4 输入 / $20 输出；$0.20 缓存读取 |

## 表述框架规则（不得违反）

1. 在文档定位中，**Claude 是规范 / 生产参考**。
2. 出于成本考虑，**Ollama 是练习默认路径**——学习者不应在学习过程中被 API 费用挡住。
3. **每个练习必须同时提供两条路径**：
   - Path A（Ollama，主要且可运行的练习路径）：保持练习标题、结果和第一个操作可见。
     只有当 Path A 是唯一的即时操作且渲染后的正文较短时，才使用 `<details markdown="1" open>`；
     否则将代码和故障排查放在折叠的 `<details markdown="1">` 块中。
   - Path B（Anthropic，`<details markdown="1">`，可选的云端质量对比）
4. **每个练习都必须明确提及预算**——单次运行成本 + 整个 Stage 的总成本。
5. **任何模型推荐列表都必须包含本地 LLM**——绝不要只列出云端选项。

## Exercise 文件约定

- `starter.py` = Ollama / OpenAI 兼容默认实现（Path A）
- `starter_anthropic.py` = Anthropic SDK 版本（Path B）
- `test.py` = 针对 Ollama starter 的基于 mock 的测试（OpenAI-compat 响应结构）
- `test_anthropic.py` = 针对 Anthropic starter 的基于 mock 的测试（content-block 结构）
- `requirements.txt` = 同时固定 `openai` 和 `anthropic`
- `README.md` = 简体中文说明（不再有语言切换器）+ 怎么跑（两条 path）+ 每条 path 的预算 + walkthrough + 常见陷阱
- 每个 starter 末尾都有 `# === 自我验证 ===` 块，其中包含 2 条以上 `assert` 语句
- 每个 Python 文件头部的 Windows-cp950 UTF-8 重新配置：
  ```python
  import sys
  if hasattr(sys.stdout, "reconfigure"):
      sys.stdout.reconfigure(encoding="utf-8", errors="replace")
  ```

## 翻译规则

- 本项目是简体中文单语衍生版：所有文档直接以简体中文撰写，不再维护 zh-TW canonical 与 en/zh-Hans 镜像。
- 不再有需要冻结的繁体中文原文，也不再有需要同步生成的英文或简体中文镜像；直接确保简体中文表述准确、自然、术语一致。
- 机械转换只作为初稿使用。若借助工具做转换，仍需通过锚点、内部链接和术语一致性检查，随后进行人工语义复核。

## Codex 委派规则

- 主 agent 负责范围、架构、治理、最终集成、Git 以及用户沟通。
- 被委派的执行者会获得限定范围的文件所有权、验收命令、交付约定和停止条件。他们不得回退并发进行的工作。
- 独立的审查者阅读最终稳定的暂存 diff。之后的任何修改都会使该审查指纹失效。
- agent 边界不构成提交边界。只暂存明确列出的路径，运行必需的门禁检查，并提交已接受的整体结果。

## 当前课程约定（核实于 2026-09-13）

| 组成部分 | 状态 |
|---|---|
| 公开课程 | Stage 0–8、Stage 7.5、A1–A3、五条角色路径、walkthrough、Capstone、Glossary 以及核心资源页面仅提供简体中文文档。 |
| 读者路径 | 已纳入的页面保持目标、加粗核心术语、必读内容、带评级的项目/资源、练习成果和完成检查可见；安装设置、长代码、备选方案和故障排查可以折叠。 |
| 示例 | 由模型驱动的教学文件夹保留免费/本地 Ollama 路径、可选的 Anthropic 路径、预算说明和离线行为测试，除非该练习有意设计为不使用模型。 |
| Stage 5 | 该章包含五个累积练习以及 5.1–5.8 参考入口；tool-calling tutor 仍是可安装的元示例。 |
| Stage 6 | 读者路径、进阶 RAG/Memory 页面、隔离集合、chunk-overlap 防护、持久记忆和离线行为测试均已具备。不对实时模型输出质量作承诺。 |
| Stage 7 | 主顺序为 Eval → Observability → Approval/Recovery → Deploy；Multi-Agent 保持可选。六个示例文件夹涵盖生产机制。 |
| 自动化检查 | 2026-09-13 时，58 个 `scripts/test_*.py` 模块共收集 1,145 个测试。数量只是特定日期的观测值；CI 和 `pytest --collect-only` 才是当前事实来源。 |
| 合并门禁 | `Required / pr-gate` 是稳定的必需检查。机器门禁变绿不能替代维护者审查。 |
