---
title: "NandhaKishorM/laya — Laya: open, local typed-decision engine (choice / score / yes-no in one forward pass) with a Jev-compatible server"
slug: 20261207-laya-typed-decision-engine
type: repo
status: draft
source_url: "https://github.com/NandhaKishorM/laya"
source_platform: github
author: "NandhaKishorM (Embedding Space)"
published: "2026-09-18"
captured_at: "2026-12-07T09:20:00Z"
captured_by: "routine:weekly-hot-list"
canonical_id: "github:NandhaKishorM/laya"
engagement: "stars=36220 forks=3236 (2026-12-07; +152 since the 2026-11-30 snapshot)"
tags: [hot-list, 2026-W49, decision-model, agent-tooling, mcp, jev, classification, calibration, python, self-hosted]
related: [hot-list/2026-W49]
needs_manual_text: false
---

## 摘要

Laya 係 Embedding Space 開源嘅「System 1」決策引擎：唔生成文字，而係喺一次 forward pass 入面對任何輸入（文字、圖片、聲音、影片，最多 73,728 tokens context）俾出有類型嘅答案，包括 `choice`、`score` 同 `noul`（是／否機率），附帶校準過嘅機率、conformal prediction set 同 `abstain`（「我唔應該決定」）。佢喺一個凍結嘅 LLM reader（0.8B 至 27B）上面加一個細嘅決策頭，router 會按請求揀 checkpoint，支援 100 幾種語言。`pip install -U laya` 就用得，另有 HTTP server、MCP server、LangChain、LlamaIndex、CrewAI 等 extra。對 vault 最相關嘅一點：`laya-serve` 講明同 TypeSafe Jev 用同一個 wire protocol，答案格式一樣，現有 Jev client 可以直接指去自己部機。

## Key facts

- **Install**: `pip install -U laya` (Python 3.10+). Extras: `laya[serve]` (HTTP server), `laya[mcp]` (MCP server), `laya[langchain]`, `laya[llamaindex]`, `laya[crewai]`, `laya[onnx]`, image / audio extras; GPU builds in the README.
- **Use**: `agent = laya.Agent(); agent.predict(text, {"department": {"type": "choice", "instructions": "...", "criteria": {...}}})` → `answers.<id>.choice` with probabilities, `prediction_set` and `abstain`; same call with `image=`, `audio=`, `video=`.
- **Jev-compatible self-hosting**: README section "Self-Hosting: HTTP Server (Jev-compatible)": same wire protocol as TypeSafe's hosted Jev API, schema-identical `choice` / `score` / `noul` answers and `{input_tokens, output_tokens}` usage, so existing Jev clients work against `laya-serve`.
- **Calibration**: `abstain` threshold keeps the error rate of committed answers under the configured risk (10% default); `prediction_set` at alpha 0.10; `unbound` flags off-distribution inputs but does not route on its own.
- **Numbers**: 36,220 stars / 3,236 forks on 2026-12-07; created 2026-09-18 (79 days before the window closed, so under the 90-day new-repo limit); +152 in the week. Licence Apache-2.0. Models on Hugging Face (`convaiinnovations/laya`); preprint "From Laya to Vega" (2026).

## 點解值得留意

- 2026-W49 hot list 第三名（heat 0.80，GitHub 單平台，只靠總數過 new-repo 門檻）：36,220 / 10,000 = 3.62 → 上限 2.0 → 0.80。四個 0.80 項目之中佢嘅實測增長排第二（+152，jev-ultrafast +80），所以攞第三位；本週增長其實好細，W46 起已經每週都以總數合資格。詳見 [[hot-list/2026-W49|hot-list/2026-W49]]。
- 同 vault 直接相關：[[../../skills/judging-with-jev/SKILL|judging-with-jev]] 嘅 `jev_ask.py` 本身支援 `--base-url`，理論上可以指去自己跑嘅 `laya-serve`，喺 Jev key 或 credit 出問題時做本機後備；未試過，要先驗證答案質素同 `_config.yaml` 嘅閾值係咪仍然適用，呢個決定屬於 Jeff。
- 第三方 package：安裝前照 vault 規則先 review / 掃描（`skills/scanning-agent-skills`）。

## Source

- https://github.com/NandhaKishorM/laya — NandhaKishorM (Embedding Space) — created 2026-09-18
- Reader: raw.githubusercontent.com README.md (curl), GitHub search API (`gh api`) for counts. Raw text in `raw/20261207-laya-typed-decision-engine.md`.

## Related

- [[hot-list/2026-W49]]
- [[hot-list/2026-W46]]
- [[../../skills/judging-with-jev/SKILL|judging-with-jev]]
