# 仓库新鲜度校验实现计划

**目标：** 检查每一个 GitHub 仓库链接，同时不假装仅凭仓库活跃度就能证明其所在课程内容是正确的。

**交付方式：** 在读者体验基础合并之后、Stage 02 开始之前，以一个独立 PR `codex/repository-freshness-gate` 交付。该 PR 必须能够独立回滚，且不得改写章节内容。

## 当前覆盖范围与缺口

仓库已有三项有用的组件：

- `check-links.py` 执行定时的 URL 探测。
- `refresh-stars.py` 与 `weekly-catalog-refresh.yml` 维护易变的星标数标签。
- `pr-link-audit.py` 报告新增仓库链接的元数据。

它们留下了四个缺口：

1. PR 审计仅供参考，会跳过 fork PR，并且只检查新增的仓库。
2. 定时快速扫描只证明可达性，并不验证归档状态、仓库迁移、许可证、发布版本，或与正文声明的一致性。
3. 没有一份持久清单来显示每个唯一仓库上一次验证的时间。
4. 一次成功的 API 调用之后，正文仍可能过时，例如把一个已归档项目称为活跃项目。

## 证据模型

生成一份以 小写 `owner/repo` 为键的快照。每条记录保存：

- 规范的 `html_url`，以及原始 slug 是否发生重定向；
- `archived`、`disabled`、可见性、默认分支、SPDX 许可证；
- `pushed_at`、最新发布标签及发布日期（若存在）；
- 每个 Markdown 文件加上总引用次数。行号在各报告中即时计算，而非存储，这样插入一个段落就不会重写数百条本未变化的快照行；
- `checked_at`、HTTP/API 结果，以及显式的 `verified`、`unverified` 或 `missing` 状态。

不要存储认证数据或原始 API 响应头。查询前先去重，确保同一仓库每次运行只抓取一次。

## 两种执行模式

### 拉取请求模式

- 扫描新增或变更的 Markdown 行中的仓库链接。
- 对未变化的仓库复用基线快照。
- 只拦截硬性的、可操作的矛盾：仓库缺失或私有、规范 slug 已变更但链接未反映、已归档仓库被描述为活跃/当前，或显式的 SPDX 许可证声明与 API 元数据不符。
- 将陈旧、无发布版本以及 `NOASSERTION` 报告为审查项，而非自动删除。
- 支持 fork PR：使用只读分析任务；发布置顶评论为可选，且必须与不可信检出代码的执行分离开来。

### 定时全量模式

- 以有界并发和已认证的 API 请求查询每一个唯一的 GitHub 仓库链接。
- 遵守速率限制响应头，并在可行时使用条件请求或先前的快照。
- 将 JSON 清单与 Markdown 摘要作为工作流构件上传。
- 针对硬性失败开启或更新一个跟踪 issue；不要每周创建重复 issue。
- 当 GitHub 不可用时保留上一次验证过的快照。网络失败记为 `unverified`，绝不是 `healthy`。

## 声明校验边界

机器可核验的仓库事实包括归档状态、规范 slug、许可证元数据、推送日期、发布版本和可达性。它们**不**证明教学质量、API 行为、模型价格、上下文长度、产品可用性，也不证明一个旧而稳定的项目是否仍然有用。

对于这些声明，每个迁移后的章节都保留一份官方来源事实包，附带 ISO 验证日期。章节审查在暂存前立即对照三种语言比较事实包。定时过期会产生警告；直接矛盾则会拦截相关 PR。

## 计划涉及的文件

- 创建 `scripts/check-repository-freshness.py`。
- 创建 `scripts/test_repository_freshness.py`。
- 创建 `scripts/repository-freshness-snapshot.json`。
- 修改 `scripts/pr-link-audit.py`，共享 URL 规范化与分类规则。
- 修改 `.github/workflows/pr-link-audit.yml`，覆盖变更链接与 fork 安全场景。
- 创建 `.github/workflows/repository-freshness.yml`，执行定时全量清单。
- 更新 `scripts/README.md`、`CONTRIBUTING.md` 与 `CHANGELOG.md`。

## 验收标准

- 受跟踪 Markdown 中的每个唯一 GitHub 仓库 URL 都出现在生成的清单中，或记录在显式的非仓库排除项中。
- 重定向、归档/禁用状态、SPDX 许可证、最近推送以及最新发布版本均连同 `checked_at` 一并记录。
- 变更链接 PR 模式对迁移、归档、缺失、无许可证、陈旧但稳定、限流以及 fork PR 场景均有单元测试。
- 硬性矛盾判定失败；仅涉及时间的发现给出警告。
- 被限流或失败的扫描不能返回干净结果。
- 快照不包含任何 token、凭据或响应头。
- 现有的链接、星标、重复仓库、锚点、镜像与文档校验仍然通过。
