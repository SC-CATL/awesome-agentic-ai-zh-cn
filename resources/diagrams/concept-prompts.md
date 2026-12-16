# Stage 7.5 概念图重产规格（2 图 × 3 语言）

> 2026-09-13 使用 Codex 内建图片生成工具制作。工具未提供可验证的引擎版本，
> 所以本纪录不宣称使用特定 Image 型号。`NAME.png` 是繁中，`NAME.en.png`
> 是英文，`NAME.zh-Hans.png` 是简中。

## 共用视觉规格

每次只生成一张图。英文与简中必须以通过人工检查的繁中图作构图 reference，
只替换文字，不另行重排。

```text
Create a polished educational infographic for a beginner-friendly Agentic AI
learning roadmap. 1672×941 landscape, warm cream-white background, deep navy
typography, bright coral/blue/green/purple rounded cards, generous whitespace,
crisp flat icons, accessible high contrast, and the same friendly modern style
as the project README diagrams.

Use only the supplied locale text. Do not add vendors, models, dates, rankings,
prices, benchmark numbers, source labels, watermarks, or decorative prose.
Do not mix languages. Keep every arrow in whitespace and prevent text, icons,
arrows, and borders from overlapping.
```

## 图 A：从失败证据选一个最小做法

文件：

- `advanced-agentic-decision-map.png`
- `advanced-agentic-decision-map.en.png`
- `advanced-agentic-decision-map.zh-Hans.png`

固定版面：上方一张“已重现的失败”卡，中间四张平行概念卡，底部五个较小的
候选模式。四张卡彼此没有先后箭头；底部固定提醒“预设先不加，一次只试一个”。

四张平行概念卡依序为：

1. `Evaluator–Optimizer／Agent-as-Judge`：另一个检查者照规则挑错。
2. `Failure Injection／Chaos Eval`：故意弄坏一小块，测停止与复原。
3. `Autonomy Gradients／Trust Layers`：风险越高，自主权越小。
4. `Model–Harness Fit`：用同一组 Eval 决定 Keep／Simplify／Remove。

底部候选模式顺序固定为 `Parallel Exploration`、`Hierarchical Delegation`、
`Multi-Agent Handoff`、`Plan–Act–Reflect`、`Dynamic Workflows`。正式英文术语在三语
版本中都保留，不翻成另外一个新名词。

## 图 B：Model–Harness Fit

文件：

- `model-harness-fit.png`
- `model-harness-fit.en.png`
- `model-harness-fit.zh-Hans.png`

固定版面：第一列只有三步，从“选一个 Harness 元件”到“做删除或简化测试”，
再到“重跑同一组质量、安全、成本与延迟 Eval”。第二列是三张等大的平行结果卡：

- `KEEP`：拿掉后，可重现的失败回来。
- `SIMPLIFY`：保护仍有用，但更少步骤就足够。
- `REMOVE`：质量与安全未退步，成本或延迟相同或更好。

三个判断是平行结果，不是成熟度阶梯，彼此之间不得画箭头。底部责任列固定保留
permission、sandbox、audit log、人工核准与 rollback，明确说模型变强不会让安全边界
自动过时。

## 验收清单

- 六张图都必须是 `1672×941` PNG，bytes 与 hash 各自不同。
- 三语卡片数、位置、icon、颜色、箭头与阅读顺序相同。
- 繁中不混简中；英文不混 CJK；简中不残留繁体字。
- 图 A 恰好四张平行概念卡与五个候选模式；图 B 恰好三步与三个平行结果。
- 正文先解释名词，再引用图；每个语言只引用自己的 locale 图档。
- 不放 model ID、版本、价格、stars、benchmark 或 provider 排名。
- 执行 `python scripts/check-image-locale.py`、`python scripts/check-image-delivery.py`
  与 `python -m pytest scripts/test_stage075_content.py -q`。
