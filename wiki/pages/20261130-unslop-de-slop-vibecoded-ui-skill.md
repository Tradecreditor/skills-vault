---
title: "heydamir/unslop — unslop: a Claude Code / Codex / Antigravity skill that turns vibecoded, AI-looking UI into a designed interface"
slug: 20261130-unslop-de-slop-vibecoded-ui-skill
type: repo
status: draft
source_url: "https://github.com/heydamir/unslop"
source_platform: github
author: "heydamir (Damir Sokolovsky)"
published: "2026-10-29"
captured_at: "2026-11-30T08:20:00Z"
captured_by: "routine:weekly-hot-list"
canonical_id: "github:heydamir/unslop"
engagement: "stars=23714 forks=1499 (2026-11-30; +3,253 since the 2026-11-23 snapshot)"
tags: [hot-list, 2026-W48, claude-code, codex, agent-skills, claude-code-plugin, ui-design, frontend, design-review]
related: [hot-list/2026-W48]
needs_manual_text: false
---

## 摘要

unslop 係 Damir Sokolovsky（@heydamir）整嘅一個 skill，俾 Claude Code、Codex 同 Google Antigravity 用，專門將「vibecoded」、一睇就知係 AI 生成嘅介面（紫色漸變、發光、emoji 標籤、大叫式文案、間距唔齊）改成有自己性格嘅設計。佢先做 audit 列出每一處 slop 喺邊，再由你個產品推導出設計方向（性格、世界觀、一兩個用色重點、一個招牌細節），之後好似設計師做 redline review 咁逐輪修：間距、顏色、icon、文案、字體、版面、細節、視覺、動態。支援 Next.js、React、Vue、Svelte、Tailwind 或者純 HTML/CSS，甚至只有一條 live site link 都得。佢喺改之前會先提方向俾你揀，畫面本身已經好嘅話就只會建議小修。

## Key facts

- **What**: an agent skill (packaged as a Claude Code plugin) for de-slopping AI-generated UI: audit → direction → ordered passes (spacing, color, icons, copy, type, layout, details, visuals, motion). Optional "story video": a square clip under 10 s of the screen unslopping itself (needs Playwright + ffmpeg).
- **Install (Claude Code)**: `claude plugin install unslop --marketplace heydamir/unslop` (older CLI: `claude plugin marketplace add heydamir/unslop` then `claude plugin install unslop@heydamir`); `--scope local` / `--scope project` for one project. Codex: `$skill-installer install https://github.com/heydamir/unslop/tree/main/skills/unslop`, or copy `skills/unslop` into `~/.agents/skills/`. Antigravity: copy into `~/.gemini/config/skills/`.
- **Use**: `/unslop this dashboard`, `/unslop the hero of https://example.com`, `$unslop` in Codex. Live-site snapshots need `npm install -D playwright && npx playwright install chromium`.
- **Visuals**: when a hero needs an image it can generate one through fal / Replicate / OpenAI images / Higgsfield via an MCP server, and asks before every paid generation.
- **Licence**: CC BY 4.0 (credit Damir Sokolovsky and link the repo).
- **Numbers**: 23,714 stars / 1,499 forks on 2026-11-30; created 2026-10-29, so it is under 90 days old and clears the new-repo gate (10,000) on its total; +3,253 in the week also clears the gain gate (3,000). Single-source heat 0.40 x min(2, 23,714 / 10,000 = 2.37) = **0.80**.

## 點解值得留意

- 2026-W48 hot list 第一名（heat 0.80，GitHub 單平台），詳見 [[hot-list/2026-W48|hot-list/2026-W48]]。由 W44 開始連續五個星期都過門檻（W44 5,227 → W48 23,714 stars），之前幾次都輸咗 tie-break。
- 「先 audit、再定方向、後逐輪修」嘅流程係一個可以抄落自己 frontend skill 嘅 review 模式；同 [[stars/Leonxlnx--taste-skill]]、[[pages/20261026-impeccable-design-skill-for-coding-agents|pbakaus/impeccable]] 呢類「俾 coding agent 品味」嘅 skill 屬同一類。
- 第三方 skill：安裝前照 vault 規則先做 review / 掃描（`skills/scanning-agent-skills`）。

## Source

- https://github.com/heydamir/unslop — heydamir (Damir Sokolovsky) — created 2026-10-29
- Reader: raw.githubusercontent.com README.md (curl), GitHub search API (`gh api`) for counts. Raw text in `raw/20261130-unslop-de-slop-vibecoded-ui-skill.md`.

## Related

- [[hot-list/2026-W48]]
- [[hot-list/2026-W44]]
