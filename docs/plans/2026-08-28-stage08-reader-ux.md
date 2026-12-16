# Stage 08 Agent Interfaces 渐进式重整 Implementation Plan

> **For Codex:** REQUIRED SUB-SKILL: use verification-before-completion and execute this plan task-by-task in the dedicated Stage 08 worktree.

**Goal:** 把 Stage 08 从一页同时摊开的产品清单，整理成初学者能先选对介面、做安全小练习，再按需要展开 Computer Use、Browser Use、Sandbox 与 benchmark 细节的三语学习地图。

**Architecture:** 繁中是 canonical；先用测试锁住可见主线、八个核心词、旧锚点、21 笔资源与时效性事实，再重写繁中，最后建立 English 与简中语意镜像。所有高变动资料进入 90 天 freshness 契约；两组图只整理正文已先定义的关系，不承载价格、排行或版本号。

**Tech Stack:** Markdown、MkDocs Material、Python／pytest 内容契约、YAML reader-UX／freshness 规则、GitHub API repository snapshot、Image 2.0 三语图。

---

## 定位与边界

- 日期：2026-08-28 UTC。
- Branch：`codex/stage08-reader-ux-stack`。
- 基底：`codex/stage07-5-reader-ux-stack`（建立时为 `87a036fdf0a01befb9d40e5335c8b0ebebacba6a`）。
- 本层只处理 Stage 08 与直接相依的 glossary、DESIGN、测试、freshness、图片及 CHANGELOG。
- README、首页、PROGRESS、研究人员／开发者／教师／知识工作者路径留到全站连贯性 layer；本层只记录它们的后续需求，不混进 Stage 08 diff。
- 不新增章节型教科书或大型 executable example。依 repo 定位保留一页 roadmap、两个安全的小练习，深度实作导向 canonical quickstart／repo。
- 用户已同意把完成的小层逐步 push 并开 PR；未经再次明确同意，不合并、不删 branch、
  不清理 worktree。

## 基线诊断

| 指标 | 繁中 | English | 简中 |
|---|---:|---:|---:|
| 行数 | 547 | 547 | 547 |
| H2／H3 | 16／33 | 16／33 | 16／33 |
| Markdown 连结 | 89 | 89 | 89 |
| unique 外部 URL | 44 | 44 | 44 |
| `<details>` | 0 | 0 | 0 |
| 未展开可见字符 | 24,296 | 35,266 | 22,023 |

主要缺陷：

- 进入条件、六笔必读、产品排行榜、benchmark、sandbox 供应商、法律事件、四个练习、17 笔 Projects 与 Voice／VLA 全部同时可见，读者不知道第一步。
- `Agent Interface`、`Accessibility Tree`、`Approval Gate`、`Prompt Injection` 等关键词没有在第一次使用前用白话定义。
- Computer Use 与 Browser Use 被简化成“像素 vs DOM”，但现行 Browser Use 可同时用 accessibility tree、元素引用与像素回退；Computer Use 也不是模型直接控制真实电脑，应用程序仍负责执行动作。
- OpenAI 旧 `computer-use-preview` 已 deprecated；现行 GA 工具是 `computer`。官方同页不同段落仍出现不同模型例子，因此教材不把单一模型 ID 写成永久入口。
- Anthropic 现行 `computer_toolset_20260801` 与 `browser_toolset_20260801` 是 client toolsets；应用程序执行每个 call。Browser Use 是本章目前缺少的重要正式介面。
- OpenAI Agents SDK Sandbox Agents 仍是 Beta；Windows 应使用 Docker 或 hosted provider，不能把 Unix local client 当跨平台隔离方案。
- Gemini in Chrome 仍逐步开放，不能写成所有平台与所有用户已普遍可用。
- 既有练习要求直接碰 Excel、Slack、真实帐号，且以“没有 API”概括 Excel／Slack；不适合第一个安全练习。
- 固定 GitHub stars、`5／10 行`、`<90ms`、`唯一 GPU sandbox`、`Top 5`、`4 強`、固定平台／价钱及“首次／最强”结论都容易过期或缺乏可比较范围。
- OmniParser repo 是 CC-BY-4.0；现页三语共六处误写 Apache-2.0。`icon_detect_v3` 采 MIT 授权的 YOLOv9 实作，较早的 Ultralytics detectors 保留 AGPL，caption models 采 MIT；不能混成一种授权。
- Comet prompt injection 与 Amazon injunction 的时间、来源与范围被压成广泛结论；若保留，必须放进收合安全案例并说清楚程序状态与受保护帐户范围。
- 既有安全图把四种防护画成必然巢状，并把 output filter 与 destination allowlist 混在一起，需要重画。

## 可见主线

读者不展开任何选单时依序看到：

1. `🎯` 这关解决的问题：先选最小、最安全、最容易验证的介面，不是看到 GUI 就用 Computer Use。
2. `📌` 五个学习目标。
3. `🚪` 最短进入条件：已会 Stage 03 的 tool loop；Track A 只需会使用一个 agent，Track B 需能读短 Python。
4. `📚` 必修阅读标题与一句选路提醒；完整顺序放在关闭选单。
5. `🔑` 八个粗体核心词，先白话再保留正确术语：
   - **Agent Interface（Agent 操作介面）**：agent 用来看见、操作或执行工作的门。
   - **Browser Use（浏览器操作）**：工作都在网页内时，用页面结构、元素与必要的画面座标完成。
   - **Computer Use（电脑操作）**：工作跨桌面 app 时，看截图并提出滑鼠／键盘动作，由执行器真正操作。
   - **Sandbox（沙箱）**：把程序关在独立工作房间，限制它能看到与碰到的东西。
   - **Accessibility Tree（无障碍树）**：浏览器整理给辅助工具的页面文字、按钮与表单地图。
   - **Harness（执行框架）**：接收模型动作、执行、回传结果、限制轮数并留下纪录的外层程序。
   - **Approval Gate（批准闸门）**：付款、登入、删除或难以回复之前一定停下来问人。
   - **Prompt Injection（提示注入）**：网页里的坏指令假装成任务，想骗 agent 改变原本规则。
6. `🧭` 最小介面选择表与亮色三语图：
   - 只找／读公开资料 → Web Search／Fetch。
   - 任务只在网页内 → Browser Use。
   - 任务跨整个桌面 → Computer Use。
   - 要执行模型产生的 code／改档 → Sandbox。
   - 有正式 API／typed tool 时优先使用它，GUI 是必要时的 fallback，不是预设捷径。
7. `🛡️` 四道安全检查与重画图：隔离环境、范围 allowlist、重大动作 approval、结果／纪录验证。四道检查是并列责任，不画成错误的固定巢状架构。
8. `🛠` 两个可直接复制的安全练习：
   - Track A：在新浏览器 profile／隔离环境只开 `example.com`，回报 title、final URL 与 screenshot；不登入、不下载、不离开 allowlist，遇到要求即停。
   - Track B：复制一个小型 policy／executor 练习，对 domain、action 与 high-impact 动作做 allowlist／approval 检查，再以 assertions 验证拒绝路径。程序本身不连外、不碰真实帐户。
   - 每题保留 `$0` 本地路径与 API／受管环境可能另计费的预算提醒；不要求先建立空白文字档。
9. `🎯` 五笔可先选一笔的精选入口，以及直接可见的完整 21 笔五星资源表。
10. `✅` 短版自我检查与专门路径入口，不虚构尚不存在的 Stage 9。

## 预设收合

共 9 个 `<details markdown="1">`，全部预设关闭：

1. 时间、环境、进入条件与完整必修阅读顺序。
2. Computer Use 的 screenshot → action → executor → result loop、Anthropic／OpenAI 现行 tool shape 与 legacy migration。
3. OSWorld 1／2 benchmark discipline；保留 108 long-horizon workflows、约 1.6 小时 human median、特定 harness 的 tool-call 与 score，但不外推成模型永久排行。
4. Browser Use 深入：DOM、Accessibility Tree、element reference、pixel fallback、Playwright MCP、browser-use。
5. Sandbox 深入与小辞典：Container、microVM、Firecracker、gVisor、cold start、workspace、session、snapshot；说清楚隔离边界而不把供应商行销数字当通则。
6. Track A 的产品／操作路线与 availability 限制。
7. Track B 的 canonical quickstarts、executor 与 sandbox 路线；不放未验证或已过时的 SDK code。
8. Comet／indirect prompt injection／Amazon case study；区分 Brave research、Perplexity response、法院命令与目前程序状态。
9. Voice agents／VLA 作为未来介面方向；只给少量入口，不声称有 Stage 9。

所有旧 H2／H3 slug 先建立清单；被重新命名的 public deep link 以空 `<a id="...">` 落在对应的新可见标题或收合区前。glossary 现有四个 Stage 08 deep links 必须继续有效，并同步改掉“4 强／5 强／7 强”等过期描述。

## 事实来源与 freshness 契约

来源优先顺序：

1. 供应商正式产品／API 文件。
2. 供应商 release notes、官方 help center。
3. canonical GitHub repo、model／dataset card。
4. benchmark 首页、paper 与资料集。
5. 安全研究原文、当事人响应、法院文件；媒体只做线索，不证明产品现况。

三语使用同一 marker：

`<!-- freshness: canonical=stages/08-agent-interfaces.md; verified_on=2026-08-28; scope=computer-use,browser-use,sandboxes,availability,benchmarks,security; max_age_days=90 -->`

需锁定的现行事实：

- Anthropic `computer_toolset_20260801` 与 `browser_toolset_20260801` 是 client toolsets；应用程序执行每个 call。Computer Use 适合跨桌面，Browser Use 适合全部留在网页内的任务。
- OpenAI 新实作使用 GA `computer` tool；`computer-use-preview`／`computer_use_preview` 只能出现在明确的 deprecated／legacy migration 说明。
- OpenAI 官方 Computer Use 页不同段落可能使用不同模型例子；正文不把 model ID 写成介面定义，也不把当日 sample model 当永久推荐。
- OpenAI Sandbox Agents 保留 `Beta`，并说清楚 `SandboxAgent`、`Manifest`、`SandboxRunConfig`、workspace／session／snapshot 的分工。
- Gemini in Chrome 标为 gradual rollout／不是每位用户都可用；不把 Incognito、OS 或行动平台支援外推。
- OSWorld 2.0 数字一律附 benchmark、metric、step budget 与 model／harness 范围；不能拿旧 OSWorld 与 2.0 的百分比直接做能力上升／下降结论。
- OmniParser repo license 是 CC-BY-4.0；`icon_detect_v3` 采 MIT 授权的 YOLOv9 实作，较早的 Ultralytics detectors 保留 AGPL，caption models 采 MIT。
- `★ 108k`、`5 行`、`10 行`、`<90ms`、`唯一 GPU sandbox`、`Top 5`、`4 強`、`7 強`、`2026-05 snapshot` 与无范围的 `60% latency` 全部禁止或只能在有来源的历史限制句中出现。

编辑前已完成 2026-08-28 官方查证；staging 前重查同一组 URL。任何 availability、tool type、Beta／GA、license 或 benchmark 变动都使旧 review fingerprint 失效。

## 21 笔学习资源与评分

完整表固定五组 `5／5／4／5／2`；每组一个 `<tbody>`，分类使用 `<th scope="rowgroup" rowspan="N">`，栏位使用 `scope="col"`。三语 URL、顺序、限制与五星编辑评分一致；不显示 GitHub stars。

### 官方介面文件（5）

1. Anthropic Computer Use tool — ⭐⭐⭐⭐⭐。
2. Anthropic Browser Use tool — ⭐⭐⭐⭐⭐。
3. OpenAI Computer Use guide — ⭐⭐⭐⭐⭐。
4. OpenAI Agents SDK Sandbox guide — ⭐⭐⭐⭐（Beta）。
5. Google Chrome Help: Gemini in Chrome — ⭐⭐⭐（逐步开放）。

### Hands-on executor／framework（5）

6. `anthropics/claude-quickstarts` — ⭐⭐⭐⭐⭐；取代 redirect 的 `anthropic-quickstarts`。
7. `browser-use/browser-use` — ⭐⭐⭐⭐⭐。
8. `microsoft/playwright-mcp` — ⭐⭐⭐⭐⭐。
9. `trycua/cua` — ⭐⭐⭐⭐。
10. `bytedance/UI-TARS-desktop` — ⭐⭐⭐⭐。

### Sandbox／runtime（4）

11. `e2b-dev/E2B` — ⭐⭐⭐⭐⭐。
12. `cloudflare/sandbox-sdk` — ⭐⭐⭐⭐；Apache-2.0，Beta，API 在 v1.0 前可能改变。
13. Modal Sandboxes docs — ⭐⭐⭐⭐。
14. Vercel Sandbox docs — ⭐⭐⭐⭐。

### GUI parsing／benchmark／dataset（5）

15. `microsoft/OmniParser` — ⭐⭐⭐⭐；附 CC-BY-4.0／weights 授权边界。
16. OSWorld 2.0 — ⭐⭐⭐⭐⭐。
17. `xlang-ai/OSWorld` — ⭐⭐⭐⭐⭐。
18. `web-arena-x/webarena` — ⭐⭐⭐⭐。
19. `OSU-NLP-Group/Mind2Web` — ⭐⭐⭐⭐。

### 安全研究与响应（2）

20. Brave: indirect prompt injection systematic risk — ⭐⭐⭐⭐。
21. Perplexity BrowseSafe response — ⭐⭐⭐。

既有 Atlas、Dia、ColPali 不列为 Stage 08 现行核心推荐：Atlas 若确有停运资料只留历史说明；Dia 不是本章核心 agent interface；ColPali 是文件 retrieval，回到 Stage 06 较合适。这是位置校正，不是删除核心名词。

## 图片决策

使用 Image 2.0 分别产出繁中、English、简中，六个文件必须 bytes／hash 不同：

- 新增 `interface-choice-map.{png,en.png,zh-Hans.png}`：四条选路（Search／Fetch、Browser Use、Computer Use、Sandbox）加“正式 API 优先”提示。亮色、少字、不放型号与排行。
- 重画 `agent-guardrail-patterns.{png,en.png,zh-Hans.png}`：四道并列检查（isolate、allowlist、approval、verify／log），不再使用巢状盒子，也不把 output filter 等同 destination allowlist。
- 图前先有文字定义，图后有可搜寻的 localized caption；图不是唯一资讯来源。
- 更新 `resources/diagrams/locale-variant-prompts.md`，移除把旧 guardrail 图当正确语意样板的叙述，保留视觉 house style 指引。
- 生成后逐张用 original resolution 验收 CJK、英文、箭头、顺序、重复字与语意；不能只信生成工具回报。

## Task 1：先写失败的 Stage 08 内容契约

**Files:**

- Create: `scripts/test_stage08_content.py`
- Modify: `scripts/reader-ux-pages.yml`

**Steps:**

1. 从现有三语 headings 产生并人工核对 legacy anchor oracle。
2. 在新测试明列八个 core labels、21 组 URL／rating、五个 rowgroup、两组三语图、freshness marker 与禁止词。
3. 测试可见 section 顺序、核心词第一次可见使用粗体、两个 copy-ready exercises、四题标题与成果、Stage 7.5 返回连结、四道 guardrail、Stage 9 不存在、不准空引号 `""`／`“”`；直接执行 policy 范例，确认 mixed case、前后空白、未知 action、非 HTTPS、userinfo 与非 allowlist host 都采 fail-closed。
4. 测试 9 个 closed details、零个 `open`、完整资源表位于选单外、旧 anchor 仍落地、三语 external URL／resource rating 一致。
5. 测试现行事实：Anthropic toolsets、OpenAI `computer`／deprecated preview、Sandbox Beta、Gemini rollout、OmniParser weights 的逐模型授权、Cloudflare Sandbox SDK Beta／v1.0 前可能变更、OSWorld 2.0 范围。
6. 在 `reader-ux-pages.yml` 加入 Stage 08 ratchet；先设定目标可见字符 `5,500／9,000／5,600`，完成正文后只可向下收紧。
7. 执行 `python -m pytest scripts/test_stage08_content.py scripts/test_reader_ux.py -q`；预期 Stage 08 新契约因旧页结构而 FAIL，reader checker 自身测试保持 PASS。

## Task 2：重写繁中 canonical page

**Files:**

- Modify: `stages/08-agent-interfaces.md`
- Modify: `resources/glossary.md`

**Steps:**

1. 依可见主线重写页首、五个学习目标、八个核心词与 selector；先白话、后术语。
2. 建立两个安全、可直接复制的练习与预算提醒；不操作真实 Slack／Excel／帐户。
3. 把完整 Computer Use、Browser Use、Sandbox、benchmark、产品 availability、安全案例与 Voice／VLA 移入 9 个 closed details；完整资源表保持可见。
4. 写 21 笔真正 rowgroup 的 HTML resource table；合并重复“推荐工具”与“精选 Projects”。
5. 为旧 headings 加 explicit anchor aliases；同步更新 glossary 四个 Stage 08 link label／anchor。
6. 执行繁中专属 Stage 08 测试、strict anchors、`python scripts/check-reader-ux.py`；修到繁中主线能在不展开时完成 selector 与第一个练习。

## Task 3：建立 English 与简中语意镜像

**Files:**

- Modify: `stages/08-agent-interfaces.en.md`
- Modify: `stages/08-agent-interfaces.md`
- Modify: `resources/glossary.en.md`
- Modify: `resources/glossary.md`

**Steps:**

1. 以定稿繁中结构逐段建立 English，保留 exact product／API terms、数字、URL、ratings 与安全边界。
2. 以同一 canonical 结构建立简中，不做只换字的机械翻译；修正语序与专业用语。
3. 逐列比对 21 笔资源、五组 rowgroup、9 个 details、八个核心词、两个 exercises、legacy anchors 与 glossary links。
4. 执行 mirror parity、locale links、Hans／OpenCC、English CJK residual、Stage 08 tests；任何三语事实差异都回到正文修正。

## Task 4：产生并验收两组三语图

**Files:**

- Create: `resources/diagrams/interface-choice-map.png`
- Create: `resources/diagrams/interface-choice-map.en.png`
- Create: `resources/diagrams/interface-choice-map.zh-Hans.png`
- Modify: `resources/diagrams/agent-guardrail-patterns.png`
- Modify: `resources/diagrams/agent-guardrail-patterns.en.png`
- Modify: `resources/diagrams/agent-guardrail-patterns.zh-Hans.png`
- Modify: `resources/diagrams/locale-variant-prompts.md`

**Steps:**

1. 先读 imagegen skill，使用 Image 2.0 分别生成三语 choice map。
2. 分别重画三语 guardrail 图，不沿用错误巢状关系。
3. 逐张 original-resolution 人工验收并记录尺寸、SHA-256、文字语言与图中顺序。
4. 把 localized alt／caption 加入三语页，执行 image locale gate 与 Stage 08 image contracts。

## Task 5：加入 freshness、维护文件与 snapshot

**Files:**

- Modify: `scripts/freshness-models.yml`
- Modify: `scripts/repository-freshness-snapshot.json`
- Modify: `stages/DESIGN.md`
- Modify: `docs/TESTING_PLAN.md`
- Modify: `CHANGELOG.md`

**Steps:**

1. 新增 Stage 08 stale patterns：preview tool 无 legacy qualifier、Sandbox GA、Gemini blanket availability、OmniParser Apache、volatile stars／排行／行数／cold-start／GPU uniqueness。
2. 更新 DESIGN：Stage 08 可见主线、八核心词、两个安全练习、10 details、`5／5／4／5／2` 资源表、两组图与 90 天 freshness。
3. 更新 TESTING_PLAN 说清楚自动检查能证明什么，以及安全案例语意／法院范围仍需人工 review。
4. 以 GitHub API 重建 repository snapshot；断言新增／改名 repo 全被追踪、redirect 已消失、archive／owner／license 状态有记录。
5. 对最终 diff 写 CHANGELOG，不凭记忆；包含基线／结果数字、查核日、移动／历史化项目、OmniParser 修正与刻意未改 README／paths。

## Task 6：三层验证、review 与本地 commit

**Steps:**

1. staging 前重新查验所有高变动官方 URL；若资料变更，三语一起修正。
2. 执行机器 gate：
   - `git diff --check`
   - `python -m pytest scripts -q`
   - `python scripts/check-reader-ux.py`
   - strict anchors、anchor slug parity、mirror parity、locale links。
   - Hans／OpenCC、image locale、duplicate repositories、freshness strict、repository snapshot。
   - `python scripts/build-docs-tree.py`
   - `python -m mkdocs build`
3. 执行元素落脚审计：逐项确认旧 heading、17 个旧 resource／product、四个 exercises、两个安全 case、Voice／VLA、三语图与 glossary deep links 的新位置或移除理由。
4. 执行三语语意镜像 review：tool type、availability、Beta／GA、license、benchmark metric、numbers、ratings、safety instruction 不可漂移。
5. 逐档 `git add <path>`；将 staged file count 与冻结清单比较，记录 staged fingerprint。
6. 对稳定 staged diff 执行一次独立 `code-reviewer`。任何后续修改都必须重新跑受影响 gate、重新 stage、重新 review；禁止 `--no-verify`。
7. 使用单一 Stage 08 local commit：`content(stage8): choose safe agent interfaces progressively`。commit body 记录前后可见字符、details／resource／diagram 数、查核日、已知 strict-build warning debt、review fingerprint 与未 push／未 merge 边界。

## 验收标准

- 不展开时，读者能说出四种选路、完成 Track A 第一练习、知道四道安全检查。
- 八个核心词第一次可见使用粗体、有足够白话定义，且都在第一个练习前。
- Computer Use、Browser Use、Sandbox、DOM、Accessibility Tree、Container、microVM、Firecracker、gVisor、Harness、Approval Gate、Prompt Injection 等重要名词没有因精简而消失。
- 三语各 9 个 closed details，没有 `open`；包含完整资源表的可见字符依实测 ratchet 锁定。
- 21 笔资源、五组 `5／5／4／5／2`，`rowspan` 合计 21；URL、顺序、限制与评分三语一致，无 volatile star count。
- Anthropic Computer／Browser toolsets、OpenAI GA computer／deprecated preview、Sandbox Beta、Gemini rollout、OSWorld 2.0 metric 与 OmniParser license 全部正确且有官方来源。
- 旧 Stage 08 headings／glossary deep links 仍落地；没有虚构 Stage 9。
- 六张图为六个不同文件；三语各自引用自己的图，图中不承载时效性数字。
- 所有被移动／替换／历史化元素都有明确新位置或理由。
- 完整 tests、content gates、MkDocs build 与独立 review 通过后才可 commit。
- Final review 通过后，依用户授权 push 并建立以 Stage 07.5 branch 为 base 的 stacked PR；
  未经再次明确同意，不 merge 或清理 branch／worktree。

## 候选实作证据（review 前冻结）

- 后续依全站规则把完整资源表移出选单；三语各 9 个 closed details、0 个 `open`，
  四题标题、成果与旧深连结都留在可见主线。包含 21 笔资源的可见字符实测为
  `8,931／12,471／9,016`，对应 ratchet 为 `8,981／12,521／9,066`。
- 21 笔 URL／评分依 `5／5／4／5／2` 五个真正 rowgroup 排列；三语来源顺序一致。
- `interface-choice-map` 与重画的 `agent-guardrail-patterns` 共六张 `1672×941` PNG，
  六个 SHA-256 均不同，三语页各自引用自己的 locale 图。
- Stage 08／reader 契约 70 passed；全套 `python -m pytest scripts -q` 为 457 passed。
- strict anchors、anchor slug parity、mirror、locale、Hans、image、duplicate repo、freshness、
  reader UX、catalog counts 与 260-repo snapshot coverage 通过；MkDocs 三语 build 成功。
- GitHub API snapshot 于 `2026-08-28T13:10:44Z` 重建。Stage 08 引用的 12 个 repo 均 verified、
  未封存、无 redirect；全站另有 9 个其他章节既有 canonical redirect，留给最终整合层。
- Stage template 的 REQUIRED sections 通过；Stage 06／07／08 仍有不阻挡的自然命名 EXPECTED warnings。
- Stage 08 专属契约为 27 passed；`python -m pytest scripts -q` 为 462 passed。三语 MkDocs
  build 均为 exit 0，既有全站 nav／locale warning 未在本层扩大。
- 全站 527 个 URL 的额外人工扫描发现 Stage 06 三语沿用的 Chroma 旧网址已成 404；
  官方新入口已确认为 `https://docs.trychroma.com/docs/overview/getting-started`。这不是
  Stage 08 新增连结，依小型可回溯 PR 原则留给下一个独立 stacked link-fix，不混进本层。
- 最终 staged diff 取得独立 reviewer ACK 后才 commit、push 与建立 stacked PR；`main`、
  上游 branch 与既有 PR 不直接修改，也不在本层 merge 或清理。
