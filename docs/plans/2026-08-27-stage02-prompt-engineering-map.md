# Stage 02 Prompt Engineering 概念图计划

## 目的

用一张五岁程度也能循序看懂的图，整理 Stage 02 已经在正文定义的关系。图片不能取代核心词，也不能把已撤掉的错误规则重新画回教材。

## Stacked PR 边界

- branch：`codex/stage02-prompt-map`
- base：`codex/stage02-core-definitions`（PR #146）
- 不修改 Stage 03、范例程序、模型 freshness 或其他章节
- 未获用户明确同意，不 merge、不清理 branch／worktree

## 固定位置与阅读顺序

图放在三语 Stage 02 的核心词与一句口诀之后、进入条件之前。读者先从正文认识 Prompt、Eval、Zero-Shot、One-Shot、Few-Shot 与 Chain-of-Thought，再用图复习：

1. 目标／资料／规则／输出组成 Prompt。
2. 可以不给、给一个、或给多个范例。
3. 用固定题目 Eval，修改一处，再试一次。
4. CoT 是把工作拆成可检查步骤，不是要求模型公开完整内部想法。

## 三语与图像规格

- `resources/diagrams/prompt-engineering-map.png`
- `resources/diagrams/prompt-engineering-map.en.png`
- `resources/diagrams/prompt-engineering-map.zh-Hans.png`
- 16:9、亮色、白底、清楚卡片与箭头；三语构图与语意一致
- Few-shot 不使用 `2–5` 等没有官方通则的固定数字
- 每个页面使用自己的语系图档与在地化 alt text

## Reader UX ratchet

加入完整图片 alt text 与一句操作图说后，三语未展开实测为 `3,320／6,659／3,386` 个非空白字符。新上限只保留 50 字余量：`3,370／6,709／3,436`。这是刻意新增的可见教学与无障碍文字，不以删掉必要说明来维持旧门槛。

## 验收

- 原尺寸人工检查三张图的文字、繁简字形、箭头、对比与固定数字
- `git diff --check`
- reader UX、strict anchors、slug parity、mirror parity、locale links、image locale
- `python scripts/build-docs-tree.py`
- `python -m mkdocs build`
- 对最终 staged fingerprint 执行一次独立 `code-reviewer`
