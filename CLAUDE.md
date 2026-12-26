# LLM-DailyDigest 项目约定（AI 必读）

## 研究页人类专属栏目

`content/research/*.md` 中的「## 自研洞察」「## 自研经验」两个栏目（整个小节：从标题到下一个 `##` 标题，含 `human-only` 标记）**只允许人类手动修改**：

- AI 不得擅自新增、修改、删除其中内容，也不得删除或改动其标记；确需修改必须**先询问人类并获得明确同意**。
- 已有防护：后端写研究页时逐字比对（`backend/research_sections.human_violations`），Claude Code 中由 `.claude/hooks/guard_research_human.py` 在改动前强制弹窗询问；栏目内如需小标题请用 `###` 及以下。
- 「## 研究经验」栏目由日报整备自动维护（`backend/app.py` → `refresh_research_experiences`），可正常修改。

格式与新增研究流程见 `README_新增研究.md`。

## 部署前构建校验

线上站点由 CI 在 push 到 main 时用 Hugo 构建；构建一旦报错，线上会**静默停更**（2026-12-25 曾因论文附带仓库里 `date: "July 2026"` 的 md 被当成页面，导致 12-26 日报未上线）。

- `.githooks/pre-push` 会在推送前本地跑一次 Hugo 构建，失败则阻止推送；每个克隆需启用一次：`git config core.hooksPath .githooks`。
- 往 `content/` 放入第三方仓库/附带资源时，其中的 `.md` 会被 Hugo 渲染：论文 `resources/` 下的 md 已在 `hugo.toml` 的 `excludeFiles` 中排除，其他位置需自行排除或保证 front matter 合法。
