---
title: "walidboulanouar/freefall — Freefall: open-source voice and screen agent, pitched as an alternative to OpenAI Skydive"
slug: 20261221-freefall-open-source-voice-screen-agent
type: repo
status: draft
source_url: "https://github.com/walidboulanouar/freefall"
source_platform: github
author: "walidboulanouar"
published: "2026-12-15"
captured_at: "2026-12-21T09:16:03Z"
captured_by: "routine:weekly-hot-list"
canonical_id: "github:walidboulanouar/freefall"
engagement: "stars=37193 forks=6282 (2026-12-21); created 2026-12-15, so all 37,176 stars at the sweep were gained inside the W51 window"
tags: [hot-list, 2026-W51, computer-use, desktop-agent, voice-agent, mcp, macos, python, swift]
related: [hot-list/2026-W51]
needs_manual_text: false
---

## 摘要

Freefall 係一個開源嘅語音加螢幕 agent（macOS 正式版，Windows / Linux preview），定位係 OpenAI Skydive 嘅免費替代品：你講嘢，佢睇住螢幕、喺你未講完之前已經開始郁手，逐行串流 `click` / `type` / `scroll` 指令執行。Planner 可以用任何模型（OpenAI、Anthropic、Gemini、OpenRouter、Ollama 等，或者經 Codex CLI 用 ChatGPT plan），再加一個快嘅「decision model」答「係咪同我講」「做完未」「有冇風險」呢類問題。佢亦有 `freefall mcp`，俾 Claude Code、Codex、Cursor 等 agent 經同一個 safety gate 睇螢幕同落指令。Repo 喺 2026-12-15 開，一個星期內去到 37,176 stars。

## Key facts

- **What**: a voice + screen computer-use agent. Native macOS menu-bar app (push-to-talk ⌃Space, on-screen companion that shows where it will act, Dry-run / Background modes), Python "brain" (planner, decision model, safety gate, task list) behind a local WebSocket (`freefall serve`), an MCP server (`freefall mcp`), and a CLI.
- **Install**: `curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh` (checks SHA-256, no sudo), the DMG from Releases (unsigned: Open Anyway once), or from source `git clone … && make app`. Linux AppImage and an unsigned Windows MSI are previews.
- **Use (CLI)**: `freefall doctor`; dry run `freefall run --dry-run --text "…" --provider openrouter:anthropic/claude-haiku-5.5 --decider openai:gpt-6-luna`; live with `--live` (asks first; Esc twice stops; touching mouse or keyboard pauses); `--voice` / `--voice-file`, `--stt whisper-local` keeps speech on the Mac; `freefall replay runs/` prints the six-clock timing table. Offline demo: `freefall brain --provider fake:demo --decider local`.
- **Safety**: acts in Background mode and asks only before sending, deleting, paying or entering a password; the command line stays dry-run unless `--live`; Windows/Linux name every hosted service before the first frame.
- **Numbers**: 37,193 stars / 6,282 forks on 2026-12-21 (GitHub search API); created 2026-12-15; v0.3.0 released 2026-12-17. MIT.
- **Context**: one of several "Skydive alternatives" that appeared the same week (saadkamal/opensky 6,806 stars, lymvista/DeskDive 4,681, web-casa/divemakeup 1,230). On X the item had no gate: @goatlal's list of six free alternatives had 1,227 likes, the author's own post @WalidBou07 179.

## 點解值得留意

- 2026-W51 hot list 第二名（heat 0.80，GitHub 單平台）：repo 喺 window 入面先開，37,176 stars 全部係本週增長，係 3,000 門檻嘅 12 倍、新 repo 門檻嘅 3.7 倍；同 HyperFrames、Opensky 同分 0.80，按最大增長 tie-break 排第一。詳見 [[hot-list/2026-W51|hot-list/2026-W51]]。
- `freefall mcp` 令 Claude Code / Codex 可以經 MCP 操作桌面，同 vault 之前收錄嘅 browser agent（例如 [[pages/20261214-jev-ultrafast-indexed-action-browser-agent]]）係同一條線，不過對象係成個桌面。
- 佢會錄螢幕同控制鍵盤滑鼠：試用前照 vault 規則先 dry-run，唔好喺有敏感資料嘅機度 `--live`。

## Source

- https://github.com/walidboulanouar/freefall — walidboulanouar — created 2026-12-15
- Reader: raw.githubusercontent.com README.md (curl), GitHub search API (`gh api`) for counts. Raw text in `raw/20261221-freefall-open-source-voice-screen-agent.md`.

## Related

- [[hot-list/2026-W51]]
- [[pages/20261214-jev-ultrafast-indexed-action-browser-agent]]
