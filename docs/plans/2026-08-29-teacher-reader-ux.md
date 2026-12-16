# 教师路径读者 UX 实施计划

> **致 Codex：** 必需子技能：使用 `bounded-agent-harness`、`imagegen` 和 `verification-before-completion`；将本 PR 叠在 PR #175 之上，未经用户批准不得合并或清理分支。

**目标：** 将三语教师扩展改造成安全、最新、初学者可读的路径，同时保持必读内容与精选资源可见。

**架构：** 保留现有教师页面文件名与旧锚点，但将冗长的目录优先开头替换为一条可见路径：目的 → 四个目标 → 核心术语 → 安全规则 → 一个可复制即用的练习 → 必读内容 → 精选资源 → 完成。将安装配置、长篇用例综述、额外 prompt 模板、自动化与故障排除放入收起的 details。用本地化的教师审查循环图片替换过度宣称课堂能力的图片，同时保留三分支概览图。

**技术栈：** Markdown、语义化 HTML 表格、MkDocs、Python reader-UX 测试、GitHub 仓库元数据、官方教育指导以及内置图像生成。

---

### 任务 1：冻结教师路径的事实与结构

**文件：**
- 修改：`docs/plans/2026-08-29-teacher-reader-ux.md`
- 检查：`branches/for-teacher.md`
- 检查：`branches/for-teacher.en.md`
- 检查：`branches/for-teacher.md`
- 检查：`branches/DESIGN.md`

**步骤 1：验证基线与现有分支边界**

运行：

```powershell
git status --short --branch
git merge-base --is-ancestor 71ae6072c434fa7b296291022abcfc692c77b779 HEAD
```

预期：干净的 `codex/teacher-reader-ux-stack`；PR #175 的 head 是其祖先。

**步骤 2：记录可见路径**

按以下顺序将这些章节保留在每个 `<details>` 之外：

1. `📌` 本条路径能帮助什么。
2. `🎯` 四个学习目标。
3. `🧩` 八个加粗核心术语。
4. `🛡` 五条安全规则。
5. `🛠` 一个可复制即用的教案草稿练习。
6. `📚` 三篇必读内容。
7. `⭐` 完整精选资源表。
8. `✅` 完成情况与下一步。

**步骤 3：核实当前一手来源**

当声明冲突时，使用最新的官方页面。必需证据：

- UNESCO 生成式 AI 教育指导，2026-01-16 更新。
- 欧盟委员会面向教育工作者的伦理 AI/数据指导，2026-06-09 更新。
- TeachAI 学校指导工具包与教师路线。
- Claude、ChatGPT 与 Gemini Notebook（原名 NotebookLM）当前官方教育产品页面及其隐私/资格说明。
- 精选表中每个仓库的 GitHub API 状态、归档标记、许可证、迁移目标与默认分支。

不要将易变的模型名称、使用量计数、GitHub 星级数量或固定价格复制到页面中。

### 任务 2：编写会失败的教师路径契约

**文件：**
- 修改：`scripts/test_role_paths.py`
- 修改：`scripts/reader-ux-pages.yml`

**步骤 1：扩展角色路径测试数据**

添加一个 `teacher` 角色，包含：

- 三个语言环境路径；
- 八个必需加粗术语；
- 精选表的精确有序 URL/评级配对；
- 精确的 row-group 大小；
- 官方状态/服务/许可证与限制标记；
- 一个 `2026-08-29` 时效标记；
- 来自三个现有页面的旧锚点。

**步骤 2：添加行为断言**

断言三种语言环境都：

- 保持 `📌 → 🎯 → 🧩 → 🛡 → 🛠 → 📚 → ⭐ → ✅` 可见且有序；
- 不使用默认展开的 `<details>`；
- 保持每个资源 URL 和评级可见；
- 包含相同的可复制即用练习以及明确的 `no student data` 规则；
- 不声称 AI 可以给出最终成绩、诊断学习者，或推断学生的最近发展区（zone of proximal development）；
- 包含一张本地化审查循环图片，且不引用旧的课堂能力图片；
- 在每个匹配的语义落点保留所有旧深链。

**步骤 3：将页面纳入 reader-UX 棘轮**

配置保守的初始可见字符上限、零个展开 details、必需的章节顺序、八个核心术语、资源 rowspans、URL/评级对齐，以及验证日期与安全措辞的逐字对齐。

**步骤 4：运行聚焦测试并确认红色**

运行：

```powershell
python -m pytest scripts/test_role_paths.py scripts/test_reader_ux.py -q
```

预期：教师特定断言在内容重写之前失败。

### 任务 3：重写规范教师路径

**文件：**
- 修改：`branches/for-teacher.md`
- 修改：`branches/DESIGN.md`

**步骤 1：用平实的繁体中文重写可见路径**

使用短句和具体例子。保留以下精确专业术语：

- Learning Objective
- Scaffolding
- Rubric
- Formative Assessment
- AI Literacy
- Student Data
- Human Review
- Academic Integrity

每个术语首次定义都必须加粗，并出现在练习之前。

**步骤 2：让第一个练习安全且可复制即用**

使用虚构的课程主题，不包含任何学生记录。prompt 必须要求给出一个学习目标、一个简短活动、一张离堂小测，以及一份教师必须核实的事实清单。随后附上一份五项人工审查清单。

**步骤 3：保持重要来源可见**

保持三篇必读内容和完整分组资源表可见。使用真正的 `rowspan`、每组一个 `<tbody>`、编辑五星评级、状态/服务/许可证、受众以及一条具体限制。不要显示 GitHub 星级数量。

**步骤 4：将次要深度移入收起的 details**

仅折叠时间/安装配置/成本、扩展用例、额外 prompt 模板、进阶自动化、法律地区说明、备选方案和故障排除。安全规则必须保持可见。

**步骤 5：在语义落点保留旧锚点**

将每个旧锚点移到拥有相同含义的新标题或 detail 摘要旁边。不要在页面顶部集中锚点。

### 任务 4：替换具有误导性的课堂能力图

**文件：**
- 创建：`resources/diagrams/teacher-ai-review-loop.png`
- 创建：`resources/diagrams/teacher-ai-review-loop.en.png`
- 创建：`resources/diagrams/teacher-ai-review-loop.zh-Hans.png`
- 修改：`resources/diagrams/locale-variant-prompts.md`
- 引用扫描后删除：`resources/diagrams/teacher-ai-classroom-use-cases.png`
- 引用扫描后删除：`resources/diagrams/teacher-ai-classroom-use-cases.en.png`
- 引用扫描后删除：`resources/diagrams/teacher-ai-classroom-use-cases.zh-Hans.png`

**步骤 1：为每种语言环境生成一张明亮五步审查循环图**

仅展示以下关系：

`teacher sets goal → AI drafts → teacher checks privacy/facts/bias → learner uses material → teacher observes and revises`

使用大而可读的文字、单一方向、高对比度，不含产品 logo、成熟度徽章、水印，也不声称 AI 会给学生评分或诊断学生。

**步骤 2：以原始分辨率检查每张图片**

拒绝任何输出中标签拼写错误、步骤多余、文字过小、语言混杂，或暗示自主评分决策的情况。

**步骤 3：移除旧素材前扫描引用**

运行：

```powershell
rg -n "teacher-ai-classroom-use-cases|teacher-ai-review-loop" . -g "*.md"
```

预期：替换前，旧图片仅被三个教师页面和 prompt 历史引用。只有在所有使用方都指向新的本地化素材后才删除它。

### 任务 5：将规范页面镜像为英文和简体中文

**文件：**
- 修改：`branches/for-teacher.en.md`
- 修改：`branches/for-teacher.md`

**步骤 1：翻译含义，而非语序**

保持相同的标题、章节顺序、事实、URL、评级、日期、安全规则、资源分组和图片位置。使用自然的当地语言措辞，同时保留精确的技术术语。

**步骤 2：检查三语逐字内容与链接**

运行：

```powershell
python scripts/check-mirror-parity.py
python scripts/check-locale-links.py
python scripts/zh-hans-localize.py --check
python scripts/check-hans-chars.py
```

预期：所有命令以 0 退出。

### 任务 6：更新治理文档与 changelog

**文件：**
- 修改：`branches/DESIGN.md`
- 修改：`CHANGELOG.md`
- 修改：`resources/diagrams/locale-variant-prompts.md`

**步骤 1：记录教师路径契约**

记录可见的安全规则、可复制即用的虚构数据练习、可见的必读内容/资源表、本地化图表规则，以及禁止自主评分/诊断声明的规则。

**步骤 2：使用 GitHub 的 UTC 日期**

在编辑 changelog 之前立即从 `https://api.github.com` 读取 `Date` 头并使用其 UTC 日期。根据最终 diff 而非记忆编写 changelog。

### 任务 7：验证、审查、提交并开放叠层 PR

**文件：**
- 测试所有修改的路径。

**步骤 1：运行聚焦验证**

```powershell
python -m pytest scripts/test_role_paths.py scripts/test_reader_ux.py -q
```

预期：所有测试通过。

**步骤 2：运行完整仓库门禁**

```powershell
git diff --check
python scripts/check-reader-ux.py
python scripts/check-stage-template.py
python scripts/check-anchors.py --strict
python scripts/test_anchor_slug_parity.py
python scripts/check-mirror-parity.py
python scripts/check-locale-links.py
python scripts/zh-hans-localize.py --check
python scripts/check-hans-chars.py
python scripts/check-image-locale.py --strict
python scripts/check-duplicate-repos.py
python scripts/check-2026-freshness.py
python scripts/check-repository-freshness.py --strict
python -m pytest scripts -q
python scripts/build-docs-tree.py
python -m mkdocs build --quiet
```

预期：所有阻断性门禁以 0 退出；信息性警告会被明确报告。

**步骤 3：暂存明确路径并冻结指纹**

对每个最终路径使用 `git add <path>`。对照冻结文件清单断言暂存计数，并确认没有未暂存/未跟踪的任务文件。

**步骤 4：运行一次独立审查**

针对稳定的暂存指纹调用一位 `code-reviewer`。任何内容改动都会使确认失效，并需要重新运行相关门禁与审查。

**步骤 5：提交并发布，但不合并**

提交主题：

```text
content(teachers): make safe classroom AI use clear
```

推送 `codex/teacher-reader-ux-stack` 并基于 `codex/agent-engineering-route-coherence-stack` 开放其 PR。不要合并、重新指定目标、删除分支、移除 worktree 或执行 prune。
