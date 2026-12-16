# Testing Status — 诚实揭露

> 这份是给 maintainer / 第一个跑各个 build 的人看的。**诚实地说明哪些 code 真的跑过、哪些只是 syntax check、哪些完全没测**。

历史执行纪录基准：2026-08-31。发布规则更新：2026-10-29。

**目前发布方式**：正式 Release 只包含繁体中文、简体中文与英文说明，不产生或附上 PDF。下列旧表格保留当时验证纪录；其中 PDF candidate／附件待办已由本规则取代。手动 PDF 汇出工具保留，独立于 Release。

---

## ✅ 真的跑过、有观察输出

| 项目 | 状态 | 证据 |
|---|---|---|
| `scripts/refresh-stars.py` | ✅ Verified | 19 组单元测试绿 + **7 个突变全部被杀**（还原 no-op 防呆 / 重试 / `FETCH_GONE` 三态 / 算绘比对 / 越界检查，各自都会让测试 FAIL）。2026-08-10 实跑：275 repos、drift 0 / prose-drift 0 / not-found 0 / could-not-query 0、exit 0，`--threshold 5` 与 CI 用的 `--threshold 50` 两种参数都跑过。**反向也验过**：把 `stages/08` 英文版改回旧星数后，同一道指令报 5 笔、exit 1（确认它真的会抓，不是刚好没东西可报）。此列原本写“在 main 上跑过 N 次”，那个 N 是没填完的占位字 |
| `scripts/pr-link-audit.py` | ✅ Verified | unit tests 绿 + offline `--diff-file` smoke；live `gh api` 正确 flag 了 archived LangServe（★/license/pushed 都对证过）。2026-09-19 加入新第三方 GitHub repo 至少 1,000 stars 的提示与 999／1,000 边界测试；工具维持初评，不会自动核准、合并或判定官方来源例外 |
| `.github/workflows/pr-link-audit.yml` | 🗃️ Retired | 历史证据保留：PR #68（throwaway、已关）曾验证首发 POST、后续 sticky PATCH、archived／stale／no-license 判断与 fork read-only 边界。此 workflow 于 2026-08-31 移除；修改过的连结与 repository 事实改由每个 PR 都会出现的 `Required / pr-gate` 唯读检查。 |
| `scripts/check-links.py --fast` | ✅ Verified | 跑过 120 GitHub URLs 全 OK |
| `gh api` repo 元资料抓取 | ✅ Verified | 152 个 entry 的 stars / license / pushed 都对证过至少一次 |
| Mermaid syntax | ✅ Verified | GitHub 上 render 看过正确（README hero） |
| CI banned-words / overclaim grep | ✅ Verified | 用相同 grep 逻辑本地跑过，0 violations；并已在真 CI 上验证——run 30870625764 抓到一个真实违规、修掉后 30871055350 转绿 |
| `.github/workflows/lint.yml` | ✅ Verified | ubuntu runner 上实跑：`pull_request` 15 次、`workflow_dispatch` 5 次、`schedule` 3 次、`push` 2 次。run 30870625764 实际拦下一个 overclaim 违规（真阳性），30871055350 / 30875518687 / 30892735021 / 30892855033 / 30915746076 全绿。**至今未观察到与本地 git-bash 的 grep 行为差异**（同一 corpus 两边都绿，该次 overclaim 两边都抓到）——是观察到一致，不是已证明等价。2026-08-04 起无 paths 过滤，每个 PR 与每次 push 到 main 都会跑 |
| `.github/workflows/anchor-validator.yml` | ✅ Verified | ubuntu runner 上实跑：`pull_request` 12 次、`schedule` 3 次、`workflow_dispatch` 1 次，全绿。2026-08-04 起移除 paths 过滤并加上 `push: [main]`，每个 PR 与每次 push 到 main 都会跑（push 侧尚未累积执行纪录） |
| `.github/workflows/stage-template-check.yml` | ✅ Verified | ubuntu runner 上实跑：`pull_request` 7 次、`workflow_dispatch` 3 次。run 25934104948（2026-05-15、sha d278caf）失败过一次，但那是 **false positive**——stage 07.5 是 reading-map 章、依设计就没有 REQUIRED sections（失败当时的 sha d278caf 上 README 已标“（reading map）”“1 周（不写 code）”），53e723d 把 `07.5-` 加进 `SKIP_STAGES` 之后 25934453808 转绿。**所以这个 gate 至今没拦下过真实的 template 违规**；其余 9 次全绿。2026-08-04 起移除 paths 过滤并补上 `push: [main]` 与每月 cron——三个 gate 里原本只有它连 schedule 都没有（push / schedule 侧尚未累积执行纪录） |
| 三语 PDF builder 与 manifest | ✅ Verified（2026-08-31，本机 Ubuntu 24.04 container） | `release/pages.yml` 的 28 个入口 × 3 语言、H1 与外部 URL 集合通过；Pandoc 3.1.3 + WeasyPrint 61.1 真正产生繁中 `26,887,670` bytes、简中 `26,200,059` bytes、英文 `25,944,123` bytes。Poppler 抽字确认每份都有 28 个 heading；英文正文 580,786 个抽出字符中有 241 个 CJK 字符，低于未翻译正文 gate。人工抽样封面、Stage 0、Stage 5、Stage 7.5／表格与完成卡，CJK、表格、星等、程序码与页码可读；远端 badge／contributors 装饰图不进 PDF，本地教学 PNG 保留。完整三语 GitHub Actions candidate 与所有页面逐页目视仍留给第一次 `release.yml` run |
| `walkthroughs/…7-steps.md` Stage 1-6 的 Python（6 个 block）| ✅ Verified（2026-08-04） | 抽成文件后在干净 venv（Python 3.14 + anthropic 0.120.2 / langgraph 1.2.10 / langchain-core 1.5.3 / chromadb 1.5.9）逐一执行，`Anthropic` 与 `requests` 以 mock 拦截（**未用 API key、未产生费用**）。抓到并修好 4 个缺陷：① Stage 6 的 memory 实测 `count=0`（空 DB 时提前 return，`store_paper` 从未被调用；加上 id 写死 `"..."`，而 `add()` 遇重复 id 会静默忽略）；② `compare_with_memory` 读 `messages[-1]`，但那是 `reflect` 的判定讯息不是摘要——实测三篇论文存进去的文件**完全相同**（都是 `[Reviewer 判定: PASS]`）；③ 它回传的 `comparison` 被 LangGraph 丢掉（`State` 没宣告）；④ `import step2` 就送出一次真实 API 调用。修后实测：存进去的是各自的摘要、`count` 1→2→3、`comparison` 保留、被 import 的 4 个文件 0 次调用。三语 27 个 block 现在都能 `ast.parse` |
| `walkthroughs/…7-steps.md` Stage 7 的 Python（3 个 block）| ✅ Verified（2026-08-10） | **7.1 `eval_provider`**：`call_api()` 回传 `{'output': …}`。**7.2 `step7_observability`**：原本 import 失败（`observe` 在 langfuse **3.0** 就移到套件顶层，只有 2.x 用 `langfuse.decorators`；实测 2.60.10 / 3.0.0 / 4.14.2 三版确认），改掉 import path 后 ✅，`@observe(name=…)` 的用法在 4.14.2 未变（已查 signature）。**7.3 `main.py`**：装了 fastapi 0.141.1 / uvicorn 0.52.1 / pydantic 2.13.4 后实跑——`TestClient` 打 `POST /summarize` 回 **HTTP 200** 与 `{'summary': …}`，缺栏位回 **HTTP 422**（pydantic 验证）。至此 **9 个 block 全部执行过** |

---

## ⚠️ 只做了 syntax check / 配置 validation，没实际 end-to-end 跑

| 项目 | 状态 | 缺什么 |
|---|---|---|
| `.github/workflows/release.yml` | ⚠️ actionlint／permissions／workflow unit 已验证 | 只有 `publish` job 有局部 `contents: write`，并在 `release` Environment 后才执行；仍需第一次真实 workflow run 验证 apt 套件、artifact 路径、Draft → publish 与三份附件 |
| `scripts/build-mdbook.sh` | ⚠️ Bash syntax OK | 跑过一次但 mdbook-mermaid 失败（已 fix 但没重跑验证） |
| `.github/workflows/docs.yml` | ⚠️ YAML valid · 本机 mkdocs build 绿 | 统一 Pages workflow（mkdocs `/` + mdBook `/book/`，取代已删除的 deploy-book.yml）。mdBook 子路径 base-url 尚未在 CI 端到端验证（首次 deploy 后需实测 `/book/` 资产） |
| `book.toml` mdBook 设定 | ⚠️ TOML valid | 没实际 build 过完整 site |

---

## ❌ 完全没测（design / template，等实际使用才会发现问题）

| 项目 | 为什么没测 |
|---|---|
| 三语 PDF 的全页视觉质量 | 已抽样封面、Stage 0、Stage 5、Stage 7.5／表格与完成卡；正式 candidate 仍需逐份检查目录、CJK 字形、图片和分页。`pdftotext` gate 只证明页面与文字存在，不会假装能判断美感 |
| GitHub Pages 上的 mdBook hosted 版 | repo Settings 还没切到 GitHub Actions source（user 手动步骤） |
| 第一个三语 PDF release | 工具与人工关卡已建立，仍需完成第一次 candidate run 和 `release` Environment 批准 |
| `.github/launch-checklist.md` 内所有“启用 Discussions / 提交到 awesome lists / 写 launch posts”项目 | 全部还没做 |

---

## 对社群贡献者的建议

如果你是第一个真的要跑某个 build / workflow 的人：

1. **正式发布**：手动启动 `Trilingual Release`；确认三语 notes、内容健康报告、锁定的 main SHA 与空附件清单，再批准 `release` Environment。流程不提供 PDF 开关。
2. **预览书本版**：依[建置说明](../scripts/README.md)准备 Python 和 mdBook，再用 `bash scripts/build-mdbook.sh --serve` 开启本机预览。
3. **试 walkthrough 的 Python**：建议用一个全新环境（venv），照 Stage 0 的一次性 install 跑完，遇到任何 import / API 不符的，**请开 issue + PR**——因为这就是“第一手实测”价值最高的时刻
4. **触发 CI lint workflow**：开个 throwaway PR 改 `stages/01-llm-basics.md`，故意加 `教程` 这个禁用词，看 banned-words job 有没有正常 fail。如果没抓到，调整 grep 逻辑
5. **Deploy book 第一次**：repo Settings → Pages → Source: GitHub Actions，然后 push 一次 commit 让 workflow 跑。看 Actions tab 看结果

---

## 为什么 maintainer 没全部 test

老实说：

- **三语 PDF 工具链（历史；现为手动汇出）**：使用 Pandoc + WeasyPrint + Poppler + Noto CJK，已退出 Release gate。2026-08-31 已用 Ubuntu 24.04 容器实际产生繁中／简中／英文三份 PDF，逐份抽字验证 28 个正文页面；第一次 GitHub Actions candidate run 仍须下载三份 artifact 做最后目视检查
- ~~**AI walkthrough 的 LangGraph / Chroma 等套件**：版本日新月异…所以选择用“对着官方 API 文件写”的策略~~——**Stage 1-6 已不成立**（2026-08-04 实跑，见上表）。版本会过期这件事本身仍然成立：这次就抓到 `create_react_agent` 已被 LangGraph V1.0 标记弃用、`langfuse.decorators` 已移除
- **CI workflow**：~~在真 PR 上才会触发；没第一个外部 PR 之前看不出来~~——**已不成立**（2026-08-04）。三个 gate（`lint` / `anchor-validator` / `stage-template-check`）都已在真实 PR 上跑过，且同日移除 paths 过滤、三个都补上 `push: [main]`，所以**每个 PR 与每次直接推 main 都会触发**——后者是 2026-06-07 → 08-04 的 109 个 commit 里的 95 个。`lint.yml` 的 push 侧已有实际执行纪录；另外两个的 push trigger 是当天才加的，尚未累积纪录

这份 repo 是 **“ship-able skeleton”**——所有结构都对、所有 metadata 都验证过、所有 prose 都过 review，但**第一次实际跑 build / deploy / walkthrough 还是会发现坑**。

第一个踩到坑的人请开 issue + PR——这正是社群协作的价值所在。

---

## 修这份 testing status

每次跑过某个项目后，把上面表格的 ⚠️ 改成 ✅ 并补“证据”栏。
真实“跑过 + 有 observable output”才算 ✅，“我觉得 OK”不算。
