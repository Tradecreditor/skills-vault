---
title: "microsoft/FreeHand — Freehand: an agent harness that gives the model one bash tool and leaves the decisions to it"
slug: 20261214-freehand-agent-harness-leaves-decisions-to-model
type: repo
status: draft
source_url: "https://github.com/microsoft/FreeHand"
source_platform: github
author: "microsoft"
published: "2026-11-17"
captured_at: "2026-12-14T09:15:37Z"
captured_by: "routine:weekly-hot-list"
canonical_id: "github:microsoft/FreeHand"
engagement: "stars=11550 forks=909 (2026-12-14); +7,385 stars in 7 days (11,547 at the sweep vs 4,162 on 2026-12-07)"
tags: [hot-list, 2026-W50, agent-harness, coding-agent, bash, context-management, benchmarks, python, microsoft]
related: [hot-list/2026-W50]
needs_manual_text: false
---

## 摘要

Freehand 係 Microsoft AgentOpt 系列入面嘅 coding agent harness，主張將「苦澀教訓」（Bitter Lesson）用落 harness：只俾 frontier model 一段約 200 字嘅 runtime 描述、一個 `bash` tool、自己管理 context 嘅能力，同埋每輪顯示 context / token / 成本 / 時間嘅計量表，其他嘢全部由模型自己決定。README 話喺 5 個 benchmark、3 個模型家族、11 個設定之下，Freehand 每個設定都係分數最高兼成本最低，對比 first-party harness 平均高 5.1 分、平 45%。佢有 terminal、`freehand web` 瀏覽器介面同 beta 桌面 app，亦可以經 ACP v1 俾編輯器用。官方講明冇 sandbox，模型嘅指令用你嘅權限直接執行，而且弱啲嘅模型用傳統 harness 會更好。

## Key facts

- **What**: a Python coding-agent harness (MIT, Alpha) with one `bash` tool, a purely descriptive runtime prompt (~0.35K tokens before the task), model-set command timeouts and detached jobs, and model-managed context; automatic compaction exists but is off by default. Implementation partly adapted from `badlogic/pi-mono`. Paper: arXiv 2612.02442.
- **Install**: `curl -LsSf https://raw.githubusercontent.com/microsoft/FreeHand/main/install.sh | sh`, or `pip install freehand-ai` / `uv tool install freehand-ai` (Python 3.10+). macOS and Linux (WSL2 works); native Windows "coming soon".
- **Use**: `freehand login` (ChatGPT Plus/Pro, or an OpenAI / Anthropic API key), then `freehand` in a project, `freehand -c` to continue, `freehand -p "fix the failing test"` headless, `freehand web` for the browser UI, `freehand acp` for ACP v1 clients. Unsigned desktop previews on GitHub Releases.
- **Claims**: across 11 settings (GPT-6-astra, Claude Opus 5.5, Gemini 4 Carbon on five benchmarks) highest score and lowest cost in every one; vs first-party harnesses +5.1 points at 45% lower cost; other harnesses took 17–62% longer in a controlled rerun. Self-reported by the authors.
- **Safety**: "Freehand has no sandbox: the model's commands run with your permissions and nothing asks first." Run it in a container or VM for untrusted code.
- **Numbers**: 11,550 stars / 909 forks on 2026-12-14; created 2026-11-17; +7,385 stars in the 7-day window (GitHub search API).

## 點解值得留意

- 2026-W50 hot list 第一名（heat 0.80，GitHub 單平台）：一星期 +7,385 stars（過 3,000 增長門檻 2.46 倍），總數 11,547 亦過咗新 repo 10,000 門檻。詳見 [[hot-list/2026-W50|hot-list/2026-W50]]。
- 同一星期 Anthropic 發表 "Unhobbling agent harnesses"（[[pages/20261214-unhobbling-agent-harnesses-claude-blog]]），兩邊講同一件事：模型越強，harness 入面預設嘅規則、工具同 workflow 越似枷鎖。值得對照 vault 自己嘅 CLAUDE.md / routine prompt 有幾多「驗證儀式」可以拎走。
- 冇 sandbox：試之前照 vault 規則用 container / VM，唔好喺 Obsidian vault 資料夾直接跑。

## Source

- https://github.com/microsoft/FreeHand — microsoft — created 2026-11-17
- Reader: raw.githubusercontent.com README.md (curl), GitHub search API (`gh api`) for counts. Raw text in `raw/20261214-freehand-agent-harness-leaves-decisions-to-model.md`.

## Related

- [[hot-list/2026-W50]]
- [[pages/20261214-unhobbling-agent-harnesses-claude-blog]]
- [[pages/20261019-harness2-recursive-agent-harnessing]]
