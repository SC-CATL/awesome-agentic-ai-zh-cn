# 工具全景与可运行示例新鲜度计划

## 目标

让可运行示例索引与 Agent 工具参考易于进入，同时不把易变的产品事实变成永久定义。保持精确术语、必读内容、精选项目与编辑评级可见。

## 读者契约

- 可见路径在使用每个重要术语之前先对其下定义。
- 必读内容、阶段索引、精选项目与完整评级保持在 `<details>` 之外。
- 时间、环境变体、预算算术、故障排查与贡献机制可以折叠。
- 分组资源表格使用真正的 `<tbody>` 行组与 `rowspan`；不得有空白分类单元格或重复的分类标签。
- OpenCode 与 Pi 是 Coding Agents/Harnesses，OpenRouter 是 Router，Ollama 是 Local Runtime。一个产品可以暴露多个 Surface，并运行在不止一个 Deployment location 中，因此这些是坐标轴，而非五个互斥的“Agent 类型”。

## 当前事实包（2026-08-30 UTC 核验）

- OpenCode：<https://opencode.ai/docs/>、
  <https://opencode.ai/docs/providers/>、<https://opencode.ai/docs/rules> 与
  <https://opencode.ai/docs/skills/>。
- Pi：<https://pi.dev/docs/latest/security> 与
  <https://github.com/earendil-works/pi>。
- OpenRouter：<https://openrouter.ai/docs/faq>。
- Ollama 模型标签：<https://ollama.com/library/gemma4:e4b>、
  <https://ollama.com/library/qwen2.5:3b> 与
  <https://ollama.com/library/qwen3.5:4b>。
- Hermes Agent：<https://github.com/NousResearch/hermes-agent>。
- goose：<https://github.com/aaif-goose/goose>。
- Aider：<https://aider.chat/docs/git.html>。

GitHub 仓库状态与许可证已于同一 UTC 日期通过 GitHub API 检查。不要冻结 GitHub 星标、提供商数量、特定账户价格、硬件上限，或一概而论的“零暴露”声明。

## 交付形态

1. 规范化当前的 OpenCode 命名、文档、规则回退与 Skill 路径。
2. 围绕“选一个示例 → 模拟测试 → 本地实时调用 → 可选的云端对比”，使用实际的文件夹清单重写示例索引。
3. 围绕 Identity、Surface 与 Deployment 坐标轴重写 Agent 范式；将 Subagent 作为独立概念保留。
4. 添加新鲜度标记、官方来源包、三语读者体验对齐、可见性断言与过时模式回归测试。
5. 运行真实的仓库命令。`check-2026-freshness.py` 默认即严格模式，没有 `--strict` 参数；当前代码树中不存在 `scripts/test_track_a_content.py`。
6. 暂存明确路径，针对稳定指纹获得独立审查，然后在 PR #204 之上发布一个新的草稿 PR。未经用户明确批准，不要合并或删除活跃的叠加分支。
