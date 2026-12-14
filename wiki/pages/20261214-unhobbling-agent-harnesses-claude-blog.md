---
title: "Unhobbling agent harnesses — Anthropic on harness anti-patterns, plus /claude-api harness-audit and prompt-audit"
slug: 20261214-unhobbling-agent-harnesses-claude-blog
type: post
status: draft
source_url: "https://x.com/ClaudeDevs/status/2130377920824877172"
source_platform: x
author: "@ClaudeDevs"
published: "2026-12-08"
captured_at: "2026-12-14T09:15:37Z"
captured_by: "routine:weekly-hot-list"
canonical_id: "x:tweet:2130377920824877172"
engagement: "likes=17493 reposts=1223 views=4553482 bookmarks=35547 (fxtwitter, 2026-12-14)"
tags: [topic/agent-tooling, hot-list, 2026-W50, agent-harness, prompt-engineering, claude-code, agent-skills, anthropic-blog]
related: [hot-list/2026-W50]
needs_manual_text: false
---

## 摘要

Anthropic 開發者帳號 @ClaudeDevs 喺 2026-12-08 發表 claude.dev 文章 "Unhobbling agent harnesses"，講 harness 要喺「加結構」同「唔好阻住 Claude」之間平衡：模型越強，以前嘅最佳做法會變成反模式。文章列出幾類反模式：驗證儀式、多餘嘅中途 review、推理鷹架、固定流程、窄工具、強制委派 sub-agent、隱藏或過細嘅資源上限，並喺一個客服 benchmark 量度成本：例如驗證儀式令每張單貴約 23%、每個 tool call 都 review 貴約 89%、強制委派貴約 55%，準確度冇提升。佢哋亦將指引寫入 `claude-api` skill，可以喺 Claude Code 用 `/doctor prompt-audit`、`/claude-api prompt-audit` 同 `/claude-api harness-audit` 審查 CLAUDE.md、skills 同 harness code，自己植入嘅反模式上平均減咗約 23% 成本。

## Key facts

- **What**: a blog post (https://claude.dev/blog/unhobbling-agent-harnesses/, 2026-12-08) on harness anti-patterns for current Claude models, with a checklist grouped by verification / process / tools / sub-agents / resource signals.
- **Measured on a toy support-desk benchmark**: verification ritual +23% cost per ticket; per-tool-call reviewer +89%; mandatory delegation to a specialist +55%; a 6,000-token budget for a 12-ticket shift resolved 41% of the last five tickets vs 100% at 40,000. Audits on eight planted anti-patterns: 2.23 → 1.72 cents per ticket (−23%), accuracy 99.1% → 99.9%. The authors call it illustrative.
- **Use**: `claude update`, then in a session `/doctor prompt-audit` (audits CLAUDE.md and skills); for custom harnesses on Claude Platform `/claude-api prompt-audit` and `/claude-api harness-audit`. The guidance lives in the `claude-api` skill in `anthropics/skills` (`skills/claude-api`).
- **Also**: Claude Code removed over 80% of its system prompt for the Claude 5 generation with no measurable loss on coding evals (linked post); for unattended runs give Claude a tool to report problems with its task or environment.
- **Numbers**: X post 17,493 likes / 1,223 reposts / 4,553,482 views / 35,547 bookmarks (fxtwitter, 2026-12-14).

## 點解值得留意

- 2026-W50 hot list 第三名（heat 0.70，X 單平台），本週唯一過 X 門檻嘅項目，所以亦係社交規則嘅來源：likes 17,493（門檻 2,000）、reposts 1,223（500）、views 455 萬（100 萬）三項全過。詳見 [[hot-list/2026-W50|hot-list/2026-W50]]。
- 對 vault 直接有用：routine prompt、CLAUDE.md 同 skills 入面有唔少「再檢查一次」「必須先做 X」類規則，可以用 `/doctor prompt-audit` 審一次；但 vault 嘅 guard / handoff 規則係刻意嘅硬性限制，文章亦話 hard limit 要保留做 backstop。
- 同週 [[pages/20261214-freehand-agent-harness-leaves-decisions-to-model|microsoft/FreeHand]] 用 benchmark 講同一個結論。

## Source

- X: https://x.com/ClaudeDevs/status/2130377920824877172 — @ClaudeDevs — 2026-12-08
- Blog: https://claude.dev/blog/unhobbling-agent-harnesses/ — Anthropic — 2026-12-08
- Reader: fxtwitter (post), jina via `scripts/read-url.sh` (blog). Raw text in `raw/20261214-unhobbling-agent-harnesses-claude-blog.md`.

## Related

- [[hot-list/2026-W50]]
- [[pages/20261214-freehand-agent-harness-leaves-decisions-to-model]]
