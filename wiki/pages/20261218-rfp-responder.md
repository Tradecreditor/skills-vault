---
title: "rfp-responder: Shipley-method RFP/RFQ response skill"
slug: 20261218-rfp-responder
type: skill
status: verified
source_url: "https://github.com/alirezarezvani/claude-skills/tree/main/commercial/skills/rfp-responder"
source_platform: github
author: "alirezarezvani"
published: "2026-10-30"
captured_at: "2026-12-18T01:48:32Z"
captured_by: "claude-code-local"
canonical_id: "url:0ffef2533c5b6209bfeb6e582e146942d043990e"
engagement: "repo_stars=31381"
tags: [rfp, tender, proposal, bid-no-bid, shipley, win-theme, compliance-matrix, sales-ops]
related: [20261003-matt-pocock-skills-repo-agent-skills, 20260910-clay-ai-b2b-sales-automation]
needs_manual_text: false
---

## 摘要
`rfp-responder` 係 alirezarezvani/claude-skills 入面 `commercial-skills` plugin 嘅一個 skill，專門處理 RFP、RFI、RFQ 同保安／供應商問卷。佢先將要求拆做 MANDATORY、WEIGHTED、NICE-TO-HAVE，再逐條對證明材料，標 STRONG、PARTIAL 或 GAP。之後用 Shipley 方法定 3–5 個 win theme，最後用因子模型估勝算，出 BID、PARTNER-BID 或 NO-BID 建議。佢唔負責寫成篇 proposal（作者叫你用 `contract-and-proposal-writer`），重點係「投唔投、邊度有缺口」。適合 bid manager、sales engineer，或者要判斷一份標書值唔值得投嘅人。

## Key facts
- Location: `commercial/skills/rfp-responder/` (SKILL.md v2.8.0, last change 2026-10-30, commit `b078bb8`); licence MIT.
- Install (Claude Code plugin, whole commercial bundle): `/plugin marketplace add alirezarezvani/claude-skills` then `/plugin install commercial-skills@claude-code-skills`.
- Install (any agent, skills CLI): `npx skills add alirezarezvani/claude-skills` (README); add `--skill rfp-responder` to take only this one. Manual copy of the folder into `~/.claude/skills/rfp-responder/` also works (tested 2026-12-18).
- Scripts (stdlib only, print to stdout, no network or file writes; checked 2026-12-18):
  - `python scripts/rfp_parser.py --input rfp.md --output json > parsed.json`
  - `python scripts/response_drafter.py --input draft_input.json --output markdown > matrix.md`
  - `python scripts/winrate_predictor.py --input deal_context.json --profile enterprise-software --output markdown`
  - All three accept `--help` and `--sample`.
- Requirement tags come from cue words: must/shall = MANDATORY; should or a scoring weight = WEIGHTED; may/preferred/desired = NICE-TO-HAVE.
- No-bid rule: estimated win rate below 20% gives an automatic no-bid recommendation; STRONG ≥ 70% on MANDATORY is the suggested bar before bidding.
- A win theme that threads through fewer than 2 requirements is flagged as decorative.
- Seven forcing questions are asked one at a time before any script runs (Matt Pocock grill style).
- Frontmatter `context: fork`: runs in a forked context for heavy intake.
- Not for free-form proposal narrative, post-award contract redlines, or pricing design (routes to sibling skills).

## 點解值得留意
- 補到一般寫標書 skill 冇嘅一步：落筆前先做 bid/no-bid 同勝算估算，避免花人手喺贏面低嘅標書。
- MANDATORY／WEIGHTED／NICE-TO-HAVE 分類同 GAP audit 可以直接用嚟做標書分析，喺寫 outline 之前用。
- 預設寫法係「逐條答、一定有 compliance matrix」，適合有公開評分表嘅大型標書；預算細、要求含糊嘅 RFQ 用佢要小心，唔好照單全收咁承諾。
- 勝算模型係美國 B2B／聯邦採購嘅基數（Forrester、Bain、Shipley），用喺香港公營標書要當方向參考，唔好當準確數字。

## Source
- https://github.com/alirezarezvani/claude-skills/tree/main/commercial/skills/rfp-responder
- Author: alirezarezvani (Alireza Rezvani) · last change 2026-10-30 · repo stars 31,381 (2026-12-18)
- Reader: `gh` (GitHub API raw contents)

## Related
- [[20261003-matt-pocock-skills-repo-agent-skills|mattpocock/skills]]: the forcing-question library follows its grill discipline.
- [[20260910-clay-ai-b2b-sales-automation|Clay]]: other B2B sales tooling in the vault.
- [[../../skills/using-rfp-responder/SKILL|skill: using-rfp-responder]]
