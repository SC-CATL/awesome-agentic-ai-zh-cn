# 外联草稿 — 英文 awesome-lists（争取被收录）

> **状态**：草稿，尚未提交。被动获客（被收录进英文开发者
> 已经在浏览的列表）。每个目标都是向其列表的
> learning/tutorials 章节提 PR。`-zh` 仓库名在这些列表上
> 会被读作“中文专用”——PR 描述必须一开始就写明“三语，英文
> 完整维护”，否则会被归入 zh-only 区块。

## 目标

| 目标 | 拟 PR 的章节 | 备注 |
|---|---|---|
| [kyrolabs/awesome-agents](https://github.com/kyrolabs/awesome-agents) | learning / guides | Agent 专用；提交前重新核查线上 learning 章节和贡献规则 |
| [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | tutorials / learning | 这是一个 *apps* 列表——PR 前先确认它有 learning/tutorials 章节，否则会以超出范围为由被拒 |
| [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | Tutorials | 已在推进中（PR #6135，见 channel-partners.md #6）——不要重复提交 |
| [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills) | 📖 Tutorials & Guides | 已被追踪（channel-partners.md #9）——不要重复提交 |

## PR 标题

```
添加 awesome-agentic-ai-zh —— 三语分阶段路线图（LLM 基础 → 多智能体）
```

## PR 描述（条目 + 理由）

```
将 **awesome-agentic-ai-zh** 添加到 [learning/tutorials] 章节。

它是什么：一份面向智能体 AI 的分阶段学习路线图（不是扁平列表）——
10 个学习站点：8 个主题阶段 + Stage 0 准备度 + Stage 7.5 阅读，2 条路线
（使用 CLI 智能体 vs 自建），5 类受众分支，精选
项目，可运行练习。MIT。

为什么适合这个列表：它是现有参考列表的“我该从哪开始 / 按什么顺序学”
伴侣。

关于名字的说明：仓库名带 `-zh`（中文起源），但它是
**三语的，英文版完整维护**（英文行中约 0.4% 含任何 CJK 字符；
每个阶段的必读材料均为英文母语来源；
CI 检查）。请把它归入通用的
learning/tutorials 章节，而不是 zh-only 子区。

仓库：https://github.com/WenyuChiou/awesome-agentic-ai-zh
渲染站点：https://wenyuchiou.github.io/awesome-agentic-ai-zh/
```

## 建议的单行列表条目（匹配各列表现有格式）

```
- [awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh) — 三语分阶段路线图：10 个学习站点（8 个主题阶段 + Stage 0 准备度 + Stage 7.5 阅读）+ 2 条路线 + 精选项目。MIT。
```

## 不要做
- ❌ 不要向 CONTRIBUTING 禁止“roadmap/aggregate”条目的列表提 PR——先读规则。
- ❌ 不要向 punkpeye / travisvn 重复提交（已被追踪）。
- ❌ 不要向 `e2b-dev/awesome-ai-agents` 提 PR——2026-05-21 核实，最后一次
  推送是 2025-02-26（约 15 个月未更新 / 实际已废弃）；在那里的 PR
  不会被合并。出于这个原因已从目标表中移除。

- ❌ 不要省略“三语 / 英文完整维护”的说明——否则 `-zh`
  名称会让你被错误归档或以超出范围为由被拒。