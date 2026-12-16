# Stage 02 核心定义、练习校正与资源评分计划

> - 状态：内容已实作并通过最终 staged-diff review
> - 查核日期：2026-08-27 UTC（GitHub API `Date`：2026-08-27 14:04:07 GMT）
> - 工作分支：`codex/stage02-core-definitions`
> - 堆叠基底：`codex/stage01-core-terms-retro`（PR #145）
> - 发布规则：建立独立堆叠 PR；未经用户明确同意，不合并、不删分支、不清理 worktree。

## 这次要修什么

Stage 02 已有简短主线、三个练习与 18 笔资源，但目前有四个会让初学者误会的问题：

1. `Prompt` 没有完整定义，读者容易以为它只是一句问题。
2. `Instruction` 被写成 `system / developer message`，把“信封里的内容”与“信封的角色”混成同一件事。
3. 练习 1 称为 `System Prompt`，程序却把整份 prompt 放进 `user` message；标题与实作互相矛盾。
4. 术语表把 Few-shot 写死成 2–5 个例子；官方文件只说少量／一小把例子，没有通用固定数字。

此外，完整资源表缺少专案既有的五星推荐栏，读者无法快速判断先后顺序。

## 读者不展开选单时要看到的主线

1. 一句话说明本关目的，并立即定义 **Prompt（提示）**。
2. 保留 `📌` 学习目标。
3. 在第一个练习前，依固定顺序看懂九个核心词：
   - Prompt
   - Instruction
   - Input Data
   - Example
   - Eval
   - Zero-Shot
   - One-Shot
   - Few-Shot
   - Chain-of-Thought
4. 每个词都提供：白话定义、生活比喻、本章用途、必要限制；正确术语第一次出现时加粗。
5. 另外用短 callout 分清 **Message Role（讯息角色）** 与 **Instruction（指令）**：角色是容器与优先顺序，指令是容器里的要求；各供应商的角色名称不一定相同。
6. 保留 `📚`、`🛠`、三个练习、推荐小专案、`🎯`、`✅`。
7. 练习 1 改名为“Prompt 四格”，但保留旧 `System Prompt` HTML anchor，避免外部深连结失效。
8. 练习 3 改成可直接复制的结果纪录，不要求读者先抄一张空表。

时间、工具、阅读清单细节、程序码、补充练习、18 笔完整资源与进阶分层维持预设收合；重要定义、第一步与完成条件不得藏起来。

## 事实包与冲突处理

本次以 2026-08-27 重新开启的官方文件为准：

- [OpenAI Prompt Engineering](https://developers.openai.com/api/docs/guides/prompt-engineering)：developer／user 是讯息角色与优先顺序；few-shot 是 prompt 里的一小把 input/output examples。
- [OpenAI Evals](https://developers.openai.com/api/docs/guides/evals)：eval 至少要有代表性测试资料与明确判分条件。
- [OpenAI Reasoning Best Practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices)：推理模型宜先用简短直接 prompt；要求 `think step by step` 可能无益甚至有害，先试 zero-shot，再按需要加 few-shot。
- [Anthropic Prompt Engineering Overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)：先定成功条件、可重复测试与第一版 prompt；不是每个失败 eval 都该靠改 prompt 解决。
- [Anthropic Prompting Best Practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)：模型特定的 thinking 建议不能当成所有模型的通则。
- [Google Prompt Design Strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies)：清楚 instruction、zero/few-shot examples、固定格式与反复测试。

若供应商建议互相不同，正文不宣称“永远要加例子”或“永远不要加例子”；本章教读者先定 eval，再用同一组题目比较。

## 18 笔资源的评分

评分代表本 Stage 的建议阅读优先顺序，不是 GitHub stars，也不是永久质量排名：

- `⭐⭐⭐⭐⭐`：不做会卡住本 Stage。
- `⭐⭐⭐⭐`：很适合本 Stage，建议优先。
- `⭐⭐⭐`：有特定需求再用。
- `⭐⭐`：历史背景或只适合少数情境。

本表位于选修工具箱，因此不把任何一笔硬标成五星。三语固定为：

- 10 笔 `⭐⭐⭐⭐`：Anthropic tutorial、Anthropic courses、三家官方 prompting 文件、三家官方 cookbook、DAIR guide、promptfoo。
- 7 笔 `⭐⭐⭐`：Google Cloud generative-ai、PromptingGuide.ai、NirDiamant、李宏毅 2025 Fall、Promptflow、DSPy、Inspect AI。
- 1 笔 `⭐⭐`：已封存的 Microsoft Prompt Engine。
- 0 笔 `⭐⭐⭐⭐⭐`。

李宏毅资源保留并明标“2025 Fall 课程”，不把它包装成最新模型文件；Microsoft Prompt Engine 保留在历史区，不推荐新专案使用。

## 冻结文件清单

预计正好九个文件：

1. `stages/02-prompt-engineering.md`
2. `stages/02-prompt-engineering.en.md`
3. `stages/02-prompt-engineering.md`
4. `resources/glossary.md`
5. `resources/glossary.en.md`
6. `resources/glossary.md`
7. `scripts/reader-ux-pages.yml`
8. `docs/plans/2026-08-27-stage02-core-definitions-ratings.md`
9. `CHANGELOG.md`

不修改 Stage 03、README、范例程序、图片或 freshness tooling；它们依既定章节顺序另开 PR。

## 验收与发布

1. 繁中先通过人工主轴、官方事实、Markdown、锚点与 reader-UX gate。
2. 英文与简中依同一九词顺序、同一资源 URL、同一评分同步；主代理逐列复查。
3. 机器验收至少包含：
   - `git diff --check`
   - reader-UX formal gate 与单元测试
   - Stage template、strict anchors、anchor slug parity、mirror parity、locale links
   - Hans 字符、image locale、duplicate repositories、freshness strict gate
   - `python scripts/build-docs-tree.py`
   - `python -m mkdocs build`
4. 结构断言：九词三语顺序一致、全部在第一题之前且位于 `<details>` 外；18 URL 与 18 评分逐列一致；rowspan 固定 `5/4/4/4/1`；所有 `<details>` 预设关闭。
   - 最终未展开字符实测：繁中 `3,135`、英文 `6,282`、简中 `3,189`；门槛只各留 50，为 `3,185／6,332／3,239`。
5. CHANGELOG 只依最终 diff 与 API UTC 日期撰写。
6. 逐档 stage，断言正好九个文件，记录 staged fingerprint。
7. 最终稳定 diff 交独立 `code-reviewer`；任何修改都使 ack 过期，必须重跑相关 gate 与 review。
8. 单一 commit 后推送并建立以 #145 为 base 的堆叠 PR。只建立，不合并。

## 候选版本验证结果

- multi-locale acceptance preset：PASS；三语行数 `321／320／320`、H2 `9／9／9`、table `2／2／2`，禁止词 0。
- reader-UX：7 页 × 3 语 PASS；相关单元测试 `43／43`，合并执行的结构／镜像／锚点／locale／Hans／freshness 测试 `155／155`。
- Stage template、strict anchors、mirror parity、locale links、image locale strict、duplicate repositories、OpenCC Hans residue、model freshness、site-anchor parity：全部 PASS。
- `python scripts/build-docs-tree.py` 与 `python -m mkdocs build`：退出码 0；既有 MkDocs warning 保留，未由本层新增阻挡错误。
- 独立 `code-reviewer`：APPROVE，无可执行 finding；review 后没有再修改正文、规则、CHANGELOG 或翻译内容。
