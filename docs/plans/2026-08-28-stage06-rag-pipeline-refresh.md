# Stage 06 RAG Pipeline 图与内容更新计划

> 状态：已从获用户接受的本地 commit 移植到 `codex/stage06-rag-pipeline-release`，基底为最新 `origin/main@4eec2570`。原分支保留作回溯；本分支只建立 Draft PR，未经用户同意不合并或清理。

## 目标

这次只处理 Stage 06 的 RAG 流水线，不重写整章。读者应该能用一句话说出：

> RAG 先整理资料；问题来时，再找证据、整理证据、带着来源回答。

同时避免三个常见误会：

1. RAG 不等于 vector database；BM25、SQL、网站搜寻与 hybrid search 都能提供 retrieval。
2. query rewrite、contextualization、fusion 与 reranking 是可选强化，不是每条 pipeline 都必须打开。
3. 生成答案不是最后一步；来源、拒答、retrieval quality 与 answer quality 都需要检查。

## 已确认的现况

- `rag-memory-map.{png,en.png,zh-Hans.png}` 是目前可见的总览图，已清楚区分 RAG ingestion、RAG query 与 Memory，保留不动。
- `rag-pipeline-overview.{png,en.png,zh-Hans.png}` 是 1920×1080 的旧平面箭头图，目前没有任何 Stage 正文引用。
- `resources/diagrams/locale-variant-prompts.md` 已记录这组旧图“未达 house style”，线条 icon、层次与配色不足。
- Stage 06 的“RAG 基础流水线”已在预设关闭的 `<details>` 中，正适合承载完整图；重要主线与第一个练习不会因此被藏起来。
- 现行正文已正确说明 retriever 不必使用 vector database，也已保留 GraphRAG、Contextual Retrieval、Hybrid Search、Reranking、query transformations、RAPTOR、DSPy 与 evaluation 等必要概念。

## 2026-08-30 官方事实包

来源优先使用官方文件、canonical repository 与原始论文：

- [LangChain Retrieval](https://docs.langchain.com/oss/python/deepagents/retrieval)：现行教学把常见形状分成 2-step RAG、Agentic RAG 与 Hybrid RAG；不把所有 RAG 画成同一条固定 pipeline。
- [LangGraph Agentic RAG](https://docs.langchain.com/oss/python/langgraph/agentic-rag)：agent 可以决定是否 retrieval、评分文件、改写问题，再生成答案。
- [OpenAI Retrieval](https://developers.openai.com/api/docs/guides/retrieval)：vector store semantic search 是一种 retrieval 方案，可单独使用或把结果交给模型生成。
- [Qdrant Hybrid Queries](https://qdrant.tech/documentation/search/hybrid-queries/)：dense／sparse 候选可用 RRF／DBSF 等方法融合，也可做多阶段查询；是否增加 reranking 要用自己的 evaluation set 判断。
- [Weaviate Hybrid Search](https://docs.weaviate.io/weaviate/concepts/search/hybrid-search)：vector search 与 BM25 平行取候选后再融合；reranking 是后续第二阶段。
- [Anthropic Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval)：contextual embeddings、contextual BM25 与 reranking 的数字只适用其资料与测试设定，不外推成通用保证。
- [Microsoft GraphRAG](https://github.com/microsoft/graphrag)：MIT 研究参考实作，目前官方 README 标为 largely maintenance mode；保留研究价值，但不能描述为快速演进的一般产品。
- [Ragas metrics](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/) 与 [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas)：用可重跑 dataset／metric 检查 retrieval 与 answer；metric 仍需人工校准。

查证规则：staging 前重新开启上述官方页面；若状态或 canonical URL 改变，三语正文、freshness config、测试与 CHANGELOG 一起更新，旧 review fingerprint 作废。

## 新图的资讯架构

三语图维持同一个 16:9 bright house style，但不把两条路硬塞成一条直线。

### 上路：先整理资料（Index lane）

`來源文件 → 解析／清理 → Chunk + metadata →〔可選：補背景〕→ 建立索引 → 可搜尋的資料庫`

- “建立索引”分成语意索引与关键字／结构化索引的视觉提示。
- `Embedding` 是语意索引的一种方法，不画成所有资料来源都必须经过的唯一入口。
- `Contextualization` 使用虚线或“可选”标签。

### 下路：问题来了（Query lane）

`使用者問題 →〔可選：改寫／過濾〕→ 多路找候選 →〔可選：融合／Rerank〕→ Evidence Pack → 有來源的答案`

- 多路候选明示 semantic、keyword／BM25、SQL／web 等例子。
- query rewrite、fusion 与 reranking 都标成 optional。
- Evidence Pack 先于 LLM answer，提醒读者“模型看到的是整理过的证据”。

### 右侧／底部：检查回圈

`引用來源 → 找不到就說不知道 → 評估 retrieval 與 answer → 記錄結果`

- 用回馈环或 checklist 表现，不画成每次请求都必然同步跑完的单一路径。
- 不放固定 chunk size、top-k、模型、价格、排名、GitHub stars 或 benchmark 数字。
- 图中只使用短标签；完整定义仍由正文与表格负责。

## 三语文案

### 繁体中文

- 标题：`RAG 有兩條路：先整理資料，再帶著證據回答`
- Lane 1：`先整理資料`；`來源`、`解析／清理`、`Chunk + metadata`、`可選：補背景`、`建立索引`、`可搜尋的資料庫`
- Lane 2：`問題來了`；`問題`、`可選：改寫／過濾`、`多路找候選`、`可選：融合／重新排序`、`證據包`、`有來源的答案`
- Footer：`找不到證據就說不知道 · 檢查 Retrieval 與 Answer · 記錄結果`

### English

- Title: `RAG has two lanes: prepare data, then answer with evidence`
- Lane 1: `Prepare data`; `Sources`, `Parse / clean`, `Chunks + metadata`, `Optional: add context`, `Build indexes`, `Searchable stores`
- Lane 2: `A question arrives`; `Question`, `Optional: rewrite / filter`, `Retrieve candidates`, `Optional: fuse / rerank`, `Evidence pack`, `Answer with citations`
- Footer: `Say “I don't know” without evidence · Evaluate retrieval and answers · Log results`

### 简体中文

- 标题：`RAG 有两条路：先整理数据，再带着证据回答`
- Lane 1：`先整理数据`；`来源`、`解析／清理`、`Chunk + metadata`、`可选：补背景`、`建立索引`、`可搜索的数据仓库`
- Lane 2：`问题来了`；`问题`、`可选：改写／过滤`、`多路找候选`、`可选：融合／重新排序`、`证据包`、`有来源的答案`
- Footer：`找不到证据就说不知道 · 检查 Retrieval 与 Answer · 记录结果`

## 文件与实作顺序

1. 新增 `scripts/test_stage06_rag_pipeline.py`，先锁定三语引用、图档尺寸／不同 hash、两条 lane、可选步骤、非 vector-only retrieval、来源 URL 与 GraphRAG maintenance caveat。
2. 用 Codex 内建 Image 2.0 重画：
   - `resources/diagrams/rag-pipeline-overview.png`
   - `resources/diagrams/rag-pipeline-overview.en.png`
   - `resources/diagrams/rag-pipeline-overview.zh-Hans.png`
3. 将各语系图片放进各自“RAG 基础流水线”的关闭 `<details>`，位置在两条路的白话说明后、表格前。
4. 小幅更新三语正文：
   - 把流水线表拆成 ingestion 与 query／answer 两组，不重复图上的所有文字。
   - 明示 2-step RAG 是初学基线，Agentic RAG 是“模型决定何时找资料”的进阶形状；Hybrid RAG 是两者混合，不等于 hybrid search。
   - 更新 Qdrant／Weaviate canonical docs URL。
   - 保留所有现有重要词、练习、anchors、rowspan 资源评分与 details 状态。
5. 更新：
   - `scripts/freshness-models.yml`
   - `resources/diagrams/locale-variant-prompts.md`
   - `stages/DESIGN.md`
   - `docs/TESTING_PLAN.md`
   - `CHANGELOG.md`
6. 重新建立 repository freshness snapshot，只有新增／更换 repository URL 时才修改 snapshot。

## 验收条件

- 不展开选单时，Stage 06 主线字数与目前 ratchet 不增加。
- 展开基础流水线后，五岁程度的读者能指出“先整理资料”与“问题来了”两条路。
- 三张图各自使用正确语言、相同节点、相同箭头语意，且三个 binary hash 不同。
- 图与正文都不暗示 vector database 是唯一 retriever。
- optional 步骤不会被画成 mandatory。
- `Hybrid RAG` 与 `Hybrid Search` 有清楚区分。
- GraphRAG maintenance mode、Contextual Retrieval scoped result、Ragas canonical owner 与 Qdrant／Weaviate URL 保持正确。
- 旧 anchors、三语 URL 顺序、资源五星评分与 `rowspan` 不退化。

## Gate 与提交边界

依序执行：

1. targeted Stage 06 RAG tests；
2. `git diff --check`；
3. full `python -m pytest scripts -q`；
4. template、strict anchors、anchor slug parity、mirror parity、locale links、Hans／localization、image locale、duplicate repos、freshness、repository snapshot；
5. `python scripts/build-docs-tree.py`；
6. `python -m mkdocs build`；
7. 精确 stage 文件并记录 fingerprint；
8. 对稳定 staged diff 执行一次独立 `code-reviewer`；任何修改都要重跑相关 gate 与 review；
9. 建立单一 follow-up commit，push 并开 Draft PR；不合并、不清理分支。

本分支以独立 Draft PR 提供检查；未取得用户明确批准前，不合并，也不清理分支或 worktree。
