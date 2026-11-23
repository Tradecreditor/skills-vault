---
title: "erkamyaman/rust-anything — rust-anything: rewrite an app in Rust with your coding agent, one piece at a time, proven against a recording"
slug: 20261123-rust-anything-agent-rust-rewrite-with-proof
type: repo
status: draft
source_url: "https://github.com/erkamyaman/rust-anything"
source_platform: github
author: "erkamyaman (erKam Yaman)"
published: "2026-11-16"
captured_at: "2026-11-23T08:16:00Z"
captured_by: "routine:weekly-hot-list"
canonical_id: "github:erkamyaman/rust-anything"
engagement: "stars=8222 forks=664 (2026-11-23; created 2026-11-16, so the total is the 7-day gain)"
tags: [hot-list, 2026-W47, claude-code, codex, mcp, agent-skills, rust, code-migration, performance, coding-agents]
related: [hot-list/2026-W47]
needs_manual_text: false
---

## 摘要

rust-anything 係一個幫你用 coding agent 將 app 逐塊改寫成 Rust 嘅工具，重點係「證明改寫冇改變行為」：先錄低原本 app（Node.js / TypeScript、Python、C、Go、Ruby、Java、Kotlin）對大量生成輸入嘅回應，再由 agent（或者你）寫 Rust，每一塊都要同錄音逐個 case 對得上、過埋 `gate` 先會啟用，最後可以 `app lift` 變成純 Rust app，原本嘅 code 唔會郁。亦可以只搬慢嗰部分：`rust-anything go --agent claude -- python3 app.py` 會 profile、揀最值得搬嘅函數、錄音，再交畀 agent。佢自帶 MCP server 同 workflow skill，`rust-anything setup` 會登記到 Claude Code、Codex、Cursor、Gemini CLI 同 OpenCode。README 舉例：Prettier 19 倍快、json-server 由 74 MB 跌到 3.5 MB 記憶體，輸出逐 byte 一樣。

## Key facts

- **What**: a CLI + MCP server + agent skill (MIT, Rust) that records the original program's behaviour, scaffolds a Rust crate and wrapper (`bridge`, on napi-rs / PyO3 / wasm-bindgen), replays every recorded case against the port (`diff`), and only switches a unit on when all match and `gate` passes; `app lift` produces a pure Rust app.
- **Agent use**: `rust-anything go --agent claude|codex -- <command>` profiles a slow run, picks the outermost hot function, records it and hands `src/port.rs` to the agent (without `--agent` it writes `TASK.md`). `rust-anything report` writes REPORT.md + card.svg for a PR; `disable` returns to the original byte for byte.
- **Install**: `cargo install rust-anything` then `rust-anything setup` (registers the MCP server and skill with Claude Code, Codex, Cursor, Gemini CLI, OpenCode; `--remove` undoes it). Or `npm install -g rust-anything`, prebuilt binaries, Claude Code `/plugin install rust-anything --marketplace erkamyaman/rust-anything`, Codex `codex plugin marketplace add erkamyaman/rust-anything`.
- **Claims (README, Apple M4)**: Prettier 3.6.2 on 2,360 files 128.6 s → 6.9 s (17,224/17,224 recorded runs byte-identical); json-server idle memory 74 MB → 3.5 MB, 514/514 HTTP cases match; Fuse.js 91.2 ms → 2.8 ms per query; ffmpeg libavutil port matches 226,447 recorded calls at roughly C speed.
- **Caveat (README)**: `record` / `replay` run your code many times on generated inputs, including any file, database or network side effects: run on a copy with a test database and no production credentials. It can only catch what the recording covers.
- **Numbers**: 8,222 stars / 664 forks on 2026-11-23, created 2026-11-16 12:10 UTC, so the total is the gain. Clears the gain gate (3,000). Single-source heat 0.40 x min(2, 8,222 / 3,000 = 2.74) = **0.80**.

## 點解值得留意

- 2026-W47 hot list 第三名（heat 0.80，GitHub 單平台，一個星期內由零到 8,222 stars），詳見 [[hot-list/2026-W47|hot-list/2026-W47]]。Trendshift badge 顯示佢係當日第 2、當週第 6 名 repo。
- 「錄低原本行為 → agent 改寫 → 逐 case 驗證先上線」係將 coding agent 用喺大型遷移嘅一個可重用模式，同 craft-anything / rea 嗰類「X-anything」agent 工具一脈相承，但多咗可驗證嘅閘門。
- 同週 Trendshift 亦見到 `EL4CTEO/fast-anything`（「唔好全部改寫，只改寫慢嘅 5%」，+2,377），兩者可以對照睇。

## Source

- https://github.com/erkamyaman/rust-anything — erkamyaman (erKam Yaman) — created 2026-11-16
- Reader: raw.githubusercontent.com README.md (curl), GitHub search API (`gh api`) for counts. Raw text in `raw/20261123-rust-anything-agent-rust-rewrite-with-proof.md`.

## Related

- [[hot-list/2026-W47]]
- [[pages/20261109-craft-anything-rebuild-any-software-with-agents]]
- [[pages/20261012-rea-reverse-engineer-anything]]
