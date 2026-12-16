# 公共资源入口与目录实施计划

**目标：** 将公共资源页面改造成任务优先、初学者可读的入口，同时保持完整的三语 MCP／Skills 目录可搜索、有评级、保持最新且安全。

**架构：** 保持五个官方或高质量起点、16 项精选资源表以及所有分类标题可见。将完整的 83 条目目录和次要说明放在收起的披露区之后，移除易变的星级／计数／时间承诺，并保留编辑评级、锚点、状态、许可证和限制。先编写并验证 zh-TW，然后使用边界明确的 Codex 委托处理 en／zh-Hans 镜像；父会话负责事实、diff 审查、测试和发布门禁。

**技术栈：** 三语 Markdown、HTML `tbody`／`rowspan`、PyYAML reader-UX 配置、pytest 回归测试、仓库时效快照、MkDocs、叠层 GitHub PR。

---

## 范围与固定决策

本层只变更公共资源入口和目录界面：

- `RESOURCES.md`、`RESOURCES.en.md`、`RESOURCES.md`
- `resources/README.md`、`resources/README.en.md`、`resources/README.md`
- `resources/mcp-skills-catalog.md`、`resources/mcp-skills-catalog.en.md`、`resources/mcp-skills-catalog.md`
- `scripts/test_public_entry_resources.py`
- `scripts/reader-ux-pages.yml`
- `scripts/check-catalog-counts.py`、`scripts/test_catalog_counts.py`
- `docs/TESTING_PLAN.md`、`stages/DESIGN.md`、`CHANGELOG.md`
- 当前 README、site-card、外联材料以及仓库契约相关界面中必须移除过时公共清点总数的部分
- 仓库时效快照，因为最终链接清点与来源位置会变化

完整的 cookbook 重写、glossary 统一、范围更广的 README／首页文案，以及 agent-engineering 章节标题层属于独立的叠层 PR。本 PR 不会在未获用户明确批准的情况下合并或清理分支。

## 官方事实包

使用以下当前一手来源。暂存前请重新核查：

- MCP Registry：`https://registry.modelcontextprotocol.io/`
- MCP 参考服务器：`https://github.com/modelcontextprotocol/servers`
- Agent Skills 规范：`https://agentskills.io/specification`
- Anthropic Skills 示例：`https://github.com/anthropics/skills`
- Notion 托管 MCP：`https://developers.notion.com/guides/mcp/overview`
- GitHub MCP 服务器：`https://github.com/github/github-mcp-server`
- Google Workspace MCP：`https://developers.google.com/workspace/guides/configure-mcp-servers`
- Atlassian Rovo MCP：`https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/`
- Linear MCP：`https://linear.app/docs/mcp`
- Slack MCP：`https://docs.slack.dev/ai/mcp-overview/`
- Canva MCP：`https://www.canva.dev/docs/mcp/`
- Gemini Notebook：`https://support.google.com/gemininotebook/answer/17003757`

必须明确的事实：

- `modelcontextprotocol/servers` 包含教育性参考实现，而不是生产服务器目录。发现请指向官方 MCP Registry。
- Notion 推荐其托管 OAuth MCP。开源 `notion-mcp-server` 包不再积极维护，仅作为无头／token 替代方案。
- Google Workspace MCP 处于 Developer Preview。
- Linear 提供当前的 Streamable HTTP 端点和一个只读端点；不要推荐过时的社区服务器作为默认。
- Slack 和 Atlassian 可能写入真实工作区数据；最小权限和人工确认必须保持可见。
- Canva 的功能与套餐可用性会变化；不要固定工具数量。
- 显示 `Gemini Notebook（舊名 NotebookLM）`；仅在它是精确的包名、URL、导入或兼容性标识符时保留 `notebooklm`。

## 任务 1：先编写公共入口回归测试

**文件：**

- 创建：`scripts/test_public_entry_resources.py`
- 修改：`scripts/reader-ux-pages.yml`

**步骤 1：添加一个移除已收起 `<details>` 正文的测试辅助函数**

该辅助函数保留 `<summary>` 文本但移除隐藏正文。每个“可见”断言都必须使用此辅助函数，这样必需资源不能在隐藏时通过。

**步骤 2：锁定 `RESOURCES` 可见入口**

对三种语言环境均断言：

- 五个任务优先的内部选择可见；
- 五个起步资源和五个编辑评级可见；
- MCP、Skill 和 Plugin 加粗，并在长目录之前给出定义；
- 可见的精选表具有精确的 rowgroups `4／3／4／4／1`，且三语 URL／评级对齐；
- 只有较长的补充清单默认收起。

**步骤 3：锁定资源索引**

断言七个参考目的地保持可见，且不含行数、固定总数或阅读时间承诺。要求至少两个关于重叠、贡献与维护细节的收起披露区。

**步骤 4：锁定完整目录的落点**

断言所有 17 个编号 H2 分类标题保留在披露区之外，恰好 17 个收起的 `<details>` 元素承载分类条目，并且至少五个带编辑评级的安全官方起点和一条权限警告保持可见。

**步骤 5：锁定易变与过时模式**

拒绝在限定范围内出现数字式 GitHub 星级声明、`81+`／`76+` 目录声明、固定工具数量、作为默认的社区 Linear／Slack 服务器，以及未加限定的 “NotebookLM” 显示名。

**步骤 6：运行测试并捕获预期的红色结果**

运行：

```powershell
python -m pytest scripts/test_public_entry_resources.py -q
```

预期：因缺少任务优先条目、可见过载、易变声明、旧服务名称和缺少披露区而失败。

## 任务 2：撤下对外宣传的目录计数，同时不丢失完整性检查

**文件：**

- 修改：`scripts/check-catalog-counts.py`
- 修改：`scripts/test_catalog_counts.py`

**步骤 1：编写失败的单元测试**

要求检查器统计真实条目并对比三种语言，但不再要求公共文案或索引行宣传总数。任何残留的数字规模声明必须失败，并给出提示作者移除该声明的消息。

**步骤 2：简化检查器**

保留明确的编号章节与条目解析规则。移除“标题必须等于真实总数”的契约。将其替换为在 changelog／plans 之外对宣传总数的限定范围禁令；实际计数只保留为机器输出。

**步骤 3：运行聚焦测试**

```powershell
python -m pytest scripts/test_catalog_counts.py scripts/test_public_entry_resources.py -q
python scripts/check-catalog-counts.py --quiet
```

预期：检查器测试通过；在内容修改之前公共入口测试仍为红色。

## 任务 3：重写 zh-TW 资源落地页

**文件：**

- 修改：`RESOURCES.md`

**步骤 1：添加可见的任务优先表格**

保持五个选择可见：开始课程、查找术语、选择 CLI 智能体、连接工具、构建一个小食谱。保留编辑评级。

**步骤 2：用通俗语言定义 MCP／Skill／Plugin**

各用一小段。说明 MCP 是一种协议，Skill 是可复用指令加可选资源，Plugin 是特定宿主专用的安装包。不要暗示所有宿主都以相同方式实现插件。

**步骤 3：添加五个可见的起步资源**

使用 MCP Registry、MCP 参考服务器、Anthropic Skills 示例、GitHub MCP 和 Hello-Agents。说明参考服务器用于教授协议行为，并非生产推荐。

**步骤 4：构建可见的精选表**

使用精确的 rowgroups `4／3／4／4／1`、真正的 `scope="rowgroup" rowspan="N"`、当前官方 URL、编辑评级，以及状态／限制列。优先使用托管的 Notion／Linear／Slack／Atlassian 官方条目，而非过时的社区默认项。

**步骤 5：保持后续动作可见**

Glossary、cookbook、风格指南和贡献链接保留在披露区之外。

## 任务 4：重写 zh-TW 资源索引

**文件：**

- 修改：`resources/README.md`

**步骤 1：以任务地图开头**

显示七个参考目的地及“何时使用它”，不包含行数、目录总数或时间估计。

**步骤 2：保持初学者路线可见**

说明读者不需要按顺序阅读参考区。Stage 0 是学习起点；glossary 和 cookbook 是查找／练习工具。

**步骤 3：折叠次要治理细节**

将重叠理由、三语维护规则以及新增参考的规则放入至少两个收起的披露区。贡献链接保持可见。

## 任务 5：让 zh-TW MCP／Skills 目录渐进且最新

**文件：**

- 修改：`resources/mcp-skills-catalog.md`

**步骤 1：添加五个起点的可见落地块**

在分类列表之前定义 MCP Server、Skill、Plugin、Remote MCP 和权限边界。展示 MCP Registry、参考服务器、Notion、GitHub 和 Anthropic Skills 作为带编辑评级的可见安全起点。

**步骤 2：保持所有 17 个分类标题可见**

每个编号 `## N.` 标题都保留在 `<details>` 之外。在其正下方添加一句说明何时使用该分类，然后是一个包含现有条目的收起 details 正文。

**步骤 3：保留条目标题锚点与编辑评级**

不要仅为缩短页面而重命名 `###` 条目标题或移除有评级的项目。移除 `| Stars |` 行和易变的人气措辞。保留许可证、维护状态、归档、Preview、权限和数据写入限制。

**步骤 4：替换过时默认项**

将托管的 Notion、当前 Linear、官方 Slack、Atlassian Rovo、GitHub、Google Workspace 和 Canva 条目更新为最新。历史或社区替代方案只有在带有明确状态／原因时才能保留。

**步骤 5：运行 zh-TW 测试**

```powershell
python -m pytest scripts/test_public_entry_resources.py scripts/test_catalog_counts.py -q
python scripts/check-reader-ux.py
python scripts/check-catalog-counts.py --quiet
```

## 任务 6：委托精确的 en／zh-Hans 镜像

**文件：**

- 创建：`.ai/codex_task_public_resources_locale_mirrors.md`
- 修改：范围内六个 `.en.md`／`.md` 镜像

**步骤 1：冻结规范事实与结构**

任务简报必须列出精确 URL、rowgroups、17 个分类 ID、评级、必需状态词、禁止的过时模式，以及不新增其他文件的规则。

**步骤 2：运行边界明确的 Codex 委托**

先运行 `codex --version`。然后调用已安装的 `run_codex.sh`，传入 `--brief-file` 以及作为 `--repo` 的 worktree。委托方只能翻译和镜像结构；不得研究、更改评级、添加项目、编辑测试、暂存、提交或推送。

**步骤 3：读取结构化结果并拒绝漂移**

将 `files_changed` 与六文件白名单对比。接受之前审查每个 URL、状态、评级、details 边界、标题和锚点。

## 任务 7：文档、全量门禁、审查与叠层 PR

**文件：**

- 修改：`docs/TESTING_PLAN.md`
- 修改：`stages/DESIGN.md`
- 修改：`CHANGELOG.md`
- 仅为了移除过时的公共总数，修改当前 README、site-card、外联材料与仓库契约相关界面
- 修改 `scripts/repository-freshness-snapshot.json`，因为当前链接清点和来源位置已变化

**步骤 1：记录公共资源设计契约**

记录可见的任务优先选择、可见精选起点、分类标题落点、收起的较长正文、编辑评级，以及禁止易变计数的规则。

**步骤 2：复核当前来源与 GitHub API UTC 日期**

任何事实变化都会使先前的内容审查失效。CHANGELOG 使用 API 响应日期和最终 diff，而不是凭记忆。

**步骤 3：运行有序验证**

```powershell
git diff --check
python -m pytest scripts/test_public_entry_resources.py scripts/test_catalog_counts.py -q
python scripts/check-reader-ux.py
python scripts/check-catalog-counts.py --quiet
python scripts/check-anchors.py --strict
python scripts/test_anchor_slug_parity.py
python scripts/check-mirror-parity.py
python scripts/check-locale-links.py
python scripts/zh-hans-localize.py --check
python scripts/check-hans-chars.py
python scripts/check-image-locale.py --strict
python scripts/check-duplicate-repos.py
python scripts/check-2026-freshness.py
python -m pytest scripts -q
python scripts/build-docs-tree.py
python -m mkdocs build
```

如果所列脚本暴露了不同的 CLI，请使用 `scripts/README.md` 中当前的正式命令。

**步骤 4：执行人工落点审计**

- 新读者无需打开 details 即可选择一个下一步动作。
- 必需／精选起点和评级可见。
- 每个隐藏条目都有可见的分类落点和有用的摘要。
- 所有 17 个目录分类仍可通过标题／锚点搜索。
- 三种语言环境陈述相同的事实与警告。
- 没有丢失任何重要概念、项目、评级或深链。

**步骤 5：冻结、审查、提交并推送**

只暂存明确列出的文件，并对照冻结白名单断言暂存数量。记录 `git write-tree`；由于 diff 超过 50 行、改动超过三个文件且包含委托产出，恰好运行一位独立的 `code-reviewer`。任何字节改动都会使审查失效。使用以下信息提交：

```text
content(resources): make the public catalog task-first
```

推送并基于 `codex/everyday-user-reader-ux-stack` 开放 PR。保持 PR 未合并，并保留所有分支／worktree，直到用户明确批准合并与清理。

## 验收标准

- `RESOURCES` 在无需打开任何内容的情况下展示五个任务选择、五个安全起点以及当前的 MCP／Skill／Plugin 定义。
- 其长精选表默认收起，使用精确的 `4／3／4／4／1` rowgroups，并具有三语 URL／评级对齐。
- 资源索引任务优先，且不含固定行数、总数或阅读时间声明。
- 目录保持全部 17 个编号 H2 锚点可见，恰好 17 个收起的分类正文，并保留所有保留条目标题和编辑评级。
- 限定范围的公共页面中不含数字式 GitHub 星级、`81+`／`76+` 营销计数、固定 Canva 工具总数、过时的 Notion／Linear／Slack 默认项以及未加限定的 NotebookLM 显示名。
- 当前官方状态和权限限制陈述准确。
- 所有机器门禁、渲染构建、人工落点审计和独立审查均在最终暂存指纹上通过。
- PR 保持开放且未合并，供用户检查。
