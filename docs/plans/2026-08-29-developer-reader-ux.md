# Developer 路径读者体验实现计划

> **致 Codex：** 使用 `bounded-agent-harness`、官方产品文档、GitHub API 证据、委派式语言镜像，以及 `verification-before-completion`。将本工作叠加在 PR #176 上。未经用户批准，不要合并、更改目标分支、删除分支或清理 worktree。

**目标：** 让三语的开发者扩展内容易于上手，既不隐藏必读内容，也不隐藏精选项目，同时保留每一项重要技术差异与当前工具状态。

**架构：** 保留三个文件名与所有历史锚点。可见路径变为：目的 → 四个目标 → 八个分组核心术语 → 工具身份图 → 一个可复制、可逆的变更练习 → 五个入口 → 必读内容 → 十四个评级资源 → 完成。只有设置/成本、进阶工作流与故障排查保留在折叠 details 中。

**证据日期：** GitHub API UTC `2026-08-29`。

---

## 任务 1：冻结事实与可见学习路径

**文件：**

- 检查：`branches/for-developer.md`
- 检查：`branches/for-developer.en.md`
- 检查：`branches/for-developer.md`
- 修改：`docs/plans/2026-08-29-developer-reader-ux.md`

保持以下章节可见且有序：

1. `📌` 该路径解决什么问题。
2. `🎯` 四个学习目标。
3. `🧩` 八个分组核心术语。
4. OpenCode / Pi / OpenRouter / Ollama 身份图。
5. `🛠` 一个可复制、可逆的变更练习。
6. `📚` 五个入口选项。
7. `📖` 六篇必读内容。
8. `⭐` 完整的十四资源表格。
9. `✅` 完成与下一步停靠点。

八个分组术语为：

- **IDE／Surface**
- **Coding Agent／Harness**
- **Provider／Router**
- **Model／Runtime**
- **Sandbox**
- **Approval**
- **Diff／Rollback**
- **Eval／Observability**

将相关词汇归为一组并不意味着它们是同义词。每个定义必须先说明区别，然后该术语才能在练习或表格中被使用。

## 任务 2：核验当前官方来源与项目状态

优先使用官方产品文档，并使用 GitHub API 获取仓库状态、许可证、默认分支与最近推送。不要将 GitHub 星标作为证据或页面内容。

需要的当前来源：

- Claude Code 概览、权限与沙箱。
- OpenAI Codex CLI，以及 agent 审批与沙箱文档。
- GitHub Copilot 云端 agent 与 IDE agent 模式的对比。
- OpenCode 文档与仓库。
- Pi 文档与安全边界：没有内置权限沙箱。
- OpenRouter 提供商路由与 Ollama 本地运行时文档。
- Continue 的官方 README/状态，以及 Roo Code 的 GitHub 归档状态。

精选表格有十四行与四个真正的 HTML 行组：

1. 官方/商业 coding agents `[4]`：Claude Code、OpenAI Codex、GitHub Copilot、Cursor。
2. 开源 coding agents/harnesses `[6]`：OpenCode、Pi、Aider、Goose、Cline、OpenHands。
3. 工作流支持 `[2]`：Superpowers、Repomix。
4. 维护/历史 `[2]`：Continue、Roo Code。

按此顺序使用评级 `[5,5,5,5,5,4,5,4,5,4,4,5,4,3]`。Continue 对学习仍有价值，但必须标注为不再积极维护/只读，最终版本为 2.0.0。Roo Code 必须标注为已于 2026-05-15 归档，且不推荐作为新项目的默认选择。

## 任务 3：在改写之前编写回归契约

**文件：**

- 修改：`scripts/reader-ux-pages.yml`
- 修改：`scripts/test_role_paths.py`

对三种语言均断言：

- 保持 `📌 → 🎯 → 🧩 → 🛠 → 📚 → 📖 → ⭐ → ✅` 可见且有序；
- 恰好包含三个折叠的 `<details>`，且不带 `open` 属性；
- 保留六个必读 URL，以及全部十四个资源 URL/评级对可见；
- 使用四个行组，`rowspan` 值为 `[4,6,2,2]`；
- 在练习之前定义 **IDE／Surface** 与 **Coding Agent／Harness**；
- 将 OpenCode、Pi、OpenRouter 与 Ollama 保留为四种不同的身份；
- 保留每一个历史锚点；
- 拒绝“Continue 活跃”或“Roo Code 仍在维护”这类过时声明；
- 拒绝任何让 agent 在未经明确人工授权的情况下推送、合并、部署、暴露密钥或清空大范围 worktree 的指令。

在改写内容之前运行这些专项测试，并记录预期的失败。

## 任务 4：改写繁体中文规范页面

**文件：**

- 修改：`branches/for-developer.md`
- 修改：`branches/DESIGN.md`

使用简短、具体的句子，但不删除技术术语。保留现有的安全练习，并明确其顺序：

`只读计划 → 人工批准 → 单文件编辑 → diff → 最小相关测试 → 人工审查 → 如需要则回滚`

该练习保持可复制即用。它不得要求学习者把空白内容复制到单独的文本文件中。它不得授权推送、合并或部署。

仅将以下章节移入折叠 details：

- 时间、环境、成本与密钥边界；
- 进阶团队工作流；
- 常见错误、替代方案与回滚。

## 任务 5：镜像英文与简体中文

**文件：**

- 修改：`branches/for-developer.en.md`
- 修改：`branches/for-developer.md`

将机械性的语言起草委派给 GPT-5.6 Luna。主 agent 必须核对结果，并验证三个页面保持相同的事实、顺序、URL、评级、行组、安全规则与当前项目状态。

## 任务 6：更新治理、变更日志与新鲜度证据

**文件：**

- 修改：`branches/DESIGN.md`
- 修改：`CHANGELOG.md`
- 按需修改：`scripts/repository-freshness-snapshot.json`

在文档中说明：开发者路径的必读内容与精选资源均可见；身份与 Surface 仍是相互独立的维度；已停止维护的工具归入维护/历史分组。

在编辑 CHANGELOG 之前立即使用 GitHub API 的 UTC 日期。仅当最终资源清单改变了受跟踪仓库的覆盖范围时，才刷新仓库快照。

## 任务 7：验证、审查、提交并创建叠加 PR

至少运行：

```powershell
git diff --check
python scripts/build-docs-tree.py
python -m pytest scripts -q
python scripts/check-reader-ux.py
python scripts/check-anchors.py --strict
python scripts/check-mirror-parity.py
python scripts/check-locale-links.py
python scripts/zh-hans-localize.py --check
python scripts/check-hans-chars.py
python scripts/check-image-locale.py --strict
python scripts/check-2026-freshness.py
python scripts/check-repository-freshness.py verify-snapshot
python -m mkdocs build --quiet
```

暂存明确路径，断言冻结的文件数量，并记录暂存指纹。运行一次独立的 `code-reviewer`；任何内容变更都会使其批准作废。

提交信息主题：

```text
content(developers): keep the safe tool map visible
```

针对 `codex/teacher-reader-ux-stack`（PR #176）创建 PR。不要合并或清理叠加层。
