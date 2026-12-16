# Researcher 路径读者体验现代化实现计划

**目标：** 让研究者路径无需打开任何菜单即可使用：读者可以验证一篇论文、看到必读内容、在当前工具中做选择，并理解如何保存证据与复现工作。

**架构：** 保留八个核心术语、首个练习、历史锚点与三种语言。把必读内容与完整精选表格移入可见路径；只将设置/隐私/成本、进阶工作流与故障排查保留在折叠的 `<details>` 中。新增一个独立的可复现性/证据分组，而不是重复堆叠更多生成式研究 agent。

**技术栈：** 从 PR #177（`codex/developer-reader-ux-stack`）分支并开启一个叠加 PR。未经用户明确批准，不要合并、更改目标、修剪或清理。

## 已核验的内容决策 — 2026-08-29 UTC

- 保留现有的全部十个工具。仅将 `open_deep_research` 作为归档历史保留，并降低其编辑评级。
- 将 ChatPaper 的仓库许可证更正为 CC BY-NC-ND 4.0，而非含糊的“自定义条款”。
- 将 AI Scientist v2 作为研究参考保留，并注明其自定义源代码许可证与披露限制。
- 新增 ASReview、DVC、MLflow、Zenodo 与 repo2docker。它们回答五个不同的问题：筛选、数据/流水线版本、运行/指标记录、可引用的研究成果，以及可重建的环境。
- 不展示易变的星标数。评级保持本路线图的五级编辑判断。

## 任务 1 — 编写会失败的内容契约

**文件：**

- 修改 `scripts/test_role_paths.py`
- 修改 `scripts/reader-ux-pages.yml`

在改写正文之前锁定这些结果：

- 15 个可见资源，置于真正的 HTML 行组 `3／4／5／2／1` 中。
- 六个可见的必读链接。
- 恰好三个折叠的 `<details>`，且不带 `open` 属性。
- 可见顺序：目的 → 目标 → 核心术语 → 首个练习 → 入口 → 必读内容 → 资源 → 完成。
- 全部八个加粗术语保持在练习之前。
- 论文验证提示、三项检查、隐私边界、评级、当前状态、许可证、局限性与历史锚点保持镜像一致。
- 五个新工具具有稳定的官方 URL 与诚实的范围限制；已归档或转型中的产品不能被表述为当前默认选择。

运行：

```powershell
python -m pytest scripts/test_role_paths.py scripts/test_reader_ux.py -q
```

预期：针对当前隐藏的必读/表格与十资源契约，测试失败。

## 任务 2 — 改写繁体中文规范页

**文件：** `branches/for-researcher.md`

- 保留开篇目的、四个目标、八条定义与首个论文练习。
- 保留三入口快速选择器，随后展示六篇必读内容与完整的 15 资源表格。
- 使用五个真正的 `rowspan` 分组：起步/整理、探索/写作、可复现性/证据、研究自动化、历史。
- 将完成清单移到可见资源之后，使页面按学习 → 行动 → 下一步停靠点的顺序阅读。
- 保持设置/隐私/成本、可重复工作流与故障排查为折叠状态。
- 将低调的 UTC 验证说明与表格放在一起，而非放在教学正文中。

运行专项测试，并在翻译前检查可见字符数。

## 任务 3 — 镜像英文与简体中文

**文件：**

- 修改 `branches/for-researcher.en.md`
- 修改 `branches/for-researcher.md`

翻译已接受的规范结构，然后比对 URL 顺序、状态、许可证、限制、评级、日期、details 展开状态与历史锚点。不要机械翻译产品名或法律标签。

## 任务 4 — 更新治理与新鲜度证据

**文件：**

- 修改 `stages/DESIGN.md`
- 修改 `scripts/reader-ux-pages.yml`
- 修改 `scripts/test_role_paths.py`
- 若仓库清单发生变化，修改 `scripts/repository-freshness-snapshot.json`
- 修改 `CHANGELOG.md`

记录：研究者路径的必读内容与精选资源可见，而设置与进阶工作流细节仍为折叠。仅对新增引用的 GitHub 仓库刷新仓库证据，并依据最终 diff 撰写 CHANGELOG 内容。

## 任务 5 — 验证、审查并发布叠加 PR

运行读者体验、锚点、镜像、语言、简体字、图片、新鲜度、仓库、docs-tree、完整的 `scripts` pytest，以及 MkDocs 构建校验。只暂存明确路径，断言暂存文件数量，记录 `git write-tree`，并针对稳定指纹请求一次独立的 `code-reviewer` 裁决。批准之后的任何字节变化都会使裁决作废。

建议提交：`content(researchers): keep evidence and resources visible`

建议 PR 标题：`docs(researchers): Keep evidence and resources visible`

基线分支：`codex/developer-reader-ux-stack`

以 PR 保持开放且检查全绿的状态结束。不要合并或清理分支/worktree。
