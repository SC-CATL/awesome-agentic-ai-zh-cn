# Stage 07 可执行范例现代化计划

- 日期：2026-08-28 UTC
- Release branch：`codex/stage07-examples-stack`
- PR 基底：`codex/stage07-reader-ux-stack`（PR #162，head `bfdec26`）

## 2026-08-30 阅读体验修正

原计划把五题共 25 笔“深入学习资源与评分”一起放进预设关闭选单，会让读者忘记最重要的下一步。依全站现行规则，依 `3／6／7／4／5` 分布的全部资源、星级、完整 Stage 7 清单入口与安静查核日期改为直接可见；只把实际模型路径、平台替代指令、程序走查、排错与额外替代方案收合。三语 contract 会锁住资源落在所有 `<details>` 外，避免日后退回旧形状或被过度删减。

## 目标

让读者进入任一 Stage 07 范例资料夹后，可以先复制一组 PowerShell 指令，
在不需要 API 金钥的情况下跑完离线测试，再自行选 Ollama Path A 或
Anthropic Path B。叙述先用白话说“会看到什么”，再保留 Eval、Trace、
Streaming、Prompt caching、FastAPI、Docker 等正确术语。

本层只处理五个既有范例，不新增假的 Exercise 6：

1. `01-multi-agent-debate`
2. `02-eval`
3. `03-observability`
4. `04-sdk-advanced`
5. `05-deploy`

## 编辑前基线

- 五题 Path A／Path B 共 10 个离线入口全部通过。
- `python -m compileall -q examples/stage-7` 通过。
- 现有测试证明基本 happy path，但没有阻挡过期模型、固定价格／延迟、
  Prompt cache 未达最低 token、宽松 Judge parser、无界 API 输入或
  root Docker container。

## 已确认要修的事实

官方来源优先，查核日固定为 2026-08-28 UTC：

- [Ollama qwen3.5](https://ollama.com/library/qwen3.5) 现有 `0.8b／2b／4b／9b…`
  tags；初学者预设改为 `qwen3.5:4b`，仍可用 `MODEL` 覆写。
- [Anthropic models overview](https://platform.claude.com/docs/en/about-claude/models/overview)
  仍列 `claude-haiku-4-5-20251001`，价格为每百万 input／output tokens
  `$1／$5`；范例固定 snapshot ID，不使用会漂移的 alias。
- [Anthropic prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  对 Haiku 4.5 的最低可快取长度为 4,096 tokens；5 分钟 write 是 base
  input 的 1.25 倍，cache read 是 0.1 倍。现有“约 2,000 tokens”示范
  不会命中，必须重建并以 usage 栏位判定。
- PyPI JSON 现行版本为 `openai 3.5.0`、`anthropic 1.2.0`、
  `fastapi 0.141.1`、`uvicorn 0.52.4`、`httpx 0.28.1`、`pydantic 2.13.4`；
  requirements 采 current-major 范围，不锁死 patch。

## README 的固定读法

每题三语依序保留：

1. 这题会做出什么。
2. `🎯` 三个学习目标。
3. 第一个直接可复制的 PowerShell：建立该题自己的 `.venv`、安装、跑
   `python test.py` 与 `python test_anthropic.py`。
4. Path A：`qwen3.5:4b`，只说模型 API 不产生供应商帐单；电力、硬体与
   下载时间仍有成本。
5. Path B：固定 Haiku ID、显示 token 公式与保守 provider spend limit，
   不把估算写成帐单保证。
6. “只改一件事”与短版成功检查。

macOS／Linux、完整程序走查、替代方案、production 深解与排错
放进预设关闭的 `<details markdown="1">`。五题依 `3／6／7／4／5` 保留全部 25 笔必读／评分学习资源并直接可见。不要求读者抄空白模板、改档名或
把程序另存到文字档。

## 程序与安全修正

- 五个 Ollama starters 改用 `qwen3.5:4b`；五个 Anthropic starters 改用
  `claude-haiku-4-5-20251001`。
- 所有模型输出都拒绝空字符串；Judge 结果只接受明确格式，不以子字符串
  `PASS` 或 `WINNER` 误判。
- Eval 保留 deterministic evaluator；LLM-as-judge 只作另一个可量测方法，
  不宣称比固定规则可靠。
- Observability 记录 request ID、span、安全的错误类别、latency 与供应商回传的
  usage；不保存可能含 secret／Prompt 的原始 exception 讯息，也不把某一家 usage
  写成永远比较“精确”。
- Streaming 不再承诺固定首 token 秒数；只有非空白文字才算成功，first-token
  从第一段可见文字开始，读者量自己的 first-token 与 total latency。
- Prompt caching 建立足以跨过 Haiku 4.5 4,096-token 门槛的示范文字，
  同时检查 `cache_creation_input_tokens`／`cache_read_input_tokens`；没有命中
  就诚实显示，不印假成功。
- FastAPI 的 `message` 与 `max_tokens` 加上上下限，liveness 不调用模型，
  429／503／422 行为由离线测试锁住；不把 prompt 写进 production log。
- Docker image 使用非 root user；README 先教 loopback port、read-only
  filesystem 与必要环境变数，不把 container 称为完整 sandbox。

## 验收与 gate

- 新增 `scripts/test_stage07_examples.py`，锁住五资料夹、三语 README、
  current-major requirements、固定模型 ID、PowerShell-first、closed details、
  预算公式、安全界线与禁止的旧宣称。
- 逐题直接执行 10 个离线入口。
- `python -m compileall -q examples/stage-7`
- `python -m pytest scripts -q`
- strict anchors、mirror parity、locale links、Hans 字符、duplicate repos、
  repository freshness changed-links。
- `python scripts/build-docs-tree.py`
- `python -m mkdocs build`
- `git diff --check`

## Stacked 边界

本层叠在 Stage 07 内容 PR #162 上；不改 Stage 7.5／8，也不回头重写
Stage 07 正文。依用户同意开一个独立 stacked PR；未经用户明确同意，
不 merge、不删 branch。最终 stable staged diff 必须重新经独立
`code-reviewer`；任何 ACK 后修改都让 fingerprint 失效。

## 最终验证证据

- 2026-08-28 UTC 重新打开 Anthropic 模型／Prompt caching、Ollama qwen3.5
  与六个 PyPI 官方页；型号、价格、4,096-token 门槛与 requirements 范围未漂移。
- 唯读挂载目前 repo 到干净 `python:3.11-slim`；解析为 OpenAI 3.5.0、
  Anthropic 1.2.0、FastAPI 0.141.1、Uvicorn 0.52.4、Pydantic 2.13.4、
  HTTPX 0.28.1，`pip check` 与十个离线入口全部通过。
- deploy image 从零建置，设定用户为 `appuser`，执行 UID 为 `10001`；
  以 read-only filesystem、`tmpfs /tmp` 与 loopback-only host port 启动时，
  `/health` 回传 `{"status":"ok"}`。没有调用 live model，也不宣称输出质量。
- 全量 GitHub API 快照于 `2026-08-28T09:48:57Z` 重建并覆盖 260 个实际
  repo 引用；Stage 7 范例没有 hard error。全站仍有 16 个既有 redirect／
  license 错误，留给各自章节修正，没有被本层隐藏成通过。
- 第一次独立 review 以旧 fingerprint 挡下四项问题：共用模型指引把 Stage 3–7
  混成一个预设、whitespace-only stream 被当成成功、Observability 保存原始
  exception 讯息，以及 Debate docstring 宣称未被本例证明的 bias／稳定性效果。
  修正后必须建立新 fingerprint 并重新 review；旧 staged 状态不算 ACK。
- 第二次 review 又沿 repo 引用抓到三语 setup guide 还保留 `Stage 3+`／`$0/run`，
  以及英文／简中模型表把 `llama3.2:3b` 写成 `3+`。两组镜像与 contract 一并
  修正后，第二个 fingerprint 也作废，必须第三次 review 才能取得 ACK。
