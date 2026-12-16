# 全站核心词阅读契约与 Gate 计划

## 目的

这份学习地图不能靠读者猜名词。从这一层开始，每个完成回溯的章节都要在第一个练习前，放一个预设可见的核心词区。核心词第一次出现在可见教学文字时要用粗体，接着用白话解释，再保留正确技术名称。

本层只建立规范、设定格式与机器 gate，不顺手改写 Stage 1 或 Stage 2。两章会各用下一个 stacked PR 加入自己的核心词，这样任何一层都能单独检查或回退。

## 读者看到的形状

每个完成回溯的 Stage／Track 页面都要依序出现：

1. 这章要解决的问题。
2. `📌` 学习目标。
3. 可见的核心词区。
4. 第一个可直接复制、贴上或执行的练习。

每个核心词至少回答四件事：

- **它是什么**：一句白话定义。
- **它像什么**：一个不会扭曲概念的生活比喻。
- **这章用它做什么**：把名词接回后面的练习。
- **正确术语是什么**：保留英文名、缩写或规格名称，让读者之后查得到。

若完整原理很长，可以把更深的补充放进 `<details>`；核心词名称与上述最短解释不得收合。

## Gate 设定

一个完成回溯的页面在 `scripts/reader-ux-pages.yml` 加入：

```yaml
core_terms:
  section_id: core-terms
  first_exercise_section_id: exercise-1
  min_definition_chars: 20
  terms:
    - id: token
      zh-TW: {term: Token, label: Token（詞元）}
      en: {term: Token, label: Token}
      zh-Hans: {term: Token, label: Token（词元）}
```

`section_id` 与 `first_exercise_section_id` 必须指向同页既有的 `required_visible_sections`。`id` 决定三语的概念与顺序；`term` 是检查第一次可见用法的精确技术词；`label` 是核心词区里必须出现的粗体定义标签。

## 阻挡条件

Gate 会阻挡：

- 核心词区或第一个练习不在可见主线。
- 核心词区排在第一个练习之后。
- 核心词区缺少自己的定义，却借用下一个同级／更高级 section 的标签或文字补足。
- 技术词第一次出现在可见教学文字时没有粗体。
- 核心词区缺少设定的粗体标签，或三语词序不同。
- 标签后没有最低限度的解释文字。
- `id`、locale、term／label 或 section reference 不完整或重复。

机器只能检查结构，不能判断比喻是否正确。人工 review 仍要确认四个问题都有回答，而且没有把每个普通名词都硬塞成核心词。

## 首两个 rollout

1. Stage 1：保留 Token、Context Window、Temperature；统一首次粗体与三语标签，不改模型事实表。
2. Stage 2：独立解释 Prompt、Instruction、Input Data、Example、Eval、Zero-Shot、One-Shot、Few-Shot、Chain-of-Thought；Prompt 定义为送入模型的一组讯息与材料，可包含指令、脉络／资料、范例与输出限制，不缩成“一句问题”。

后续每个 phase 的回溯 PR 都要先列出自己的核心词清单，经人工确认后再加入 gate。

## Stack 与发布规则

- Stack base：`codex/stage00-retro-ux`（PR #143）。
- 本层 branch：`codex/core-terms-reader-contract`。
- 下一层依序为 Stage 1、Stage 2 的核心词回补。
- 所有 upstream branch、worktree 与 PR 保留。
- 未得到用户明确“可以合并”前，不 merge、不删分支、不清 worktree、不 prune。

## 验收

- 新增正向测试：可见、粗体、依设定顺序且有解释时通过。
- 新增负向测试：首次未粗体、顺序交换、解释过短、核心词晚于第一个练习都失败。
- 现有 reader-UX 页面在尚未 enrollment 前维持通过。
- `git diff --check`、reader-UX unit tests、正式 reader-UX gate 与 MkDocs build 通过。
- 最终 staged diff 交独立 `code-reviewer`；任何 review 后修改都使 ack 失效。
- PR 只开启供用户检查，不合并。
