---
title: "lemomo-ai/lemo-opuscar — Lemo-Opuscar: 99 film styles a coding agent renders entirely in code, as a Claude Code plugin"
slug: 20261130-lemo-opuscar-film-styles-in-code
type: repo
status: draft
source_url: "https://github.com/lemomo-ai/lemo-opuscar"
source_platform: github
author: "lemomo-ai (Lemomo, LemoLab)"
published: "2026-09-26"
captured_at: "2026-11-30T08:22:00Z"
captured_by: "routine:weekly-hot-list"
canonical_id: "github:lemomo-ai/lemo-opuscar"
engagement: "stars=22967 forks=3030 (2026-11-30; +2,934 since the 2026-11-23 snapshot)"
tags: [hot-list, 2026-W48, claude-code, claude-code-plugin, agent-skills, video-gen, creative-coding, motion-graphics, ffmpeg, text-to-speech]
related: [hot-list/2026-W48]
needs_manual_text: false
---

## 摘要

Lemo-Opuscar 係 Lemomo（LemoLab）出嘅一個 Claude Code plugin / skill：一個有 99 種影片風格、分 15 類嘅工具箱，每種風格都有一份 `STYLE.md` 同一條完全用 code 做出嚟嘅示範短片。你揀一個風格、講你個故事，agent 就好似一個小 studio 咁讀 `DIRECTOR.md`、`TECHNIQUE.md` 同該風格嘅 `STYLE.md`，用 canvas / WebGL 逐格 render、用免費 sample library 作曲、用 TTS 配旁白，再 mix 成片，完全唔用影片生成模型或者 stock footage。亦可以將現成風格改成自己品牌嘅風格保存落 `~/lemo-my-styles/`。一條片大約要 agent 做 30–60 分鐘，用唔少 token。

## Key facts

- **What**: a style library + directing/technique guides for coding agents; every film is directed, drawn, scored and mixed by the agent writing code (canvas and WebGL frames, original scores from free sample libraries, TTS narration; Kokoro by default). Default output 1920×1080 at 24 fps.
- **Install**: `claude plugin marketplace add lemomo-ai/lemo-opuscar` then `claude plugin install lemo-opuscar@lemolab`; first use downloads guides, tools and style prompts to `~/lemo-opuscar`. Other agents: copy `plugin/skills/lemo-opuscar/` into their skills folder. Or clone the repo and run `claude` inside it (films go to `films/<name>/`).
- **Use**: one sentence, e.g. "Make a 45-second film in the watercolor style about the coffee farm my family runs. Warm female narrator." `/lemo-opuscar:lemo-opuscar` alone starts a guided menu (library style, make your own style, saved style); optional storyboard stop.
- **Needs**: Node 20+, ffmpeg 7+ (Ubuntu 24.04's 6.1 is too old), Python 3.11+ or uv. Three styles need an image generator you bring (e.g. Codex CLI with image generation). Built for Claude (Fable / Opus / Sonnet, effort high); other models may not reproduce the styles.
- **Licence (2.0.0)**: code MIT; Markdown docs and style prompts CC BY-NC 4.0 with an extra permission to use them for your own films, commercial ones included; demo films CC BY 4.0; films you make are yours. Six narration tracks excluded. Changed because the library had been resold inside paid products.
- **Numbers**: 22,967 stars / 3,030 forks on 2026-11-30; created 2026-09-26 (under 90 days), so the total clears the new-repo gate (10,000); +2,934 in the week also clears the topical gain gate (1,500). Single-source heat 0.40 x min(2, 22,967 / 10,000 = 2.30) = **0.80**.

## 點解值得留意

- 2026-W48 hot list 第二名（heat 0.80，GitHub 單平台），詳見 [[hot-list/2026-W48|hot-list/2026-W48]]。由 W43 起每星期穩定 +3,000 左右（W43 7,688 → W48 22,967 stars），2026-11-26 過咗 20,000 stars。
- 「風格 = 一份 STYLE.md prompt + 一條示範片」、加 `DIRECTOR.md` / `TECHNIQUE.md` 兩份通用指引，係將創作型工作拆成 agent 可以跟嘅 skill 嘅一個好例子；同 heygen-com/hyperframes（[[pages/20260927-hyperframes-camera-3d-captions-skill]]）一樣係「用 code 做片」路線。
- 2.0.0 改 licence 因為有人將風格庫包入收費產品轉賣：用嚟商業轉售或者包入產品要另外買 licence。

## Source

- https://github.com/lemomo-ai/lemo-opuscar — lemomo-ai (Lemomo, LemoLab) — created 2026-09-26
- Reader: raw.githubusercontent.com README.md (curl), GitHub search API (`gh api`) for counts. Raw text in `raw/20261130-lemo-opuscar-film-styles-in-code.md`.

## Related

- [[hot-list/2026-W48]]
- [[pages/20260927-hyperframes-camera-3d-captions-skill]]
