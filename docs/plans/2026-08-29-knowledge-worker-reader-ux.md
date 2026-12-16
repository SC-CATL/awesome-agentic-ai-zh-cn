# 知识工作者路径渐进式重整计划

**目标：** 让没有开发背景的知识工作者先完成一个安全、可核对的小任务，再理解何时用聊天服务、App／Connector、MCP Server 或工作流自动化；不再把四者混成同一种工具。

**基准：** 以 `codex/researcher-reader-ux-stack` 的 commit `59c9afe8be54ee73d5f5dddbf372f629cddcf0d0` 为底，使用 `codex/knowledge-worker-reader-ux-stack`。本层不合并、不 retarget、不清理前序 branch／worktree。

## 已确认的内容判断（2026-08-29 UTC）

1. ChatGPT 已在 2025-12-17 把 Connectors 改称 Apps；App 可搜寻、同步或执行动作，但功能仍受方案、地区、管理员与来源系统权限控制。
2. Claude 把 Skills、Connectors 与 Plugins 放入同一目录，但三者不是同义词；Connector 仍要经过验证与组织设定。
3. Google Workspace 与 Microsoft 365 的 connected app／connector 都不会绕过用户原有权限，管理员仍可限制或停用。
4. 官方 MCP Registry 仍是 Preview；它验证 namespace 与 metadata，不替 server 程序码做完整安全审查。
5. Flowise repo 已封存，不再放进现行推荐清单。n8n 使用 Sustainable Use License；Dify 与 LobeHub 都有额外商用条件，不能误写成普通 Apache／MIT。

## 读者不展开选单时看到的顺序

1. `📌` 这条路解决什么。
2. `🎯` 四个学习目标。
3. `🧩` 九个粗体核心词：Source、Action Item、Knowledge Base、Private Data、Human Review、App／Connector、MCP Server、Workflow Automation、Approval Gate。
4. `🛠` 使用虚构会议纪录的第一个练习；输出 Decision、Action Item、Owner、Due date、Source sentence、Needs confirmation，资料不足时不可猜。
5. `📚` 三个入口：一次性聊天、组织核准的 App／Connector、重复性工作流。
6. `📖` 六份官方必读。
7. `⭐` 15 笔精选服务、repo 与官方目录，固定 `4／4／2／3／2` 五组，真正 `rowspan`、五星编辑评分、状态、授权／服务型态与限制。
8. `✅` 完成检查与下一站。

## 预设收合

- 帐号、方案、资料与成本检查。
- Email、会议、weekly report、产品经理与知识库的进阶流程。
- 替代方案与排错。

所有 `<details markdown="1">` 预设关闭。必读、精选资源、安全警告与第一个练习不得收合。

## 资源表固定形状

| 分组 | 数量 | 收录 |
|---|---:|---|
| AI 工作空间与组织内 App | 4 | ChatGPT Apps、Claude directory、Gemini Connected Apps、Microsoft 365 Copilot connectors |
| 工作流自动化 | 4 | n8n、Make、Power Automate、Zapier |
| 视觉化 AI builder | 2 | Langflow、Dify |
| 知识工作空间 | 3 | Khoj、LobeHub、AnythingLLM |
| Skill 与协定入口 | 2 | obra/superpowers、官方 MCP Registry |

不保存 GitHub stars、整合数量、固定安装时间或“最强／首选”结论。自架不等于所有资料都留在本机；真正资料流还要看模型供应商、connector、telemetry 与部署设定。

## 验证与发布

1. 先新增 reader-UX 与 role-path 失败测试，再重写繁中。
2. 繁中定义与事实稳定后，同步英语与简中；三语 URL、顺序、评分、状态、授权、限制与日期完全一致。
3. 保留旧 heading 的 compatibility anchors，并让 anchor 落在语意相符的新位置。
4. 执行 role tests、reader-UX、strict anchors、mirror parity、locale links、freshness、完整 `python -m pytest scripts -q`、docs tree 与 MkDocs build。
5. 稳定 staged diff 经独立 reviewer，任何修改都使 ack 失效。
6. 逐档 stage、commit、push，建立 base 为 `codex/researcher-reader-ux-stack` 的 stacked PR；等待用户明确同意前不合并。
