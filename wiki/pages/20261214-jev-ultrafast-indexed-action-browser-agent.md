---
title: "browser-use/jev-ultrafast — Jev Ultrafast: a browser agent that picks an operation and an element in one TypeSafe Jev request"
slug: 20261214-jev-ultrafast-indexed-action-browser-agent
type: repo
status: draft
source_url: "https://github.com/browser-use/jev-ultrafast"
source_platform: github
author: "browser-use"
published: "2026-09-16"
captured_at: "2026-12-14T09:15:37Z"
captured_by: "routine:weekly-hot-list"
canonical_id: "github:browser-use/jev-ultrafast"
engagement: "stars=25054 forks=1918 (2026-12-14); +170 stars in 7 days (24,884 on 2026-12-07)"
tags: [hot-list, 2026-W50, browser-agent, jev, typesafe, browser-use, decision-model, python]
related: [hot-list/2026-W50]
needs_manual_text: false
---

## 摘要

Jev Ultrafast 係 Browser Use 同 TypeSafe 合作嘅實驗性 browser agent：每次觀察頁面就生成一張編號元素表，由 TypeSafe 嘅 Jev 一次 request 同時揀操作（CLICK、TYPE_TEXT、SELECT、SCROLL、WAIT、DONE、BLOCKED）同目標元素，只有要打字時先叫一個細 LLM 寫文字。README 示範由 Zürich 搜去 London 嘅 Google Flights 只用 7.1 秒，預設 loop 唔用截圖，模型輸出永遠唔會變成 selector、座標或者可執行 JavaScript。呢個 repo 而家已經併入 Browser Use 嘅 `ultrafast` mode（`Agent(task, mode='ultrafast')`，雲端 model `bu-ultrafast`），原 repo 保留做實驗紀錄。

## Key facts

- **What**: a Python browser agent with a dynamic, indexed action space; one TypeSafe request returns the operation plus the matching target heads (speculative targets, one round trip); a small text model writes text only for `TYPE_TEXT`. MIT.
- **Now upstream**: "Jev Ultrafast is now ultrafast mode in Browser Use": `pip install browser-use`, then `Agent(task, mode='ultrafast')` (default on the `bu-fast` / `bu-ultrafast` models); hosted `bu-ultrafast` in Browser Use Cloud.
- **Original demo**: `git clone https://github.com/browser-use/jev-ultrafast.git && cd jev-ultrafast && uv sync && cp .env.example .env` (add `TYPESAFE_API_KEY`, `TEXT_MODEL_API_KEY`), `uv run jev`, open http://127.0.0.1:8766. Chrome connects through Browser Harness (`uv run browser-harness --doctor`).
- **Numbers (README)**: Google Flights run 7,073 ms; six alternating runs: median task time 9.450 s → 7.092 s (−25%), browser protocol calls 1,092 → 101; Wikipedia article 2.798 s, local hotel filter 1.896 s.
- **Stars**: 25,054 / 1,918 forks on 2026-12-14; created 2026-09-16 (88 days before the window closed, so this is its last week under the 90-day new-repo gate).

## 點解值得留意

- 2026-W50 hot list 第二名（heat 0.80，GitHub 單平台，只憑總數）：25,054 stars 過新 repo 10,000 門檻 2.5 倍；但一星期只 +170，係因為規則係「heat 排頭三」先入選，W43 起每星期都喺候選表。詳見 [[hot-list/2026-W50|hot-list/2026-W50]]。
- 同 vault 有直接關係：weekly-hot-list routine 用緊同一個 Jev（[[skills/judging-with-jev/SKILL]]），呢個 repo 示範咗 Jev 喺「typed 決策 + 細 LLM 寫字」分工嘅另一種用法。
- 原 repo 已經凍結做實驗，真正要用應該跟 Browser Use 主 repo 嘅 `ultrafast` mode。

## Source

- https://github.com/browser-use/jev-ultrafast — browser-use — created 2026-09-16
- Reader: raw.githubusercontent.com README.md (curl), GitHub search API (`gh api`) for counts. Raw text in `raw/20261214-jev-ultrafast-indexed-action-browser-agent.md`.

## Related

- [[hot-list/2026-W50]]
- [[pages/20261207-laya-typed-decision-engine]]
