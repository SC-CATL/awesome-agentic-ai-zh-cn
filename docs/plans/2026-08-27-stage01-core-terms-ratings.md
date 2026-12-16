# Stage 01 核心词与学习资源评分回补计划

## 目的

Stage 1 已有 Token、Context Window、Temperature 三个核心词，但正文第一次使用没有粗体，三个定义也没有明说“这章会拿它做什么”。前次渐进式重整还保留了 17 笔延伸资源，却拿掉整个推荐度栏位；读者看得到入口，却不知道先后次序。

本层只修这两个回溯缺口，不重查或改写 15 家模型事实表。模型、价格、context 与 availability 仍使用 2026-08-27 的既有 freshness fact pack；Stage 2 的 Prompt 定义留给下一层。

## 核心词形状

三语在第一个练习前固定保留相同顺序：

1. **Token（词元）**：模型读写与 API 计价的小单位；积木比喻；接到练习 2 的 usage 与成本。
2. **Context Window（上下文视窗）**：一次请求可处理的 token 空间；桌面比喻；提示与历史先占位、答案也要留空间；另查最大输出上限；接到长文件分批。
3. **Temperature（温度）**：抽样变化程度；从候选积木挑下一块的比喻；接到输出稳定度，不宣称增加知识或保证重现。

本章目的中的第一次正文使用先以粗体标出。核心词标签、用途、比喻与限制保持可见，不放进 `<details>`。

`scripts/reader-ux-pages.yml` 为 Stage 1 加入 `core_terms`，并锁住核心词 heading、练习 1 heading、三语 term／label、顺序与最低解释长度。

## 17 笔资源评分

17 笔入口、五组顺序与 `4/4/2/4/3` rowspan 全部保留。新增“推荐度”栏，不恢复会变动的 GitHub stars。

既有历史版本曾使用 5 颗星，但现在 style guide 明定 `⭐⭐⭐⭐⭐` 代表“跳过会卡住”。这 17 笔都位于选读区，因此不假标必修五星：

- `⭐⭐⭐⭐`：10 笔，与本章 API、本机路径或核心原理高度相关。
- `⭐⭐⭐`：6 笔，有用但较进阶、平台限定或更新较慢。
- `⭐⭐`：1 笔，`karpathy/LLM101n` 已封存，只作历史参考。
- `⭐⭐⭐⭐⭐`：0 笔；真正必修入口已在本章 `📚 必修閱讀` 区。

三语每一列的 URL→推荐度必须完全一致；reader-UX config 同时启用 `ordered_external_urls` 与 `resource_url_ratings`。

## 来源查核

- GitHub API snapshot 于 `2026-08-27T12:37:04Z` 覆盖表内 13 个 repositories；除 `karpathy/LLM101n` 已封存外，其余均未封存、未搬家。
- 17 个入口在 2026-08-27 UTC 全部可取得 HTTP 200。
- Anthropic Quickstart 的旧网址会转到 `https://platform.claude.com/docs/en/get-started`，本层改用最终官方网址。
- Hugging Face LLM Course 入口会转到 `https://huggingface.co/learn/llm-course/chapter1/1`，本层改用最终课程入口。
- CHANGELOG 日期以 staging 前重查的 GitHub API header `Thu, 27 Aug 2026 13:40:14 GMT` 决定。

## Stack 与边界

- Stack base：`codex/core-terms-reader-contract`（PR #144）。
- Branch：`codex/stage01-core-terms-retro`。
- 不修改 Stage 0、Stage 2、模型 freshness tooling、模型事实表或 README。
- 未获用户明确同意前，不 merge、不删 branch、不移除 worktree、不 prune。

## 验收

- 三语第一次正文使用的三个核心词都是粗体。
- 三个定义逐词回答定义、比喻、本章用途与限制。
- core-term gate 通过，且核心词区早于练习 1。
- 必要解释加入后，三语可见非空白字符实测为 `6,721／10,248／6,714`；ratchet 只保留 50 字缓冲，设为 `6,771／10,298／6,764`，不以删除核心观念换取旧门槛绿灯。
- 三语各有 17 笔 URL、17 个推荐度，分布固定为 `10／6／1／0`（四／三／二／五星）。
- 五个 rowgroup 仍为 `4/4/2/4/3`，每列 URL→推荐度一致。
- `git diff --check`、reader-UX tests／formal gate、anchors、mirror、locale、Hans、freshness、MkDocs build 全部通过。
- 最终 staged diff 经独立 code-reviewer；PR 只开启供检查，不合并。
