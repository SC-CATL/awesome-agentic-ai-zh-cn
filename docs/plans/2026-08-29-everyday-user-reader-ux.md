# 日常用户路线渐进式重整 Implementation Plan

**Goal:** 让没有写程序经验的读者，先安全完成一个日常 AI 任务，再分清聊天介面、App／Connector、CLI Agent 与 Local LLM Runtime；不再把它们误认成同一条升级阶梯。

**Architecture:** 保留三语档名与主要旧锚点，移除线性 Tier 阶梯，改成“按工作选四扇门”。繁中先定稿，英语与简中只做语意镜像。必要阅读、精选工具及 15 笔资源表直接可见；帐号／资料／费用、CLI／本地进阶步骤、替代方案／排错预设收合。

**Stack boundary:** 在 `codex/everyday-user-reader-ux-stack` 工作，base 固定为知识工作者 PR #179 的 head `2d6500d6`。只开 stacked PR；未经用户明确同意，不合并、不 retarget、不清 branch／worktree。

## 一、已确认的问题

1. 三语页面目前都是 `0` 个 `<details>`，第一次打开就看到完整工具墙。
2. `Tier 0 → Desktop → CLI → Local LLM` 把四种不同身分误写成同一条升级路线。
3. 必修阅读在大量工具之后才出现；繁中／简中有三笔，英文只有两笔。
4. `runoob.com` 是一般首页，不是 ChatGPT 官方教学；旧 OpenAI／Anthropic prompt URL 已重新导向开发者文件。
5. 页面保存 `103k+`、`115k+`、`138k+` 等 GitHub stars，以及半小时、半天、1–2 天等易失真估算。
6. `Perplexity 每個答案都有引用`、`Claude 比較不瞎掰`、`ChatGPT 生態最廣`、`Claude Code 最容易上手` 都是没有足够证据的比较结论。
7. `Claude Desktop 是 MCP 入口` 已过度简化：Anthropic 现行把 remote connectors 与本机 desktop extensions 分开，支援 surface 也不同。
8. Ollama 与 LM Studio 都能使用云端功能；只写“本地 = 资料一定不出机器”不正确。
9. 第一个隐私示例使用医疗／法律／财务笔记，会把高风险任务放在初学者入口。
10. CLI Agent 的 permission、diff、preview、sandbox 与人工批准没有在第一个相关动作前说清楚。

## 二、读者可见主线

不展开任何选单时，依序看到：

1. `📌 這條路幫你做什麼`：不写 code 也能开始；AI 先产生草稿，人最后检查。
2. `🎯 四個學習目標`：写清楚要求、分清四种入口、保护资料、查证输出。
3. `🧩 九個核心詞`：**Prompt**、**Source**、**Private Data**、**Hallucination**、**Human Review**、**App／Connector**、**CLI Agent**、**Local LLM／Runtime**、**Approval Gate**。
4. `🛠 第一個練習`：直接复制一个 prompt，整理虚构讯息；输出 `Draft | Facts copied | Needs confirmation`，不得猜测、不得传送。
5. `🚪 按工作選四扇門`：聊天介面、App／Connector、CLI Agent、本地模型执行环境。
6. `📚 必修閱讀`：六个官方入口，先学 prompt、资料与 permission。
7. `⭐ 精選 Projects 與學習資源`：15 笔可见、五星编辑评分、真正 HTML `rowspan`。
8. `✅ 完成條件與下一站`：能说出四种入口的差别，知道何时要人工确认，再选 Stage 2、Track A 或知识工作者路线。

## 三、三个预设收合区

1. `帳號、資料、權限與費用`：方案／地区／workspace 可用性、资料政策、连接外部服务前要看的 permission。
2. `CLI Agent 與本地模型進階步驟`：preview／dry-run、限定资料夹、diff、approval；Ollama local-only 与 LM Studio offline 边界。
3. `更多流程、替代方案與疑難排解`：语言练习、周记、批次文件、常见错误；不把医疗／法律／投资决策当新手模板。

全部使用 `<details markdown="1">`，不得有 `open`。必要安全警告不得只存在于收合区。

## 四、四扇门的固定定义

| 入口 | 五岁也懂的说法 | 正确边界 |
|---|---|---|
| **Chat surface** | 打开一个对话框，请它先帮你写草稿 | 适合单次询问；仍要查来源，不能假设回答正确 |
| **App／Connector** | 帮聊天工具开一扇通往其他服务的门 | 能读或操作什么取决于产品、方案、地区、workspace 与原服务权限；写入动作先确认 |
| **CLI Agent** | 在终端机里工作的助手 | 可能读写文件、执行命令；先限定资料夹、看 preview／diff、再人工批准 |
| **Local LLM／Runtime** | 模型在自己的电脑里跑 | Runtime 不是聊天 App，也不是 CLI Agent；启用 cloud model、web search 或 cloud API 后，相关资料仍会离开装置 |

固定句：**这四扇门不是等级。需要哪一扇才开哪一扇。**

## 五、第一个可复制练习

输入使用虚构讯息，例如：

```text
來源訊息：
「小安說星期五前會把海報草稿交給小美。活動日期是 9 月 12 日。訊息沒有寫交付時間。」

請幫我寫一段簡短提醒。只能使用來源訊息裡的事實，不要猜。
請輸出：
1. Draft
2. Facts copied
3. Needs confirmation

不要替我傳送訊息。
```

完成检查：人要逐项对照 Source；没有时间就放进 `Needs confirmation`，不能自行补上。

## 六、必修阅读（直接可见）

1. OpenAI — Prompt engineering best practices for ChatGPT
   `https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively`
2. Anthropic — Get started with Claude
   `https://support.claude.com/en/articles/8114491-get-started-with-claude`
3. OpenAI — Apps in ChatGPT
   `https://help.openai.com/en/articles/11487775-connectors-in`
4. Anthropic — When to use desktop and web connectors
   `https://support.claude.com/en/articles/11725091-when-to-use-desktop-and-web-connectors`
5. Google — Gemini Apps Privacy Hub
   `https://support.google.com/gemini/answer/13594961?hl=en`
6. Ollama FAQ
   `https://docs.ollama.com/faq`

## 七、15 笔可见资源表

固定 rowgroups：`4／4／4／2／1`。

### 聊天介面（4）

1. `https://claude.ai` ⭐⭐⭐⭐⭐
2. `https://chatgpt.com` ⭐⭐⭐⭐⭐
3. `https://gemini.google.com` ⭐⭐⭐⭐
4. `https://perplexity.ai` ⭐⭐⭐⭐

### 官方入门与安全指南（4）

5. `https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively` ⭐⭐⭐⭐⭐
6. `https://support.claude.com/en/articles/8114491-get-started-with-claude` ⭐⭐⭐⭐⭐
7. `https://help.openai.com/en/articles/11487775-connectors-in` ⭐⭐⭐⭐⭐
8. `https://support.google.com/gemini/answer/13594961?hl=en` ⭐⭐⭐⭐⭐

### CLI Agent（4）

9. `https://github.com/anthropics/claude-code` ⭐⭐⭐⭐⭐
10. `https://github.com/openai/codex` ⭐⭐⭐⭐⭐
11. `https://github.com/anomalyco/opencode` ⭐⭐⭐⭐⭐
12. `https://github.com/google-gemini/gemini-cli` ⭐⭐⭐⭐

### Local LLM Runtime（2）

13. `https://github.com/ollama/ollama` ⭐⭐⭐⭐⭐
14. `https://lmstudio.ai/` ⭐⭐⭐⭐

### Prompt 素材（1）

15. `https://github.com/f/prompts.chat` ⭐⭐⭐⭐

每列固定栏位：`分類｜入口／專案｜它是什麼｜適合做什麼｜狀態／授權｜先知道的限制｜編輯評分`。分类以每个 `<tbody>` 第一列真正 `scope="rowgroup" rowspan="N"` 合并，不重复、不留空格。

## 八、官方事实包（2026-08-29 UTC）

- OpenAI 已将 ChatGPT connectors 改称 Apps；功能、方案、地区、workspace 与管理员设定会影响可用性。来源：Apps in ChatGPT。
- Anthropic 的 remote connectors 适合云端服务；desktop extensions 适合本机 app／文件，支援 surface 不同。来源：Anthropic connector guide。
- Google Connected Apps 可能涉及 email、files、events、location 与敏感资料；使用前要看 activity、review 与第三方政策。来源：Gemini Privacy Hub。
- Ollama 本机 run 不会被 Ollama 看见，但 cloud models 与 web search 是云端功能；需要纯 local 时使用官方 local-only 设定。来源：Ollama FAQ／Cloud docs。
- LM Studio 已下载的 local model、chat、文件与 local server 可以 offline；model search、download、update、cloud models 与 web search 仍需要网络或云端处理。来源：LM Studio offline／privacy docs。
- Gemini CLI 的修改工具会要求批准并显示 command／diff；sandbox 降低风险但不消除风险。来源：Gemini CLI tools／sandbox docs。
- OpenCode 可以对 edit、bash、external directory 设 ask／allow／deny；provider 要透过 API key、OAuth 或环境设定连接，不能简化成“self-host 就能免费使用任何模型”。来源：OpenCode agents／providers docs。

## 九、禁止重新出现的说法

- GitHub stars 数字与固定安装／学习时间。
- `90% 的場景`、`免付費`、`最容易上手`、`最大生態`、`較不瞎掰`、`每個答案都有引用`。
- `Claude Desktop 是 MCP 的入口` 或 `Desktop App 是 Web App 的升級版`。
- `本地模型一定離線／一定不送雲`。
- `81+ MCP server` 等固定 catalog 数量。
- 把医疗、法律或投资判断当成新手的第一个工作流。
- `runoob.com` 与已重新导向的旧 prompt-engineering URL。

## 十、深连结与三语契约

保留下列语意入口的 compatibility anchors，放在最接近的新 heading 旁：使用情境、起步选层、精选 Projects、必修阅读、可建立流程、层级建议、社群备注；英语与简中使用各自既有 slug。三语保持相同 URL、顺序、评分、状态、授权、安全限制、三个 details 与 `2026-08-29` freshness marker。

## 十一、测试与执行顺序

1. 先在 `scripts/test_role_paths.py` 与 `scripts/reader-ux-pages.yml` 写会失败的 everyday-user contract。
2. 只改繁中 canonical，跑 targeted test、reader-UX、anchors。
3. 繁中定形后更新英语与简中，逐栏做语意镜像。
4. 更新 `branches/DESIGN.md`、`docs/TESTING_PLAN.md` 与 `CHANGELOG.md`。
5. 依序执行：`git diff --check`、reader UX、strict anchors、slug parity、mirror、locale links、Hans、image locale、duplicate repos、strict freshness、targeted pytest、full `scripts` pytest、docs tree、三语 MkDocs build。
6. 逐档 stage，冻结 staged path count 与 `git write-tree` fingerprint。
7. 对最终 staged diff 执行一次独立 `code-reviewer`；任何 byte 改变使 ACK 失效。
8. Commit：`content(everyday): make the safe starting path clear`。
9. Push 并开 stacked PR；等所有 checks 绿灯，保持未合并供用户检查。

## 十二、验收标准

- 不展开 details 也能完成第一题并选对入口。
- 读者能用一句话分清 Chat surface、App／Connector、CLI Agent、Local LLM Runtime。
- 九个核心词在第一题前粗体定义，没有因精简而消失。
- 必修阅读、精选 Projects、15 笔资源与五星评分全部直接可见。
- 资源表为 `4／4／4／2／1` 五组真正合并栏位。
- 三语恰有三个预设关闭 details，URL／数字／权限／安全说法一致。
- 没有 stars、固定时间、旧 catalog 数量、无来源排名、过度隐私承诺或高风险新手流程。
- Stacked PR clean、checks 绿灯、独立 reviewer ACK，且未自行合并。
