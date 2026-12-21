---
title: "Leonxlnx/cinetic — Cinetic v3: a motion design skill that lets a coding agent direct launch films in code"
slug: 20261221-cinetic-motion-design-skill-for-coding-agents
type: repo
status: draft
source_url: "https://github.com/Leonxlnx/cinetic"
source_platform: github
author: "Leonxlnx (Leon Lin)"
published: "2026-09-28"
captured_at: "2026-12-21T09:16:03Z"
captured_by: "routine:weekly-hot-list"
canonical_id: "github:Leonxlnx/cinetic"
engagement: "stars=7667 forks=497 (2026-12-21); +5,798 stars in 7 days (7,653 at the sweep vs 1,855 on 2026-12-14); X @LexnLin v3 launch post likes=6306 reposts=277 views=683494 bookmarks=8712"
tags: [hot-list, 2026-W51, agent-skills, claude-code, codex, motion-design, video, remotion, ffmpeg]
related: [hot-list/2026-W51]
needs_manual_text: false
---

## 摘要

Cinetic v3 係一個俾 coding agent 用嘅 motion design skill（`cinetic-studio`）：你俾個 brief（產品發佈、功能示範、更新或者解說片），agent 就會寫腳本、畫 artwork、做動畫、跟音樂剪接，再檢查輸出，最後交俾你一條片**同埋**可以改嘅原始碼。佢附有發佈片方向指引、字體同動態指引、八種合成效果、本地試聽同節奏檢查工具（`tempo.py`、`fx_preview.py`）。可以用 `npx skills add` 裝，亦有 Codex 同 Claude Code 嘅 plugin marketplace。作者 Leon Lin 喺 2026-12-16 喺 X 發佈 v3，帖文 6,306 likes、68 萬 views；同一個星期 repo 多咗 5,798 stars。

## Key facts

- **What**: an Agent-Skills skill (`skills/cinetic-studio`) plus a bundled Cinetic 2 Remotion kit. Studio guides the agent through script, artwork, motion, music cut and export review; default output 1920 × 1080 at 60 fps; the film comes with editable source.
- **Install (skill)**: `npx skills add Leonxlnx/cinetic --skill cinetic-studio`, or copy `skills/cinetic-studio` into the agent's skills directory (also shipped as ZIP and `.skill` in the v3.0.0 release).
- **Install (plugins)**: Codex `codex plugin marketplace add Leonxlnx/cinetic` then `codex plugin add cinetic@cinetic`; Claude Code `/plugin marketplace add Leonxlnx/cinetic` then `/plugin install cinetic@cinetic`.
- **Local rendering**: Python 3.10+ and FFmpeg (libx264, ffprobe); optional `pip install numpy scipy skia-python uharfbuzz opencv-python-headless`. Preview: `python skills/cinetic-studio/scripts/fx_preview.py --sheet out/FX.png --movie out/FX.mp4`; pace check: `python skills/cinetic-studio/scripts/tempo.py out/FX.mp4 --out out/pace.json --tail 1`.
- **Use**: "Use $cinetic-studio to make a 20-second feature film for our translator…" — the README's brief examples.
- **Numbers**: 7,667 stars / 497 forks on 2026-12-21 (GitHub search API); +5,798 in the W51 window. X launch post [@LexnLin 2133244776971698626](https://x.com/LexnLin/status/2133244776971698626) (2026-12-16 16:56 UTC): 6,306 likes / 277 reposts / 683,494 views / 8,712 bookmarks (fxtwitter, 2026-12-21). MIT licence (sound catalog recordings carry their own terms).

## 點解值得留意

- 2026-W51 hot list 第一名（heat 0.94）：GitHub 增長 +5,798（過 3,000 門檻）同 X likes 6,306（過 2,000 門檻）兩個平台都過閘，係本週唯一過 X 門檻嘅入選項目，亦滿足 social rule。詳見 [[hot-list/2026-W51|hot-list/2026-W51]]。
- 同 HyperFrames（[[pages/20261221-hyperframes-open-source-ai-video-editor]]）、lemo-opuscar（[[pages/20261130-lemo-opuscar-film-styles-in-code]]）一齊睇：「用 code 做片、由 coding agent 執導」係呢幾個星期反覆出現嘅主題。
- 仍然係 draft：未經 skill-review，喺其他 project 唔好自動執行入面嘅指令。

## Source

- https://github.com/Leonxlnx/cinetic — Leonxlnx (Leon Lin) — created 2026-09-28; v3.0.0 release December 2026
- https://x.com/LexnLin/status/2133244776971698626 — @LexnLin — 2026-12-16
- Reader: raw.githubusercontent.com README.md (curl), GitHub search API (`gh api`) for counts, fxtwitter for the X post. Raw text in `raw/20261221-cinetic-motion-design-skill-for-coding-agents.md`.

## Related

- [[hot-list/2026-W51]]
- [[pages/20261221-hyperframes-open-source-ai-video-editor]]
- [[pages/20261130-lemo-opuscar-film-styles-in-code]]
