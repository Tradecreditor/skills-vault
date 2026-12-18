# Routine 同 vault 表現檢討（2026-11-12 → 2026-12-18）

上一份：`outputs/20261109-vault-performance-review.md`，但佢一直卡喺 branch `claude/brave-albattani-9bsmqb`，未入過 `main`（`git show origin/claude/brave-albattani-9bsmqb:outputs/20261109-vault-performance-review.md`）。
數據來源：`git log origin/main`、`outputs/health/` W47–W51、`wiki/hot-list/` W46–W50、`list_triggers`、四個 Routine 最近一次 run 嘅 transcript（2026-12-14 / 12-17）、GitHub API（branches、PR、ruleset）。

## 一句總結
**Routine 準時、穩定，但有兩樣嘢靜靜雞壞咗幾個星期都冇人發現：Threads 搜尋（5 個星期全部 0 結果）同 Jev pilot 2a（約 1,500 次 call，0 次有用）。** 仲有兩份已經寫好、測試過嘅工作（一個 bug fix、一份檢討）卡喺 branch，冇 PR、冇 merge。

## 關鍵數字
| 指標 | 數字 | 評價 |
|---|---|---|
| `weekly-hot-list` | W46–W50，5/5 個星期一準時推上 `main`；每次約 12.7 分鐘、US$3.4 | ✅ |
| `vault-lint` | W47–W51，5/5；每次約 70 秒、US$0.33 | ✅ |
| `skill-review` | 每日跑；批咗 3 個（`auditing-agent-skills` 11-13、`modernizing-web-code-with-guidance` 11-14、`caveman` 12-17），0 個 reject | ✅ |
| `github-stars-sync` | 每日跑；有新 star 嘅 4 日先 commit；Notion sync `unchanged=13`、Skill Installs `updated=15`（12-17） | ✅ |
| `capture-link` | 0 次 capture；唯一一次 run（12-01）係手動 Run now，冇 URL | ➖ |
| 條目 | 140 → 151（大部分係 hot list winner） | ✅ |
| Hot list 產出 skill | W46–W50：**0** 個 | ⚠️（11-09 已經提過） |
| Threads 搜尋 | W46–W50 每星期 13 次 `site:threads.net`，**全部「No results」**（W46 靠 Exa 搵到 4 個） | ❌ 已修 |
| fxtwitter | 每星期都爆 cap（40），有 21–54 個 Jev 判 in-scope 嘅 X post 冇核實；W48、W50 多咗 1–2 次 request | ⚠️ |
| Jev pilot 2a（stars） | 5 次有記錄嘅 run：`40/37/2/0`、`36/33/2/0`、`28/25/2/0`、`39/36/2/0`、`42/39/2/0`，**0 次要改寫**；fallback 每次都係 `upstash/context7` | ❌ 要 Jeff 決定 |
| Jev pilot 2a 可見度 | 11-22 → 12-16 冇 stars commit，lint W49–W51 都話「冇 `jev:` line」但照樣 ✅ | ⚠️ |
| `_snapshot.json` | 1,266 → 1,753 個 repo；177 個 resolve 唔到但每星期都再試（最舊由 10-05 開始） | ⚠️ 已修 |
| Draft pages > 30 日 | 101 → 129 | ❌（Jeff） |
| `needs_manual_text` > 14 日 | 10，5 個星期冇變 | ❌（Jeff） |
| Projects HQ board | violations 12 → 31；本 repo 3 張卡 Waiting on Jeff 32–33 日 | ❌（Jeff） |
| Stale branches | 約 60 條，當中 3 條有未入 `main` 嘅工作 | ⚠️（Jeff 刪） |

## 搵到嘅問題同處理

### 已經喺 branch `claude/brave-cori-3k5hjd` 修好（merge 落 `main` 之後下次 run 生效）
| # | 問題 | 證據 | 修正 |
|---|---|---|---|
| 1 | Threads 搜尋全死 | W46–W50 `## 方法`；2026-12-18 實測：`site:threads.net` → "No results found"，`site:threads.com` → 6 個結果 | `routines/weekly-hot-list.md` 1c 同 `_config.yaml` `sources.threads` 改用 `site:threads.com`；講明結果多數係 profile 頁，要讀 profile 搵返對應 post |
| 2 | `generated_at` 係估嘅 | W47–W50 全部係 `:25` / `:30`，仲遲過 commit 時間（例如 W50 寫 09:30，commit 09:18） | 改用 `date -u` |
| 3 | Snapshot 只加唔減 | W50：177 個 resolve 唔到，最舊 as_of 2026-10-05 | 連續 28 日以上 resolve 唔到（又冇 `wiki/stars/` note）就刪，`## 方法` 報數 |
| 4 | Lint check 2 永遠 ⚠️ | 42 個 star note 冇 `raw/`，lint 自己都寫「by design」，連續 5 個星期 | `routines/vault-lint.md` check 2 豁免 `wiki/stars/` |
| 5 | Lint check 6 誤報 | W50 話 `vault-capture`（`verified`）係「從未 review 嘅 draft」 | check 6 寫明只有 `vault_status: "draft"` 先算 draft；`verified` 冇 review_report 係正常 |
| 6 | 排程文件過時 | `list_triggers`：2026-12-06 起全部改咗 `CRON_TZ=Europe/London`；文件仲寫 UTC / HKT | `routines/README.md` 同四個 routine 檔頭寫返實際 cron |
| 7 | Skill Installs bug fix 卡喺 branch | `ccr-051ce071-idc8zh`（11-13）：喺 home folder 開 session 會將全機 skill 當成 project `user` 再寫一次（79 行）；冇 PR | Cherry-pick 咗落嚟，28 個 test 過；`tracking-skill-installs-in-notion` 返 `draft` 等 `skill-review` |
| 8 | `CLAUDE.md` / `AGENTS.md` 講 ruleset 嘅 required checks 係空 | GitHub API：`required_status_checks` = `guard` | 改返；handoff 嗰個 open loop 拎走 |
| 9 | 3 個空 `## Related` | lint W47–W51 | `GoogleChrome--modern-web-guidance`、`addyosmani--agent-skills`、`joe2643--qwen3-asr-cantonese-hk` 填咗（加 `m-bain--whisperX` 反向 link）；`peach-mitao--peach` 同 `20261019-code-and-chill-team-dashboard` 搵唔到真正相關嘅頁，冇硬塞 |
| 10 | Agent-team clean-up 卡要「睇 Routine transcript」 | 2026-12-18 讀咗 stars-sync、skill-review、hot-list、lint 各一次 run | 冇任何 Matt Pocock skill 自己啟動；嗰半張卡完成 |

### 要 Jeff 決定（handoff In flight 已更新）
1. **Jev pilot 2a 停定減**：5 個星期 0 個改寫，每日約 40 次 call。建議：停咗佢（`routines/github-stars-sync.md` step 5b），或者改做每星期一次 / README 改過先問。2b（S1）建議 no-go。
2. **`JINA_API_KEY`** 仲未加（W46–W50 每個 reader 都係 `jina` 唔係 `jina+key`；W46 Trendshift 被 Jina 拒）。Exa 嘅 credit 12-17 又用晒（402），所以 Jina 冇 key 嗰陣後備都冇。
3. **Branch 清理**：約 60 條舊 branch（agent 嘅 proxy 唔俾刪）。有工作未入 `main` 嘅：`claude/jolly-maxwell-mcnof1`（10-24 decision-model test pack）、`claude/brave-albattani-9bsmqb`（11-09 檢討 + 7 張 Backlog 卡）、`claude/intelligent-einstein-231zgk`（11-09 caveman capture，大概已經俾 12-16 嘅 `skills/caveman` 取代）。要邊樣留、邊樣棄。
4. **Projects HQ rollout**：`tracking-projects-in-notion` 自 11-11 被 reject，等 Jeff 揀規則。
5. **積壓**：129 個 draft page、10 個 `needs_manual_text`：verify / deprecate，或者用 11-09 檢討第 5 點嘅自動規則。
6. （可選）fxtwitter cap 40 每星期都唔夠；fxtwitter 免費，加到 60 可以多核實約 20 個 post。

## 11-09 檢討嗰 5 個問題而家點
| 11-09 問題 | 12-18 |
|---|---|
| 收藏 ≠ 使用 | 未有新數據；Skill Installs `draft-installed=0` |
| 入口萎縮 | Jeff 自己貼 link 嘅 capture 5 個星期都係 0（12-16 加咗 `caveman` skill） |
| Hot list 唔產出 skill | 仍然 0；W48–W50 理由：winner 本身已經有 skill，wrapper 只會重複 |
| 積壓 | draft 94 → 129 |
| Board 過時 | 本 repo 3 張卡 stale 32–33 日；成個 board violations 31 |
