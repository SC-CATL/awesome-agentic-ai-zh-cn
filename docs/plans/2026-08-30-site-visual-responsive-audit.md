# 全站图表、手机阅读与载入体验稽核（2026-08-30）

## 范围与证据

- 基准：`212b86004a294353f995b71ce62325c772d45151`（Draft PR #205 的 head）。
- 范围：三语 MkDocs 站、67 张 PNG 图、图表所在页面、手机表格、触控目标、明／暗主题与图片载入方式。
- 内容基准：完整测试 `894 passed`；`build-docs-tree.py` 与三语 `mkdocs build` 成功。
- 浏览器实测：Chromium 的 320×720、375×812、768×1024、1440×900，共 5 页 × 4 viewport；另以 375×812 抽查 3 页深色模式。
- 图片证据：67 张 PNG 共 78.72 MiB；建置后 96 个 `<img>`，`loading="lazy"` 与 `decoding="async"` 都是 0。
- 可及性证据：所有 Markdown 图片都有非空 alt；20 组页面／viewport 都没有整页水平溢出，需横向卷动的表格皆可操作。

## Audit Health Score

| 面向 | 分数 | 关键发现 |
|---|---:|---|
| Accessibility | 3/4 | alt、heading、原生 details 良好；小型语言按钮与部分 summary 未达 44 px，亮色 accent 对比只有 4.47:1 |
| Performance | 2/4 | 没有 lazy loading／async decoding；单页图档可达 4.00 MiB，也没有 page-weight gate |
| Responsive Design | 2/4 | 版面与表格不会爆版，但 1672 px 图在 320 px 手机只显示 273 px，图中文字难读 |
| Theming | 3/4 | 明／暗模式正常；旧深色霓虹图与新亮色教学图仍不一致 |
| Anti-Patterns | 2/4 | 新主线图已克制；仍有固定模型职位、密集三栏卡与内部决策树等旧模板痕迹 |
| **Total** | **12/20** | **Acceptable：内容主线可用，但图的交付方式与几张旧图仍需修正** |

## Executive Summary

- 问题数：**P0 0、P1 3、P2 5、P3 1**。
- 手机版真正的问题不是 overflow，而是图中文字缩得太小，读者也没有明显的点按放大入口。
- 最先做的应是“图片交付”小 PR：延迟载入、非同步解码、点按看原图、容量 gate、触控尺寸与文字色对比。
- 旧图不能一律重画。有些图只重复旁边文字，移除比再制造三张语言版本更清楚、更容易维护。
- **必修阅读、精选 Projects、完整五星学习资源与安全提醒仍保持可见；本轮不把它们收进 details。**

## Detailed Findings

### [P1] 所有教学图都会立即下载

- **Location**：`scripts/mkdocs_hooks.py:48-54`、建置后全站 96 个 `<img>`。
- **Evidence**：`loading="lazy"` 0 个、`decoding="async"` 0 个；Stage 7.5 三张图合计 3.89–4.00 MiB，首页三张图合计 3.36–3.52 MiB。
- **Impact**：读者还没滑到页尾，手机就先下载下方图片；慢速网络会延后第一个可操作内容。
- **Recommendation**：在 MkDocs HTML 阶段为正文图加入 lazy loading 与 async decoding；只有真正的首屏 hero 才保留 eager。新增 hook 单元测试与每页／单图容量 gate。
- **Suggested command**：`/optimize`。

### [P1] 图表会缩进手机，但文字已小到不适合阅读

- **Location**：Stage 5–8、Stage 7.5、角色页与资源页中的 16:9 图。
- **Evidence**：1672×941 图在 320 px viewport 显示约 273×154（16.3%）；教师 1920×1080 图在收合区约 247×139（12.9%）。375 px viewport 也只有约 328×185。
- **Impact**：图没有超出萤幕，却失去“看一眼就懂”的作用；字多的三栏图尤其严重。
- **Recommendation**：每张教学图提供可键盘操作的“开启原图”连结；手机可点按看大图。重画时限制一张图只说一个关系，必要时拆成两张，不用再把更多字塞进 16:9 画布。
- **Suggested command**：`/adapt`。

### [P1] Subagent 三模式图与正文已落后现行官方产品形状

- **Location**：`resources/subagent-advanced.md:104-165` 及两个语言镜像；`subagent-composition-patterns*.png`。
- **Evidence**：页面把选项固定成 Parallel／Pipeline／Meta-Agent，并宣称“90%”及“Anthropic 官方范例都不这样用”，但没有来源。现行官方文件改以 Subagents、Agent view、Agent teams、Dynamic workflows 四种入口比较，且 Agent teams 明确标示 experimental；subagent 的背景执行与讯息能力也已更新。
- **Official sources**：[Run agents in parallel](https://code.claude.com/docs/en/agents)、[Create custom subagents](https://code.claude.com/docs/en/sub-agents)、[Agent teams](https://code.claude.com/docs/en/agent-teams)。
- **Impact**：只换亮色背景仍会留下错的心智模型，读者也会把社群偏好误认成 Anthropic 官方规则。
- **Recommendation**：另开三语内容 PR，先重写选择方式与限制，再以 Image 2.0 生成明亮、短句、无重叠的新图；移除无证据的百分比与官方背书说法。
- **Suggested command**：`/harden` + `/quieter`。

### [P2] 小型互动目标与 accent 文字对比不足

- **Location**：`docs/stylesheets/extra.css:6-10,40-52`。
- **Evidence**：首页语言按钮在 320 px 约 77–88×31 px；部分 `<summary>` 高 36 px。`#6366f1` 在白底对比为 4.467:1，低于一般文字 4.5:1。
- **Impact**：手指较难准确点击；hover／focus 的小字对部分读者不够清楚。
- **Recommendation**：把主要触控目标提高到至少 44 px；将文字 accent 换成 `#4f46e5` 或更深 token，亮紫色只留给装饰与非文字状态。
- **Suggested command**：`/adapt` + `/colorize`。

### [P2] Multi-LLM 图仍把模型名称画成固定职位

- **Location**：`resources/mcp-skills-catalog.md:1003-1019` 及镜像；`multi-llm-delegation-composition*.png`。
- **Evidence**：正文已正确提醒“不要把模型名称当固定职位”，旧图却仍以 Claude／Codex／Gemini 和易变能力固定分工，且使用黑底霓虹风格。
- **Impact**：图和同页文字互相打架，也会随模型能力与产品名称漂移。
- **Recommendation**：这一节已在收合的 maintainer 自家专案 catalog，旁边文字足以说清楚；优先删图而不是重画。若未来确实需要图，只画 Planner／Executor／Reviewer 与共同 acceptance gate，不放供应商名称。
- **Suggested command**：`/distill`。

### [P2] 教师使用情境总览有图示压线，而且没有增加新资讯

- **Location**：`branches/for-teacher.md:141-161` 及镜像；`teacher-ai-use-cases-overview*.png`。
- **Evidence**：橘色卡右上图示压到边框；图只重复下方“备课／课堂／行政”三段短文。相较之下，可见的 `teacher-ai-review-loop*.png` 步骤单纯、易懂，可保留。
- **Impact**：违反无 overlap 的图表规则，也让收合补充区多载入一张不必要图片。
- **Recommendation**：移除使用情境总览三语图；保留五步人工审查图。若日后使用情境变复杂，再依新内容重画。
- **Suggested command**：`/distill`。

### [P2] Branch 决策树是维护文件，不需要保存一张会过时的大图

- **Location**：`branches/DESIGN.md:135-147`；`add-branch-decision-flow.png`。
- **Evidence**：深色霓虹图含固定 branch 数量与门槛；下方两个文字案例已能解释判断方式。
- **Impact**：维护规则变动时容易只改文字、忘记重画图片；它也不是一般读者的教学主线。
- **Recommendation**：删除图片，改用可 diff、可搜寻的短版文字检查表；不要为内部治理流程再生一张装饰图。
- **Suggested command**：`/distill`。

### [P2] 图片 gate 只检查存在与语言，没有检查体验

- **Location**：`scripts/check-image-locale.py`、`scripts/test_image_locale.py`。
- **Evidence**：目前能阻挡错语言与孤儿图，但不限制单图容量、单页总量、lazy／async 属性、原图入口或图中 overlap 的人工验收纪录。
- **Impact**：三语图可以形式正确，却同时太重、太小或视觉不一致。
- **Recommendation**：新增 machine gate 检查位元组、页面总图重与必要 HTML 属性；风格、文字可读性与 overlap 保留为 PR 人工 checklist，不能假装能完全自动判断。
- **Suggested command**：`/harden`。

### [P3] 首页仍有常见文件模板痕迹

- **Location**：`docs/stylesheets/extra.css:14-83`。
- **Evidence**：置中 hero、四格 stats、同形 card grid 与 hover 浮起效果都很常见。
- **Impact**：不妨碍理解，也不是目前阻塞；过早重画可能破坏已清楚的入口顺序。
- **Recommendation**：完成图片交付与旧图清理后再做小幅 polish，不先大改首页资讯架构。
- **Suggested command**：`/polish`。

## Positive Findings

- 20 组页面／viewport 实测没有整页水平 overflow；Material 的 table wrapper 能让所有过宽表格左右滑。
- 深色模式在抽查页面正确使用 `slate`，正文、表格与目前新图没有消失或超出 viewport。
- 所有 Markdown 图都有描述性 alt；没有空 alt，也没有语言图片错配。
- Stage 2–8 的新版亮色图未见箭头或 icon overlap，且正文先定义、图再整理，没有让图片取代解释。
- 必修阅读、精选专案、完整星等资源和第一个可复制动作已有 reader-UX gate 保持可见。

## 建议的 stacked PR 顺序

1. **Image delivery**：lazy／async、点按看原图、44 px 触控目标、accent 对比、图片容量 gate。只改站点交付与测试，不重画内容图。
2. **Subagent refresh**：以官方现行四种入口重写三语页面，再用 Image 2.0 生成同风格三语图。
3. **Old visual retirement**：删除 Multi-LLM、教师使用情境与 Branch 决策树的多余旧图；保留真正能帮助理解的教师审查图。
4. **Final visual polish**：重新量测手机与深色模式，最后才评估首页 stats／card 是否需要降低模板感。

每个 PR 都叠在 #205 之后并维持 Draft；完成 review 与 CI 后仍不自动合并，等用户检查与明确同意。
