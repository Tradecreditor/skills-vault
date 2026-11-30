---
title: "elementalsouls/Claude-BugHunter — claude-bughunter: Claude Code skill bundle for bug bounty and external red-team work (83 skills, 15 commands)"
slug: 20261123-claude-bughunter-bug-bounty-skill-bundle
type: repo
status: draft
source_url: "https://github.com/elementalsouls/Claude-BugHunter"
source_platform: github
author: "elementalsouls (Sachin Sharma)"
published: "2026-05-05"
captured_at: "2026-11-23T08:16:00Z"
captured_by: "routine:weekly-hot-list"
canonical_id: "github:elementalsouls/Claude-BugHunter"
engagement: "stars=18471 forks=2025 (2026-11-23; 6817 in the 2026-11-16 snapshot, +11654 in 7 days)"
tags: [hot-list, 2026-W47, claude-code, agent-skills, claude-code-plugin, security, bug-bounty, red-team, hackerone, mcp]
related: [hot-list/2026-W47]
needs_manual_text: false
---

## 摘要

claude-bughunter 係一套裝落 Claude Code 嘅 skill 套裝，目標係令 Claude Code 似一個資深 bug bounty 研究員或者紅隊操作員：83 個 skill、15 個 slash command，由 681 份公開 HackerOne 報告整理出 24 類核心漏洞嘅偵測模式、payload、繞過表同攻擊鏈範本，另外有企業身份同基礎設施（M365 / Entra、Okta、vCenter、SSL-VPN、SharePoint、雲端 IAM）攻擊矩陣。分四層：思考方法（bb-methodology、redteam-mindset）、58 個 `hunt-*` webapp skill、外圍平台攻擊鏈、同埋 triage / 報告 / 證據處理。Skill 係按你描述嘅測試內容自動載入，唔使叫名。可以用 Claude Code plugin marketplace 裝，或者 clone 之後跑 install script；附帶一個 HackerOne MCP（API token 可留空）。

## Key facts

- **What**: a Claude Code skill bundle + plugin: 83 skills, 15 slash commands, 681 disclosed-report patterns (433 individually cited) across 24 vulnerability classes; four layers (Think / Hunt webapps / Hit the perimeter / Ship it).
- **Install (plugin)**: `/plugin marketplace add elementalsouls/Claude-BugHunter` then `/plugin install claude-bughunter@elementalsouls`; skills load namespaced under `claude-bughunter:`.
- **Install (copy)**: `git clone https://github.com/elementalsouls/Claude-BugHunter.git && cd Claude-BugHunter && bash scripts/install.sh` (Windows: `pwsh ./scripts/install.ps1`); copies into `~/.claude/` and wires the `hunt` engagement scaffolder. A terminal runner `cbh` installs with `pipx install git+https://github.com/elementalsouls/Claude-BugHunter`.
- **HackerOne MCP**: asks for an API username / token, optional; public tools (duplicate search, program scope) work without them.
- **License**: MIT. Topics include `claude-skills`, `bug-bounty`, `offensive-security`, `red-team`.
- **Numbers**: 18,471 stars / 2,025 forks on 2026-11-23, created 2026-05-05; 6,817 in the 2026-11-16 snapshot, so **+11,654 in 7 days**. Clears the gain gate (3,000). Single-source heat 0.40 x min(2, 11,654 / 3,000 = 3.88) = **0.80**.

## 點解值得留意

- 2026-W47 hot list 第二名（heat 0.80，GitHub 單平台），詳見 [[hot-list/2026-W47|hot-list/2026-W47]]。Trendshift 今個星期亦列咗佢喺每日動量榜。
- 係「將一個專業範疇嘅知識整理成大量自動觸發 skill」嘅大型例子（83 個 skill + MCP + CLI），結構值得參考：方法論 skill、按漏洞類別分嘅 skill、交付 / 證據處理 skill 分層。
- 呢個係攻擊性安全工具，只可以用喺授權嘅 bug bounty / 紅隊範圍；未經審查唔好喺其他 project 裝（vault 規則：第三方 skill 要先掃描，見 `scanning-agent-skills`）。

## Source

- https://github.com/elementalsouls/Claude-BugHunter — elementalsouls (Sachin Sharma) — created 2026-05-05
- Reader: raw.githubusercontent.com README.md (curl), GitHub search API (`gh api`) for counts. Raw text in `raw/20261123-claude-bughunter-bug-bounty-skill-bundle.md`.

## Related

- [[hot-list/2026-W47]]
- [[pages/20261123-artex-autonomous-pentest-multi-agent]]: the other offensive-security winner this week

## Notes
- also trending 2026-W48 (29,094 stars on 2026-11-30, +10,623 since 2026-11-23; GitHub search API; dedupe "update" entry, gain >= 10,000) — [[hot-list/2026-W48]]
