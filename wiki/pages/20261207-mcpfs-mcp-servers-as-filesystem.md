---
title: "openai/mcpfs — mcpfs: mount MCP servers as a read-only filesystem (tools become commands, skills become folders)"
slug: 20261207-mcpfs-mcp-servers-as-filesystem
type: repo
status: draft
source_url: "https://github.com/openai/mcpfs"
source_platform: github
author: "openai"
published: "2026-12-01"
captured_at: "2026-12-07T09:20:00Z"
captured_by: "routine:weekly-hot-list"
canonical_id: "github:openai/mcpfs"
engagement: "stars=2747 forks=152 (2026-12-07; created 2026-12-01, so the total is the week's gain); X @mathieu_brglt likes=3344 reposts=324 views=310323"
tags: [hot-list, 2026-W49, mcp, agent-tooling, filesystem, fuse, virtio-fs, agent-skills, rust, openai]
related: [hot-list/2026-W49]
needs_manual_text: false
---

## 摘要

mcpfs 係 OpenAI 喺 2026-12-01 開源嘅 Rust 工具，將一個或多個 MCP server 掛載成唯讀檔案系統：tool 變成可以直接執行嘅 shell 指令、resource 變成檔案、skill 變成資料夾（每個都有 `SKILL.md`）。Agent 唔使一開始就將所有 tool 定義塞入 context，而係用 `ls`、`cat`、`--help` 同 Unix pipe 按需要搵同組合能力。支援本機 Linux FUSE，亦可以經 vhost-user virtio-fs 俾 VM 入面嘅 guest 用，適合 sandbox 入面跑嘅 agent。官方講明係 developer demo、未 production ready，只應該掛自己信任嘅 MCP server。

## Key facts

- **What**: three Rust binaries — `mcpfs-fusefs` (local FUSE mount), `mcpfs-virtiofs` (vhost-user virtio-fs backend for a VM) and `mcpfs` (guest helper). Layout per server: `search`, `resources/...`, `skills/<name>/SKILL.md`, `tools/<tool>` (Bash scripts carrying their schema in comments; `--help` prints it).
- **Build**: `cargo build --workspace --locked --release` on Linux (needs a C compiler, `pkg-config`, OpenSSL headers). Demo: `./examples/fuse-single/run.sh`.
- **Use**: `target/release/mcpfs-fusefs mount https://developers.openai.com/mcp /tmp/openai-docs`, then `ls /tmp/openai-docs/tools`, `.../tools/search_openai_docs --pretty --query '...' --limit=1`, `fusermount3 -u -- /tmp/openai-docs`. Multiple servers: `mount /tmp/mcp --server docs <url> --server local stdio:// --command <prog>`; merged `tools/`, `resources/`, `skills/` views with `server:` prefixes on collisions.
- **Auth / safety**: bearer token from `MCPFS_BEARER_TOKEN` (or `--bearer-token-env` per named server); use `https://` with tokens. Mounting processes the server catalog immediately; whoever can run the mounted tools acts with the backend's MCP credentials. "Developer demo, not production ready."
- **Limits**: 262,144 projected nodes and a 64 MiB catalog budget per mount; per-server cache 256 entries / 16 MiB / 30 s TTL; 5 s cancel on a silent request; skills follow the MCP Skills extension with SHA-256 digest checks.
- **Numbers**: 2,747 stars / 152 forks on 2026-12-07, created 2026-12-01 (in the window, so the total is the gain). X: [@mathieu_brglt](https://x.com/mathieu_brglt/status/2128986533965525300) 3,344 likes / 324 reposts / 310,323 views / 4,390 bookmarks (fxtwitter). Licence Apache-2.0.

## 點解值得留意

- 2026-W49 hot list 第一名（heat 0.94），本週唯一喺兩個平台都過門檻嘅項目：GitHub topical gain 門檻（2,745 / 1,500，Jev topical 0.88）加 X 單帖 likes 門檻（3,344 / 2,000），亦係本週社交規則嘅來源。詳見 [[hot-list/2026-W49|hot-list/2026-W49]]。
- 「MCP 變檔案系統」直接處理 tool 定義食 context 嘅問題，同 vault 入面 Agent Skills 漸進披露（progressive disclosure）嘅諗法一致；`skills/` 目錄將 MCP Skills extension 嘅 skill 變成普通 `SKILL.md` 檔，任何識讀檔嘅 agent 都用得。
- 第三方、未 production ready：試之前照 vault 規則先做 review / 掃描（`skills/scanning-agent-skills`），只掛信任嘅 server。

## Source

- https://github.com/openai/mcpfs — openai — created 2026-12-01
- X: https://x.com/mathieu_brglt/status/2128986533965525300 — @mathieu_brglt — 2026-12-04
- Reader: raw.githubusercontent.com README.md (curl), GitHub search API (`gh api`) for counts, fxtwitter for the post. Raw text in `raw/20261207-mcpfs-mcp-servers-as-filesystem.md`.

## Related

- [[hot-list/2026-W49]]
