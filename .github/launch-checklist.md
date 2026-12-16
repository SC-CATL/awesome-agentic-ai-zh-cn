# Launch checklist

> 这份是 maintainer 内部用的——repo 从 Phase 5 ship 到开始**主动推广**前要走完的一次性步骤。

---

## ✅ Pre-launch（已完成）

- [x] Phase 1–5 初版内容 ship（当时快照：134 entries、style guide、walkthrough、Mermaid 图）
- [x] `.github/` issue + PR template
- [x] `resources/style-guide.md` 繁中 + 简中 + 英文
- [x] Required PR gate、连结检查与 repository freshness 检查可跑
- [x] CI 检查三语镜像、用词、连结、易变资讯、图片与测试；Content Health 定期整理证据，不自动合并正文

## 🟡 Pre-launch（一次性手动 setup）

- [x] **GitHub Pages**：Source 已使用 **GitHub Actions**；`.github/workflows/docs.yml` 推 main 会 build mkdocs（`/`）+ mdBook（`/book/`），由单一 workflow 部署到 `https://wenyuchiou.github.io/awesome-agentic-ai-zh/`
- [ ] **GitHub Discussions**：repo Settings → Features → enable Discussions
  - Categories 建议：
    - 🙋 Q&A — 学习问题
    - 💡 Project nominations — 推荐新 project（先讨论再 PR）
    - 📚 Stage discussion — 每个 stage 一个 thread
    - 🎯 Show & tell — 走完 stage 的人 share 自己的成果
- [x] **`release` Environment**：已建立并要求 `WenyuChiou` 人工批准；workflow 也会在缺少 required reviewer 时 fail closed
- [ ] **Calendar Release**：使用 `vYYYY.MM.DD`（同日第二版加 `-2`）；一个 Release 同时放三语 notes，不产生或附上 PDF；核对 tag、main SHA 与文件站部署

## 🟢 Soft launch（小范围宣传）

- [ ] 跟 `WenyuChiou` 朋友圈分享（内测）
- [ ] 修 1-2 轮内测回馈（issue 处理）

## 🚀 Public launch（推广）

### 提交到中文社群 awesome list

- [ ] [`AiHubCN/Awesome-Chinese-LLM`](https://github.com/AiHubCN/Awesome-Chinese-LLM) — 开 PR 加进 catalog（教学资源 / 学习路线 section）
- [ ] [`WangRongsheng/awesome-LLM-resources`](https://github.com/WangRongsheng/awesome-LLM-resources) — 开 PR
- [ ] [`hesreallyhim/awesome-claude-code`](https://github.com/hesreallyhim/awesome-claude-code) — 开 PR（learning resources）
- [ ] [`travisvn/awesome-claude-skills`](https://github.com/travisvn/awesome-claude-skills) — 开 PR（learning resources）

> 📡 **Channel partner outreach**：完整 outreach 计划（8 个目标 × 3 种 pitch 变体 + 1-2 sends/day pacing）跟追踪 matrix 在 [`.github/channel-partners.md`](channel-partners.md)。各 target 的 pitch 草稿在 [`.github/outreach/<slug>.md`](outreach/)。

### 写 launch 文章

- [ ] **Threads 短版**（2-3 则）— 重点：134 个 project、跨 stage walkthrough、诚实时程
- [ ] **dev.to 长版**（一篇 1000-1500 字）— 写“为什么平铺 awesome 不够用、结构化路线怎么做”
- [ ] （选）**个人部落格** — 同样内容深度版

### 中文 LLM 社群

- [ ] Datawhale 微信社群（如果有 zh-TW 受众）
- [ ] Hacker News（zh-TW 故事性够强的话）
- [ ] r/LocalLLaMA、r/MachineLearning（看 reddit 接受度）

## 🔁 Post-launch（持续）

这份是**参考节奏，不是 SLA**——能做就做、忙起来放着也没关系。社群开放型 repo 不需要强制定期维护。

- 有空时：review issue / 合并 PR
- 自动证据：Content Health 每周查连结与 repository 状态，每月再查模型／产品 freshness；不自动改写或合并教材
- 想做的时候：加几个新 entry、清掉几个 archived repo
- 不必排定期程：phase milestone、新增 branch 等大改——有 traction 讯号再做

---

## 📊 成功指标（不是目标、是讯号）

排序大致按 fingerprint 强度——前面比后面更可靠。

1. **每月新 issue / PR 数量**（活跃社群讯号）
2. **stage maintainer 自荐数**（深度 engagement）
3. **被引用 / 被收录到其他 awesome list 数**
4. **Star 数**（弱讯号，容易被刷；只看趋势、不看绝对值）

---

## 不该做的（deliberate "no"s）

- ❌ 为了上热门就刷 SEO 关键字
- ❌ 为了 star 数加 low-quality entry
- ❌ 把 PR 合进 main 而不 review（即使是 typo 也要 review）
- ❌ 自家 repo 重新加回 catalog（先前刻意移除）
- ❌ 接 sponsor / affiliate link（会影响推荐独立性）
