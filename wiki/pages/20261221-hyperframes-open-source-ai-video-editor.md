---
title: "heygen-com/hyperframes — HyperFrames: HeyGen's open-source HTML-to-video framework and AI video editor for people and agents"
slug: 20261221-hyperframes-open-source-ai-video-editor
type: repo
status: draft
source_url: "https://github.com/heygen-com/hyperframes"
source_platform: github
author: "heygen-com"
published: "2026-03-10"
captured_at: "2026-12-21T09:16:03Z"
captured_by: "routine:weekly-hot-list"
canonical_id: "github:heygen-com/hyperframes"
engagement: "stars=111267 forks=10411 (2026-12-21); +8,864 stars in 7 days (111,263 at the sweep vs 102,399 on 2026-12-14)"
tags: [hot-list, 2026-W51, agent-skills, video, html-to-video, claude-code, codex, mcp, typescript]
related: [hot-list/2026-W51]
needs_manual_text: false
---

## 摘要

HyperFrames 係 HeyGen 開源（Apache 2.0）嘅 AI 影片編輯器同框架：底層將 HTML、CSS、JavaScript、媒體同可 seek 嘅動畫 render 成確定性（deterministic）嘅 MP4，上面有瀏覽器同桌面版 Studio、CLI，同一套俾 Claude Code、Codex、Cursor、Gemini CLI 用嘅 agent skills。你可以描述一條片、放自己嘅片段，或者「reverse」一條你鍾意嘅片再改成自己嘅版本，出嚟係一個可以逐格修改嘅項目。Skills 包括 `/hyperframes`、`/reverse-any-video`、`/slideshow`、`/figma`、`/remotion-to-hyperframes` 等。本週多咗 8,864 stars（總數 111,263），連續兩星期喺候選名單。

## Key facts

- **What**: an open-source framework (Apache 2.0, TypeScript) that turns HTML/CSS/JS, media and seekable animations into deterministic MP4s, plus HyperFrames Studio (browser and desktop, free plan with a HeyGen account), a `hyperframes` CLI, agent skills, and a connector for Claude / ChatGPT / Grok (beta).
- **Install the skills**: `npx skills add heygen-com/hyperframes` (pick "Core Skills"), or `npx hyperframes skills update` with no picker. Plugin route: Claude Code `claude plugin marketplace add heygen-com/hyperframes` then `claude plugin install hyperframes@hyperframes`; Codex `codex plugin marketplace add heygen-com/hyperframes` then `codex plugin add hyperframes@hyperframes`; other agents read `.agents/plugins/marketplace.json`.
- **Use**: "Using `/hyperframes`, create a 10-second product intro with a fade-in title, a background video, and subtle background music." Other skills: `/reverse-any-video`, `/style-sampling`, `/slideshow`, `/figma`, `/remotion-to-hyperframes`; render locally, in the cloud or on AWS Lambda.
- **Numbers**: 111,267 stars / 10,411 forks on 2026-12-21 (GitHub search API); +8,864 in the W51 window (+5,548 in W50). Created 2026-03-10. Topics include agent-skills, claude-code, mcp, remotion-alternative.

## 點解值得留意

- 2026-W51 hot list 第三名（heat 0.80，GitHub 單平台）：一星期 +8,864 stars，係 3,000 門檻嘅 2.95 倍；同 Freefall、Opensky 同分，按增長 tie-break 排第三。W50 佢已經以 +5,548 入圍（heat 0.74）但輸咗位。詳見 [[hot-list/2026-W51|hot-list/2026-W51]]。
- 同 Cinetic（[[pages/20261221-cinetic-motion-design-skill-for-coding-agents]]）係同一類：俾 coding agent 一套「用 code 做片」嘅 skill，片同 source 一齊交付。
- 雖然開源，Studio 同部分功能要 HeyGen 帳戶；只用 CLI + skills 就唔使。

## Source

- https://github.com/heygen-com/hyperframes — heygen-com — created 2026-03-10
- Reader: raw.githubusercontent.com README.md (curl), GitHub search API (`gh api`) for counts. Raw text in `raw/20261221-hyperframes-open-source-ai-video-editor.md`.

## Related

- [[hot-list/2026-W51]]
- [[pages/20261221-cinetic-motion-design-skill-for-coding-agents]]
- [[pages/20261130-lemo-opuscar-film-styles-in-code]]
