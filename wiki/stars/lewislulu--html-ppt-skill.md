---
title: "html-ppt-skill"
slug: lewislulu--html-ppt-skill
type: repo
status: verified
source_url: "https://github.com/lewislulu/html-ppt-skill"
source_platform: github
author: "lewislulu"
published: "2026-04-15"
captured_at: "2026-09-19T11:09:28.036052Z"
captured_by: "routine:github-stars-sync"
canonical_id: "github:lewislulu/html-ppt-skill"
engagement: "stars=8430 forks=722"
tags: [agent-skills, presentation, slides, html, css, javascript]
related: [hakimel--reveal.js, zarazhangrui--frontend-slides, hugohe3--ppt-master]
needs_manual_text: false
---
## 摘要

html-ppt-skill 係一個界面畀 AI agent 用嘅 HTML 簡報生成 Skill,一鍵就可以整出專業感嘅靜態網頁簡報,唔使起 build,純 HTML/CSS/JS 就搞掂。內置 36 個主題、15 個完整 full-deck 範本、36 種單頁版面同 47 種動畫(27 個 CSS 動畫 + 20 個 canvas FX 特效),仲有全新嘅「演講者模式」:按 S 鍵開一個獨立視窗,四張可拖拉嘅磁性卡片同時顯示目前頁、下一頁預覽、逐字講稿同計時器,兩個視窗用 BroadcastChannel 保持同步。安裝方式除咗 `npx skills add` 之外,仲支援手動複製資料夾去 Claude Code、Codex、Cursor 等唔同 agent 嘅 skills 目錄,亦可以喺完全冇網絡嘅環境下離線運作(只有 Google Fonts 呢個遠端依賴會 fallback 返用系統字體)。

## Key facts

- **Repo**: [lewislulu/html-ppt-skill](https://github.com/lewislulu/html-ppt-skill)
- **Install**: `npx skills add https://github.com/lewislulu/html-ppt-skill`
- **Stars**: 8,430 | **Forks**: 722
- **Language**: HTML
- **License**: MIT License
- **Topics**: N/A

## 點解值得留意

呢個 skill 對成日要用 AI 快速出簡報、圖文或者小紅書貼文嘅人幾岩,因為佢完全零 build、離線都可以用,又支援中英文雙語排版(內置 Noto Sans/Serif SC)。演講者模式嘅設計(iframe 隔離預覽、無刷新切換頁)值得留意,係一個幾靚嘅工程實踐範例。

## Source

- URL: https://github.com/lewislulu/html-ppt-skill
- Created: 2026-04-15
- Reader: routine:github-stars-sync

## Related

- [[hakimel--reveal.js|reveal.js]] — 同屬零依賴嘅純 HTML 簡報方案。
- [[zarazhangrui--frontend-slides|Frontend Slides]] — 兩者都主打俾非設計師用嘅視覺化簡報生成 skill。
- [[hugohe3--ppt-master|ppt-master]] — 都係簡報生成 skill，可比較純 HTML 同原生 PPTX 兩種取向。
