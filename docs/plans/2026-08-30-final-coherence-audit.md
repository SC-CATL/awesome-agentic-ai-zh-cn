# 全站连贯性与技术质量稽核（2026-08-30）

## 范围与证据

- 基准：`610b3a4af7b2c2501c25a52deda104f217b0673a`（Draft PR #203）。
- 范围：公开入口、Stage／Track 交接、角色路径、walkthrough、examples index、cookbook／glossary／resource pages、MkDocs 样式与图片资产。
- 已执行：Reader UX 26 页 × 3 语言、相关内容测试 293 passed、`build-docs-tree.py`、三语 `mkdocs build`、产出 HTML 结构检查、图片尺寸／容量与引用盘点。
- 限制：此主机没有 `agent-browser`，因此没有把“真实手机浏览器互动”当成已通过；行动版结论只来自 CSS、HTML 与既有测试。

## Audit Health Score

| # | 面向 | 分数 | 关键发现 |
|---|---|---:|---|
| 1 | Accessibility | 3/4 | 结构与替代文字良好，但 `#6366f1` 在白底只有 4.47:1 |
| 2 | Performance | 2/4 | 99 个渲染图片标签都没有 lazy loading；单页图片可达 3.95 MiB |
| 3 | Responsive Design | 2/4 | 有手机断点与可卷动表格意图，但未经真实手机验证，小型语言连结也偏小 |
| 4 | Theming | 3/4 | Material 明／暗主题与 token 使用完整；少数颜色、阴影仍硬编码 |
| 5 | Anti-Patterns | 2/4 | 主站内容克制，但首页 stats／card grid、Roboto 与四组深色霓虹图仍像不同模板 |
| **Total** |  | **12/20** | **Acceptable — 内容主线已稳定，技术与资产一致性仍需一轮修正** |

## Anti-Patterns Verdict

**部分未通过。** 主要教学页已不像一般 AI 产生的卡片墙，且新图采明亮、直白的说明图风格；但仍有四个可辨认的模板痕迹：首页置中的数字条、重复 card grid、Material 预设 Roboto／Roboto Mono，以及 `agent-paradigm`、`multi-LLM delegation`、`power-user workflow` 等深色霓虹图。这些资产和新的 Stage 2–8 图不是同一套视觉语言。

## Executive Summary

- Audit Health Score：**12/20（Acceptable）**。
- 问题数：**P0 0、P1 7、P2 5、P3 1**。
- 最先处理：修正公开路线矛盾；把易变事实纳入查核；改善图片载入；补真正的行动版验收；统一旧图风格。
- 不应回退的成果：必读、精选专案、完整五星资源与核心词目前都有机器 gate 保持可见。

## Detailed Findings by Severity

### [P1] README 漏掉实际存在的 Stage 5.8 选读入口

- **Location**：`README.md:120` 及两个语言镜像；对照 `stages/05-claude-code-ecosystem.md:465` 与 `CAPSTONE.md:20`。
- **Category**：Content integrity / Navigation。
- **Impact**：Stage 5 正文确实有 **5.8 Claude Agent SDK（选修）**，CAPSTONE 也正确说 5.5–5.8 不挡入场；只有 README 写成 5.5–5.7，读者会漏掉最后一个选读入口。
- **Recommendation**：三语 README 统一成 5.5–5.8，并在 site-route gate 锁住 Track A 核心 5.1–5.4 与选读 5.5–5.8。
- **Suggested command**：`/clarify`。

### [P1] README 对初学者使用过时且不直白的定位

- **Location**：`README.md:13,31,39,85-86` 及两个语言镜像。
- **Category**：Content integrity / UX writing。
- **Impact**：`illustrative`、`USE／BUILD`、`success criteria` 会让第一次来的人多解一次术语；“每阶段 1–5 题”也已被有 6 题的章节推翻。
- **Recommendation**：改成“可直接执行的小练习”、用完整句子说两条路，删除易漂移的固定题数；不要删掉 Ollama／Anthropic 与深度资源定位。
- **Suggested command**：`/clarify`。

### [P1] Stage 设计契约仍保存互相冲突的旧结构

- **Location**：`stages/DESIGN.md:146,151,181,328,391`。
- **Category**：Content integrity / Governance。
- **Impact**：同一份维护契约同时说 Stage 0 有四题、Stage 5 有四个 sub-stage、又说 Stage 5 有 5.1–5.8；后续编辑者无法判断哪一版才是准则。
- **Recommendation**：Stage 0 固定为一个整合练习；Stage 5 依目前 5.1–5.7 核心内容、5.8 SDK 选修与九个核心词重写，不再维护脆弱的数量叙述。
- **Suggested command**：`/distill`。

### [P1] Examples 总入口含大量易变资讯，但没有 freshness 契约

- **Location**：`examples/README.md` 及镜像，尤其 85–226 行附近。
- **Category**：Content integrity / Maintenance。
- **Impact**：固定 54 题、模型 tag、下载大小、硬体需求、价格、context 与“production 升级”结论会分别过期；现有 reader-UX／freshness gate 不涵盖此页。
- **Recommendation**：用官方来源逐项重查，移除不必要的固定总数，加入三语一致的查核标记与 stale patterns；价格只放仍会影响选择的栏位。
- **Suggested command**：`/harden`。

### [P1] Agent paradigms 页把未查核推论写成确定事实

- **Location**：`resources/agent-paradigms.md:20-24,53,65,80,88,95,110-123` 及镜像。
- **Category**：Content integrity / Safety。
- **Impact**：`224k+ stars`、`200+ provider`、`$5 VPS`、`€549`、`67 TOPS`、`10× cheaper`、`零 telemetry／完全可審計／0 data exposure` 都会变或需要部署条件。对法律、医疗资料的绝对安全说法尤其容易让读者做错决定。
- **Recommendation**：分清 OpenRouter、OpenCode、Pi／Raspberry Pi、Hermes、OpenClaw 的角色；只保留官方可证明的能力，把安全结论改成“需自行验证的部署条件”，加入 freshness 标记。
- **Suggested command**：`/harden`。

### [P1] 自订 accent 对比未达一般文字 WCAG AA

- **Location**：`docs/stylesheets/extra.css:6-10,40-52`。
- **Category**：Accessibility / Theming。
- **Impact**：`#6366f1` 在白底的实测对比为 **4.47:1**，低于一般文字 4.5:1；它会出现在小型语言连结的 hover 状态。
- **WCAG/Standard**：WCAG 2.2 SC 1.4.3。
- **Recommendation**：将文字 accent 换成较深的 token；装饰与大面积元件可保留较亮色，但不要共用同一个前景色 token。
- **Suggested command**：`/colorize`。

### [P1] 图片没有延迟载入，长页首屏会下载不需要的资产

- **Location**：建置后三语站共 99 个 `<img>`，`loading="lazy"` 为 0；`stages/07.5-advanced-agentic-concepts.md` 的三张图合计 3.95 MiB。
- **Category**：Performance。
- **Impact**：手机或慢速网络会先下载页面下方图片；Stage 5–8、README 与资源页多在 2–4 MiB，延后第一个可操作内容。
- **Recommendation**：首张有意义的 hero 可 eager，其余图加 lazy loading；在不改视觉的前提下做 PNG lossless／near-lossless 压缩并设容量 gate。
- **Suggested command**：`/optimize`。

### [P2] Walkthrough 在 Stage 7 后没有把读者送回 Stage 7.5／8

- **Location**：`walkthroughs/build-first-agent-in-7-steps*.md` 结尾。
- **Category**：Navigation / UX writing。
- **Impact**：读者完成部署后只看到延伸点子，不知道主路线还有进阶概念与介面安全两站；约 300 行的固定描述也容易漂移。
- **Recommendation**：加入三语可见的“下一站”连结到 Stage 7.5 与 Stage 8；移除固定行数，保留它是跨章整合范例的定位。
- **Suggested command**：`/clarify`。

### [P2] ROADMAP 把已完成的首页重画仍列为未来工作

- **Location**：`ROADMAP.md:27`、`ROADMAP.en.md:25`、`ROADMAP.md:25`。
- **Category**：Content integrity。
- **Impact**：贡献者会重做已完成工作，也会怀疑目前图片是否只是暂稿。
- **Recommendation**：移到“最近完成”，并在 roadmap stale gate 阻挡同一句再出现。
- **Suggested command**：`/polish`。

### [P2] 行动版表格与小型语言连结缺少真实浏览器证据

- **Location**：`docs/stylesheets/extra.css:40-47,87-97`。
- **Category**：Responsive / Accessibility。
- **Impact**：语言连结以 `.72rem` 搭配很小的垂直 padding，触控目标可能不足；`overflow:auto` 设在 `<table>` 本体，是否能在各浏览器稳定横向卷动尚未验证。
- **WCAG/Standard**：WCAG 2.2 SC 2.5.8（Target Size）。
- **Recommendation**：补 320／375／768／1440px 的浏览器验收，量测 touch target、表格 scrollWidth 与正文溢位。
- **Suggested command**：`/adapt`。

### [P2] 三语建置警告太多，真实错误容易被淹没

- **Location**：`mkdocs.yml` 的 i18n 建置与 `build-docs-tree.py` 产出。
- **Category**：Maintenance / Navigation。
- **Impact**：目前建置成功，但 contextual language switcher 与 `navigation.instant` 的相容性警告，以及大量跨语言相对连结警告，让 CI 无法用“新警告”辨认新缺陷。
- **Recommendation**：分类预期警告、建立 baseline 或改写生成树连结；另以浏览器验证语言切换是否留在同一页。
- **Suggested command**：`/harden`。

### [P2] 旧图与新图不是同一套视觉语言

- **Location**：`resources/diagrams/agent-paradigm-decision-tree*.png`、`multi-llm-delegation-composition*.png`、`power-user-multi-type-workflow*.png`、`add-branch-decision-flow.png`、`teacher-ai-use-cases-overview*.png`。
- **Category**：Anti-Pattern / Theming。
- **Impact**：深色霓虹图与偏简报模板的教师图，会让读者以为跳到另一个专案；小字在手机上也更难读。
- **Recommendation**：以现有 README／Stage 2–8 的明亮、留白、短句风格重画；三语一次交付，确认无箭头或图示重叠后删除旧资产。
- **Suggested command**：`/quieter`。

### [P3] 首页仍有常见文件模板痕迹

- **Location**：`docs/stylesheets/extra.css:14-83` 与建置后首页。
- **Category**：Anti-Pattern。
- **Impact**：置中 hero、四格 stats、相同 card grid 与 Roboto 让首页容易和一般 Material 范本混在一起，但不妨碍使用。
- **Recommendation**：完成内容正确性后再评估；不要为了“更设计”牺牲目前清楚的路线顺序。
- **Suggested command**：`/shape`。

## Patterns & Systemic Issues

1. **路线事实重复维护**：README、CAPSTONE、ROADMAP、DESIGN 各自手写 Stage 5 范围，已产生 5.7／5.8 漂移。应用同一份 machine-readable route contract 验证。
2. **freshness 覆盖不完整**：Stage 与核心资源已有 gate，但 examples 总入口、agent paradigms、walkthrough 等公开页仍可保存价格、型号与能力断言而不被拦住。
3. **图片只有引用 gate，没有体验 gate**：能确认图片存在与语言对应，却没有容量、lazy loading、手机可读字级与风格一致性条件。
4. **成功建置不等于零警告**：目前 build 会成功，但 warning 数量高，无法直接证明三语站内导航完全正常。

## Positive Findings

- Reader UX 已保护 26 页 × 3 语言：核心词、必读、精选专案、完整星等资源保持可见，次要内容才收合。
- 相关内容与结构测试 293 passed；Stage 0–8、A1–A3、五条角色路径与核心资源已具三语镜像。
- 生成 HTML 有 skip link、语意 heading、原生 `<details>`／`<summary>`；抽查图片都有描述性 alt，未找到空 alt 或空连结。
- Material 同时配置明／暗主题，自订 CSS 多数使用 Material token，没有覆盖 focus 或移除键盘轮廓。
- 新版 Prompt、Tool Use、Framework、RAG、Stage 7／7.5／8 图没有明显箭头或图示重叠，且教学顺序比旧图清楚。

## Recommended Actions

1. **[P1] `/clarify`** — 修正 README、DESIGN、ROADMAP 与 walkthrough 的公开路线和初学者文字。
2. **[P1] `/harden`** — 对 examples index 与 agent paradigms 建立官方来源 fact pack、freshness 标记与回归 gate。
3. **[P1] `/optimize`** — 图片 lazy loading、容量压缩与 page-weight gate。
4. **[P2] `/adapt`** — 用真实浏览器验证 320／375／768／1440px、语言切换、触控目标与表格溢位。
5. **[P2] `/quieter`** — 将深色霓虹与教师旧图重画成专案的明亮、简单、直白风格。
6. **[P3] `/polish`** — 最后再处理首页模板痕迹与剩余建置警告。

You can ask me to run these one at a time, all at once, or in any order you prefer.

Re-run `/audit` after fixes to see your score improve.
