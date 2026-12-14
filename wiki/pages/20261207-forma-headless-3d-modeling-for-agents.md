---
title: "wrong-nebula/forma — Forma: a ~1.7 MB pure-Rust headless 3D modeling engine for AI agents (CLI, WASM, MCP server)"
slug: 20261207-forma-headless-3d-modeling-for-agents
type: repo
status: draft
source_url: "https://github.com/wrong-nebula/forma"
source_platform: github
author: "wrong-nebula"
published: "2026-12-02"
captured_at: "2026-12-07T09:20:00Z"
captured_by: "routine:weekly-hot-list"
canonical_id: "github:wrong-nebula/forma"
engagement: "stars=11866 forks=968 (2026-12-07; created 2026-12-02, so the total is the week's gain)"
tags: [hot-list, 2026-W49, mcp, agent-skills, 3d, cad, blender, rust, wasm, agent-tooling]
related: [hot-list/2026-W49]
needs_manual_text: false
---

## 摘要

Forma 係一個專為 AI agent 而寫嘅純 Rust 無頭（headless）3D 建模引擎，目標係取代 headless Blender 嘅建模、boolean 同預覽流程：一個約 1.7 MB 嘅原生 binary（WASM 版約 0.8 MB），代替 953 MB 嘅 Blender 加脆弱嘅 `bpy` script。Agent 用宣告式嘅 `Forma-Pipe` 語言（例如 `box | bevel | shell | cut`）同語意 selector 去砌模型，內置零 GPU 嘅四視圖渲染、尺寸藍圖、幾何 lint，輸出 GLB / STL / OBJ / STEP 等格式。佢有 MCP server（4 個 tool，約 900 tokens）、`SKILL.md`、`AGENTS.md` 同 GBNF 文法，可以直接俾 Claude Code、Codex、Cursor、Antigravity 用。README 自報對比 Blender 5.3：冷啟動快約 77–89 倍、completion tokens 少 3.49 倍、pass rate 由 79.1% 升到 95.5–100%。

## Key facts

- **What**: pure-Rust polyhedral / B-rep modeling kernel with manifold CSG booleans, bevel, shell, subsurf, loft, sweep, thread, text3d, patterns; transactional snapshots; built-in studio PNG renderer and SVG blueprints; importers for `.glb` / `.obj` / `.stl`; decimation; exports including GLB, STEP, 3MF.
- **Install / run**: zero-install `npx -y forma-3d eval --strict --out part.glb script.forma`; native `git clone https://github.com/wrong-nebula/forma && cargo build --release`.
- **MCP**: `{"mcpServers": {"forma": {"command": "npx", "args": ["-y", "-p", "forma-3d", "forma-3d-mcp"]}}}` — tools `eval`, `inspect`, `tx`, `export`. CLI: `forma spec` (~485-token language reference), `forma lint --json`, `forma render`, `forma draw`.
- **Agent setup**: paste "Run `curl -fsSL https://raw.githubusercontent.com/wrong-nebula/forma/main/docs/agent-setup.md`, read all of it, and set up Forma for me." into a coding agent; ships `SKILL.md`, `AGENTS.md`, `llms.txt`, `grammar/forma_pipe.gbnf`.
- **Numbers**: 11,866 stars / 968 forks on 2026-12-07; created 2026-12-02, five days before the run. Licence GPL-3.0. README benchmarks (self-reported) against stock headless Blender 5.3: cold start 1,306.8 ms → 15.3 ms; 12-model completion tokens 294,661 → 84,551; pass rate 79.1% → 95.5–100%; peak RSS 223 MB → 6–14 MB.

## 點解值得留意

- 2026-W49 hot list 第二名（heat 0.80，GitHub 單平台）：建立五日就 11,857 stars，即係一星期增長 11,857，遠超 3,000 門檻；同分項目之中實測增長最大。詳見 [[hot-list/2026-W49|hot-list/2026-W49]]。
- 「為 agent 重寫一個 headless 工具」嘅例子：細 binary、細 tool schema、宣告式語言、確定性 lint，正正係 agent 最需要嘅 token 同可靠度優化；同本週 Blender 類 skill（EL4CTEO/blender-skills、okimesem1983/blender-ai-mcp-addon）同一個方向，但係直接取代 Blender。
- Benchmark 係作者自報；第三方 MCP server，安裝前照 vault 規則先 review / 掃描（`skills/scanning-agent-skills`）。

## Source

- https://github.com/wrong-nebula/forma — wrong-nebula — created 2026-12-02
- Reader: raw.githubusercontent.com README.md (curl), GitHub search API (`gh api`) for counts. Raw text in `raw/20261207-forma-headless-3d-modeling-for-agents.md`.

## Related

- [[hot-list/2026-W49]]

## Notes
- also trending 2026-W50 — the repo was renamed to `wrong-nebula/sculta` (Sculta, `Sculta-Pipe`; the old name no longer resolves in GitHub search, same created date 2026-12-02 and the same headless-Blender benchmark table): 24,746 stars on 2026-12-14, +12,889 since 11,857 on 2026-12-07 (GitHub search API); dedupe "update" entry, gain >= 10,000. Licence now GPL-3.0; README describes "~1.7 MB native / ~0.8 MB WASM". Also on the Trendshift list — [[hot-list/2026-W50]]
