# Stage 06 RAG 与 Memory 阅读体验、事实与范例现代化 Implementation Plan

> **For Codex:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 让初学者不展开任何选单也能分清 **Retrieval、RAG、Embedding、Vector Store、Chunk、Reranking 与 Memory**，直接完成第一个练习；同时把三语事实、优质专案与五个范例更新到 `2026-08-28 UTC` 的现况。

**Architecture:** 使用两层 stacked PR。06A 只处理 Stage 06 三语教材、概念图、直接相依术语、官方事实包、资源表与 reader-UX gate；06B 叠在 06A 上，修正五个可执行范例及其测试。两层都独立 review、commit、push、开 PR；未经用户明确同意，不合并、不删 branch、不清 worktree。

**Tech Stack:** Markdown、MkDocs、HTML `details`／`table`、Python、PyYAML、pytest、Pillow、Chroma、Sentence Transformers、OpenAI／Anthropic SDK、GitHub API 与供应商官方文件。

---

## 状态与边界

- GitHub API UTC：`Fri, 28 Aug 2026 04:17:07 GMT`。
- 隔离 worktree：`C:/Users/wenyu/.codex/worktrees/awesome-agentic-ai-zh/stage06-reader-ux`。
- 06A branch：`codex/stage06-reader-ux`。
- 06A base：`243f9b39ca03b19cfed4379024d5c3ad91d714dc`，也就是未合并 roll-up PR #157 的最新 head；Stage 5 的收合区 Markdown 渲染修正已包含在基底，不会被本层反向覆盖。
- 06A PR base 固定为 `codex/stages04-05-rollup`；#157 合并并通过 main CI 后，再只 retarget 到 `main`，不重写内容。
- 主工作区的 Claude 同期修改不在本计划范围；不得切换、覆盖或清理该工作区。
- 本次不重写 Stage 07、07.5、08、README 或三种角色路径。只修正会使 Stage 06 当页立刻矛盾的直接相依术语与连结。
- 重要概念不因精简而删除。进阶名词移入关闭区后，仍须有白话定义、正式术语、用途与限制。

## 唯读诊断

### 阅读形状

- 三语约 `773–784` 行，各有 `48` 个 heading、`151` 个 URL、`4` 张图，却只有 `2` 个关闭 `<details>`。
- 繁中初始非空白字符约 `41,026`；研究 survey、初学教程、工具比较、五个练习与资源表同时摊开。
- `📌`、`🚪`、`📚` 在大量概念与研究内容之后才出现；第一个练习接近页尾。
- 必须保留 `📌`、`🚪`、`📚`、`🛠`、`🎯`、`✅` 路标、五个练习、短版完成检查与 Stage 07 入口。
- 18 笔精选专案保留编辑五星评分；移除所有会自然变动的 GitHub stars 数字。
- 现有表格以空白分类栏假装合并，须改为真正的 `<th scope="rowgroup" rowspan="N">`。
- 三语各有空引号残留；日期与查核说明过度显眼或冗长时，改成关闭区内的 `<small>` 一行。

### 已确认需修正的事实

- Microsoft GraphRAG 是 **MIT**，而且官方已标示为 largely in maintenance mode；不是教材目前写的 Apache-2.0 一般活跃专案。
- Ragas canonical repository 已由 `explodinggradients/ragas` 转为 `vibrantlabsai/ragas`。
- `text-embedding-ada-002` 不再作为本章推荐入口；范例已使用 `text-embedding-3-small`，正文与 glossary 必须一致。
- Letta 的现行开发已移到 `letta-ai/letta-code`；`letta-ai/letta` 是入口／历史 V1 说明，不能当成现行 server source。
- Zep Community Edition 已 deprecated 并移到 `legacy/`；现行 Zep Cloud 与开源 Graphiti 必须分开标示。
- Anthropic Contextual Retrieval 的 `5.7% → 1.9%` 是其特定测试中 top-20 chunk retrieval failure rate，不得改写成所有 RAG 的通用准确率。
- “中文文件使用英文模型会掉一半”“reranking 通常 70→85–90%”“Agentic RAG 固定慢 1.5–3 倍”都缺少足够通用证据；删除或改成要求读者用自己的资料评测。
- 固定 chunk size、top-k 与模型排名不得写成通用答案；先教可理解的起点，再教用 eval 决定。

### 五个范例的已知缺陷

- Exercise 5 的 `MemoryStore` 永远使用 `EphemeralClient`，与跨 session 长期记忆说明矛盾。
- Exercise 3 在 `overlap >= chunk_size` 时不前进，会形成无限回圈。
- Exercise 4 重复使用固定 Chroma collection 与固定 ID，换文件后可能仍查到旧资料。
- Exercise 2、4、5 测试仍会下载或建立真实 embedding model，不能称为完全离线。
- README 对 Chroma duplicate ID 的描述与目前实际行为矛盾。
- Path A／B 的 starter asserts 与独立实作深度不足，尚未达 repository contract。

## 读者不展开选单时看到的主线

1. 一句话目的：RAG 像先翻书再回答；Memory 像把值得记住的事情放进笔记本。
2. `📌` 四到五个可验证学习目标。
3. `🧩` 七个可见核心词；第一次出现时加粗，并各有白话定义、生活比喻、正确术语与本章用途：
   - **Retrieval（检索）**
   - **RAG（Retrieval-Augmented Generation）**
   - **Embedding（嵌入向量）**
   - **Vector Store／Vector Database**
   - **Chunk（文字片段）**
   - **Reranking（重新排序）**
   - **Memory（记忆）**
4. 一张亮色三语概念图：文件进入知识库的 ingest path、问题进来的 query path，以及 Memory 的 write／read 回路。
5. 一张短版选择表：long context、RAG、Memory、fine-tuning 各自解决什么，不宣称固定成本或绝对优劣。
6. `🚪` 初学路线与进阶路线；时间、环境、费用放在关闭区。
7. `📚` 必修阅读标题、四个连结与阅读顺序直接可见。
8. `🛠` 五个练习的标题、既有 anchor、一句成果与可直接复制的最短命令保持可见：Embedding → Vector DB → Chunking → 完整 RAG → Memory 基本读写。真正跨次持久化由 06B 修好范例后才可宣称。
9. 一个推荐小专案：让助理读自己的小文件集，回答时附来源，再记住一项用户偏好。
10. `🎯` 完整 18 笔五星资源表直接可见，分类栏用真正 `rowspan` 合并。
11. `✅` 短版自我检查与 Stage 07 入口。

## 预设收合内容

- 时间、先备知识、环境、费用、API key 与资料隐私提醒。
- 基础 RAG 的完整 ingest／query pipeline 说明。
- GraphRAG、Contextual Retrieval、Hybrid Search、BM25、Reranking、HyDE、Multi-Query、RAG Fusion、Self-RAG、CRAG、Adaptive RAG、RAPTOR、DSPy。
- working／long-term／episodic／semantic／procedural memory、CoALA、Generative Agents、Reflexion。
- chunking 深入比较、RAG／Memory eval、研究 survey 与安全风险。
- 替代方案、排错与其余专案灵感。

所有 `<details markdown="1">` 预设关闭，不使用 `open`；展开后的 heading、粗体、连结与 code fence 必须由 MkDocs 正常渲染，不能显示原始 Markdown。重要 heading、anchor、核心定义、练习成果、第一步、必修阅读与五星资源不得藏入 `<details>`。

## 代表专案选择规则

事实只由官方文件、规格、paper、model card 或 canonical repository 证明；知名或活跃专案只负责提供动手路径。人气不取代 license、维护状态、安全、用途与限制查核。

06A 优先保留并重新定位：

- RAG framework：LlamaIndex、LangChain、Haystack、RAGFlow。
- 本地与资料库：Chroma、Qdrant、pgvector、Weaviate、LanceDB。
- Graph／advanced RAG：Microsoft GraphRAG（维护中）、LightRAG。
- Memory：Mem0、Letta Code、Graphiti、LangMem；Zep Cloud 清楚标成服务，Zep Community Edition 放历史状态。
- Evaluation：Ragas（canonical owner `vibrantlabsai`）、TruLens、LangSmith。
- 可读实作：Onyx、RAG_Techniques、DSPy；中文专案若维护较慢，保留时必须标示状态，不以过去人气掩盖更新停滞。

每列固定为：`分類｜專案｜編輯評分｜適合誰｜能學什麼｜狀態／限制｜官方來源`。同类型使用真正 `rowspan`。

## 06A 文件责任

- `stages/06-memory-rag.md`
- `stages/06-memory-rag.en.md`
- `stages/06-memory-rag.md`
- `resources/diagrams/rag-memory-map.png`
- `resources/diagrams/rag-memory-map.en.png`
- `resources/diagrams/rag-memory-map.zh-Hans.png`
- `resources/glossary.md`
- `resources/glossary.en.md`
- `resources/glossary.md`
- `stages/DESIGN.md`
- `scripts/reader-ux-pages.yml`
- `scripts/freshness-models.yml`
- `scripts/repository-freshness-snapshot.json`
- `scripts/test_stage06_content.py`
- `docs/TESTING_PLAN.md`（只有测试清单需要新增时才改）
- `CHANGELOG.md`
- 本计划档。

既有 `agent-engineering-5layer*`、`rag-pipeline-overview*`、`chunking-strategies*`、`reflexion-persistent-memory-loop*` 先做引用与任务价值审计。只有新概念图确实取代且全 repo 引用为零的图才删除；不为了缩小页面任意删图。

## 06B 文件责任

- `examples/stage-6/01-embeddings/`
- `examples/stage-6/02-vector-db/`
- `examples/stage-6/03-chunking-comparison/`
- `examples/stage-6/04-full-rag-pipeline/`
- `examples/stage-6/05-long-term-memory/`
- `scripts/test_stage06_examples.py`
- `docs/TESTING_PLAN.md`
- `CHANGELOG.md`

06B 必须另建 worktree／branch，叠在 06A 最终 commit 上，不混入 06A staged diff。

## 官方事实包（06A）

查核日：`2026-08-28 UTC`。优先来源：

- LangChain Retrieval：`https://docs.langchain.com/oss/python/langchain/retrieval`
- LangGraph Agentic RAG：`https://docs.langchain.com/oss/python/langgraph/agentic-rag`
- LlamaIndex concepts：`https://developers.llamaindex.ai/python/framework/getting_started/concepts/`
- Anthropic Contextual Retrieval：`https://www.anthropic.com/engineering/contextual-retrieval`
- Microsoft GraphRAG：`https://github.com/microsoft/graphrag`、`https://microsoft.github.io/graphrag/`
- Ragas：`https://github.com/vibrantlabsai/ragas`、`https://docs.ragas.io/`
- Mem0：`https://github.com/mem0ai/mem0`、`https://docs.mem0.ai/`
- Letta：`https://github.com/letta-ai/letta-code`、`https://docs.letta.com/`
- LangMem：`https://github.com/langchain-ai/langmem`
- Zep／Graphiti：`https://github.com/getzep/zep`、`https://github.com/getzep/graphiti`
- Chroma、Qdrant、pgvector、Weaviate、LanceDB 的 canonical docs／repos。

`scripts/freshness-models.yml` 新增 Stage 06 fact pack，scope 固定为：

`rag,retrieval,embeddings,vector-stores,memory,evaluation,project-status`

三语 marker 日期一致，`max_age_days=90`。可见日期只在最相关的关闭资源区用 `<small>` 显示，不加“不代表永远”等赘句。

### Task 1: 写 Stage 06 regression contract

**Files:** `scripts/test_stage06_content.py`、`scripts/reader-ux-pages.yml`

1. 先写失败测试：七个核心词、路标顺序、五个可见练习、`max_open_details: 0`、资源 rowgroups、URL／评分 parity、GraphRAG／Ragas／Letta／Zep 状态与 forbidden stale literals。
2. 执行 `python -m pytest scripts/test_stage06_content.py -q`，确认在旧内容上失败。
3. 把 Stage 06 加入 reader-UX config，暂不放宽到会让旧页误过的门槛。
4. 再跑测试，保留内容尚未修正造成的预期失败证据。

### Task 2: 完成繁中 canonical 06A

**Files:** `stages/06-memory-rag.md`、`resources/glossary.md`、`stages/DESIGN.md`

1. 重写可见主线与七个核心词。
2. 依 RAG → 练习 → Memory → 评测重排；进阶研究内容移入关闭 details，不删核心名词。
3. 五个练习保留 heading、anchor、成果、最短命令与预算／隐私提醒。
4. 把 18 笔资源改成 accessible rowgroups，保留编辑评分，移除 stars 数字。
5. 修正 GraphRAG、Ragas、Letta、Zep、embedding 与 glossary 的直接矛盾。
6. 执行繁中 anchor、reader-UX、Markdown 与 MkDocs build。

### Task 3: 产生并验收三语概念图

**Files:** `resources/diagrams/rag-memory-map*.png`

1. 使用 `imagegen` 产生亮底、低文字密度的繁中图：左侧 ingest、右侧 query、下方 memory write/read，箭头不可互相矛盾。
2. 以相同构图产生英文与简中；节点、箭头、数量与限制完全一致。
3. 原尺寸人工检查文字、繁简、对比、箭头与裁切。
4. 执行 image locale gate 与三语 MkDocs build。
5. 只有全 repo 引用为零时，才删被新图确实取代的旧图。

### Task 4: 完成英文与简中 mirror

**Files:** `stages/06-memory-rag.en.md`、`stages/06-memory-rag.md`、`resources/glossary.en.md`、`resources/glossary.md`

1. 以通过繁中 gate 的 canonical 为唯一语意来源。
2. 三语维持相同 heading、details、URL、评分、状态、日期、命令与限制。
3. 每个核心词第一次出现都加粗；简中做自然在地化，不用删字替代翻译。
4. 检查空引号、locale links、繁简残留与 anchor parity。

### Task 5: 加入 freshness 与资源 ratchet

**Files:** `scripts/freshness-models.yml`、`scripts/repository-freshness-snapshot.json`、`scripts/test_stage06_content.py`

1. 加 Stage 06 fact pack、verified pages、90 日提醒与三语 marker。
2. 全量重扫实际引用的 GitHub repositories；更新 canonical redirect、archive、license 与 stale snapshot。
3. 禁止 `text-embedding-ada-002` 推荐、旧 Ragas owner、GraphRAG Apache-2.0、Letta V1 当现行 source、Zep CE 当现行产品、GitHub stars 数字与空引号。
4. 保留论文或历史内容所需的明确 historical／maintenance 例外。

### Task 6: 三层验证

顺序固定为：机器 gate → 元素落脚审计 → 三语语意镜像比对。

至少执行：

```powershell
git diff --check
python scripts/check-stage-template.py
python scripts/check-anchors.py --strict
python -m pytest scripts/test_anchor_slug_parity.py -q
python scripts/check-mirror-parity.py
python scripts/check-locale-links.py
python scripts/check-hans-chars.py
python scripts/check-image-locale.py
python scripts/check-duplicate-repos.py
python scripts/check-reader-ux.py
python scripts/check-2026-freshness.py
python -m pytest scripts -q
python scripts/build-docs-tree.py
python -m mkdocs build
$env:LANG = 'en'; python -m mkdocs build
$env:LANG = 'zh-Hans'; python -m mkdocs build
```

人工验收：

- 不展开任何 details，读者能说出 RAG 与 Memory 的差别并开始 Exercise 1。
- 七个核心词粗体、白话、比喻、正式术语与用途完整。
- 五个练习、重要 icon、heading、anchor、评分与官方 URL 都有新落脚。
- 研究名词没有因精简而消失；初学主线不被 survey 淹没。
- 三语图同构，没有把 vendor benchmark 画成普遍事实。
- 日期在小字／关闭区；没有空引号与多余永久性声明。

### Task 7: Review、commit、push、开 06A PR

1. 逐档 `git add <path>`，断言 staged 清单与冻结清单完全一致。
2. 记录 staged tree／fingerprint。
3. 对最终 staged diff 执行一次独立 `code-reviewer`；任何修改都让 ack 过期。
4. 重跑受影响 gate、重新 stage、重新 review；禁止 `--no-verify`。
5. Commit：`content(stage6): make RAG and memory easier to learn`。
6. Push 并开 stacked PR，base 为 `codex/stage05-example-hardening`。
7. 等 checks 全绿，只回报状态；不 merge、不 cleanup。

### Task 8: 建立 06B 范例强化层

1. 从 06A 最终 commit 建 `codex/stage06-example-hardening` 与新 worktree。
2. 先用测试重现 overlap 无限回圈、固定 collection 旧资料、非持久 memory 与非离线依赖。
3. 修正五个 Path A／B starter、README、requirements 与测试；命令同时提供 PowerShell 与 POSIX。
4. 至少验证：输入边界、collection 隔离、真正 persistent store、offline contract、两条 SDK path 与 Python 支援范围。
5. 执行 Stage 06 专用测试、全 scripts suite、三语 build 与独立 review。
6. Commit：`test(stage6): harden the RAG and memory exercises`。
7. Push 并开 stacked PR，base 为 `codex/stage06-reader-ux`；不 merge、不 cleanup。

## 停止条件

- 官方来源与正文冲突：停止该段写作，先解决事实。
- 同期修改碰到相同文件：整合最新上游，不覆盖；旧 fingerprint／review ack 作废。
- 零 checks、PENDING、空状态或 failure：停止，不 merge。
- 用户未明确说“可以合并”：保留 OPEN PR、upstream branch 与 worktree。
