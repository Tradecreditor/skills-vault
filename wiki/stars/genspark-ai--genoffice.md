---
title: "genoffice"
slug: genspark-ai--genoffice
type: repo
status: draft
source_url: "https://github.com/genspark-ai/genoffice"
source_platform: github
author: "genspark-ai"
published: "2026-07-31"
captured_at: "2026-12-18T07:06:00Z"
captured_by: "routine:github-stars-sync"
canonical_id: "github:genspark-ai/genoffice"
engagement: "stars=15298 forks=2038"
tags: ["office-suite", "docx", "xlsx", "pptx", "pdf-editor", "claude-code", "skills", "local-first"]
related: []
needs_manual_text: false
---
## 摘要

GenOffice 係一個免費開源、可喺 macOS、Windows、Linux 運行嘅 AI Office 套件，作為 Microsoft Office 嘅替代品。佢可以開啟同儲存原生 `.docx`、`.xlsx`、`.pptx`，亦能編輯 PDF、Markdown 同 HTML，每份文件旁邊有 AI agent。改動會以追蹤修訂同 diff 呈現，可一鍵回滾，而未被改動嘅部分會逐位元組保留，所以文件仍可喺 Word、Excel、PowerPoint 正常使用。文件喺本機處理，只有 AI 呼叫先會送去你揀嘅供應商，可以用自己嘅 key（Claude、OpenAI、Gemini、DeepSeek 等）。佢亦附帶 `genoffice` 命令列同一個 skill，令 Claude Code、Codex、Cursor、Gemini CLI 等 coding agent 可以直接建立、轉換、讀取同編輯真實嘅 Office 檔案，另有 MCP server。

## Key facts

- **Repo**: [genspark-ai/genoffice](https://github.com/genspark-ai/genoffice)
- **Stars**: 15298 | **Forks**: 2038
- **Language**: TypeScript
- **License**: Apache-2.0
- **Last push**: 2026-12-18
- **Install**: desktop builds from the GitHub releases page (macOS, Windows, Linux); `genoffice` CLI and agent skill ship with the app
- **Features**: tracked-change AI edits, local full-text search incl. CJK, Ask AI with citations, PDF to Word/Excel/PowerPoint on-device, MCP server, 20+ UI languages incl. 繁體中文

## 點解值得留意

Jeff 平時要處理報價、發票同簡報，而 GenOffice 令 coding agent 可以喺本機直接改真正嘅 `.docx`／`.xlsx`／`.pptx`，唔使經雲端服務，同 vault 入面嘅 document skills 互補。佢支援繁體中文同 CJK 全文搜尋，又有 MCP，值得試用其 CLI skill。不過專案好新（2026-07 建立），而且 README 講明「隱藏選取內容」只對 app 內 AI 有效，CLI 同 MCP 仍會讀到原文，處理敏感文件要留意。

## Source

- URL: https://github.com/genspark-ai/genoffice
- Created: 2026-07-31
- Reader: raw.githubusercontent.com README + Jina Reader (GitHub API JSON)

## Related

