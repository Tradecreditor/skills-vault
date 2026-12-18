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
1. **Jev pilot 2a 停定減**（12-18 Jeff 決定：停，2b 唔做；已推上 `main`）：5 個星期 0 個改寫，每日約 40 次 call。建議：停咗佢（`routines/github-stars-sync.md` step 5b），或者改做每星期一次 / README 改過先問。2b（S1）建議 no-go。
2. **`JINA_API_KEY`** 仲未加（W46–W50 每個 reader 都係 `jina` 唔係 `jina+key`；W46 Trendshift 被 Jina 拒）。Exa 嘅 credit 12-17 又用晒（402），所以 Jina 冇 key 嗰陣後備都冇。
3. **Branch 清理**：約 60 條舊 branch（agent 嘅 proxy 唔俾刪）。有工作未入 `main` 嘅：`claude/jolly-maxwell-mcnof1`（10-24 decision-model test pack）、`claude/brave-albattani-9bsmqb`（11-09 檢討 + 7 張 Backlog 卡）、`claude/intelligent-einstein-231zgk`（11-09 caveman capture，大概已經俾 12-16 嘅 `skills/caveman` 取代）。要邊樣留、邊樣棄。
4. **Projects HQ rollout**：`tracking-projects-in-notion` 自 11-11 被 reject。12-18 Jeff 揀咗「先顯示 block、確認先寫」，已改好推上 `main`，等下一次 `skill-review` 再審。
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

## Branch 清理（2026-12-18，Jeff 話試刪）
刪唔到：`git push --delete` 俾 proxy 拒（HTTP 403），GitHub REST API 嘅 DELETE 俾 auto-mode 權限檢查拒咗，所以冇刪任何 branch。

**可以安全刪嘅 16 條**（內容全部已經喺 `main`；要還原：`git push origin <sha>:refs/heads/<branch>`）：

| Branch | Tip |
|---|---|
| `claude/admiring-brown-c15ks3` | `339dd1fa0828` |
| `claude/admiring-brown-nvyi7l` | `afca3a26715b` |
| `claude/admiring-brown-qil43t` | `dacad6a4003c` |
| `claude/admiring-brown-u3l27u` | `7a017f2e2173` |
| `claude/clever-ride-3p8fn5` | `e1e76a86118f` |
| `claude/clever-ride-3p8fn5-probe` | `03fc60a87820` |
| `claude/eager-hamilton-ne6k3y` | `9364bdc60a23` |
| `claude/funny-cori-2ugc7a` | `864ff153cb71` |
| `claude/great-shannon-i9zmiv` | `f652afee0d22` |
| `claude/keen-archimedes-3kbu24` | `9988f957f665` |
| `claude/keen-archimedes-94efra` | `dd4944f7fd32` |
| `claude/keen-archimedes-cgjdpn` | `e967caf4d7be` |
| `claude/keen-archimedes-nxitax` | `42dc1803ecd6` |
| `claude/keen-archimedes-q6jka7` | `f003a97aca62` |
| `claude/projects-hq-auto-area` | `0cd71abba8d9` |
| `ccr-051ce071-idc8zh` | `21002914c4cf` |

`ccr-051ce071-idc8zh` 嘅 fix 已經 cherry-pick 咗落 `main`（`c2ca4e7`），淨低嘅差異只係舊版 `handoff.md` 同 `skills/README.md`。

**暫時唔好刪**：
- 約 45 條 2026-10-25 之前嘅舊 branch（`admiring-brown-*`、`modest-bardeen-*`、`keen-archimedes-qqqruk` 等）：`main` 嘅歷史喺 10-25 左右重寫過，呢啲 branch 同 `main` 冇共同祖先，入面嘅 `CLAUDE.md`、`routines/` 等係舊版本，大概全部過時，但自動比對證明唔到，要逐條睇或者 Jeff 一次過決定。
- `hot-list/2026-W39` 至 `W43`：舊 hot list PR 嘅 branch（W43 已 merge），等 Jeff 確認先刪。
- 下面三條有未入 `main` 嘅工作。

**三條有未入 `main` 工作嘅 branch**：
1. `claude/brave-albattani-9bsmqb`（2026-11-09）：上一份表現檢討 `outputs/20261109-vault-performance-review.md`，加 `outputs/20261109-proactive-skill-db-backlog.md`，入面有 7 張「主動推介 skill」卡嘅設計：按 project 配對推介 skill、外部 skill 目錄、登記 PC 上非 vault skill、記錄 skill 用量、自動清積壓、按需求搵 skill、修好 `model-tiering`（已喺 11-12 批咗）。純文件，冇改 code。
2. `claude/jolly-maxwell-mcnof1`（2026-10-24）：決策模型對比測試包 `outputs/20261024-decision-model-test-pack/`，有 258 題（topical、in_scope、type/topic、same_item 四組），用嚟比較 Jev 1.13/1.14、Cloudflare Clef、Strands Decider 同一般 LLM，附 `pack.py` 同 prompt。純 `outputs/`，冇改 routine。
3. `claude/intelligent-einstein-231zgk`（2026-11-09）：caveman 嘅 capture（`raw/` + `wiki/pages/`）同 draft skill `using-caveman-mode`。**已經被取代**：`main` 有 `wiki/stars/JuliusBrussee--caveman.md`（同一個 canonical_id，dedupe 會擋）、`skills/saving-tokens-with-caveman` 同 12-16 加嘅 `skills/caveman`。建議棄。

## 之後再做咗（2026-12-18）
- **Skill review**：照 `routines/skill-review.md` 逐步行，`tracking-projects-in-notion` 同 `tracking-skill-installs-in-notion` 都 PASS。之後有個新 capture（`using-rfp-responder`）係 draft，等下一次 `skill-review`。
- **Threads 驗證**：13 個 topic 用 `site:threads.com` 搜，10 個有結果（以前 0 個）。
- **Jina key**：Jeff 唔加，之後唔再問。
- **`needs_manual_text`**：Devin reel 用 Supadata 攞到逐字稿，10 → 9；code-and-chill reel 冇講嘢，要人手補；其餘 7 個係圖片 carousel、X 長文圖或者 YouTube（vault 規定唔用 Supadata），冇 no-login reader 攞到，要 Jeff 貼文字或者 deprecate。
- **Deprecate（Jeff 揀）**：7 個內容只喺圖片／影片嘅 page 改做 `status: deprecated`，有 `deprecated_reason`，冇刪檔：7 repos carousel、chase.h.ai ponytail、okaashish、Claude Tips 6 prompts、code-and-chill、Kelly Tsai、等號。保留 2 個：loops-and-graphs X post（`raw/` 有成篇 quoted article，改做 `needs_manual_text: false`）同 Opus 5.5 showreel（價值係 X 上面嗰條 prompt 同工具清單）。`needs_manual_text` 9 → 1。`vault-lint` check 6 唔再計 deprecated。
- **Draft page（約 126 個 > 30 日）**：64 個係 GitHub repo（42 個喺 `wiki/stars/`），其餘係 IG／Threads／X 帖同短片，主題多數係 agent-tooling（26）、video-gen（8）、repo-picks、model-comparison（各 5）。佢哋停喺 `draft` 唔係因為有問題，而係 vault 冇任何步驟會將 page 改做 `verified`。規則等 Jeff 揀。
- **Vault review page**（Jeff 揀咗唔用規則，要一個工具）：claude.ai 私人頁面「Vault review」列出 164 個 draft（76 repo、62 個帖同片、26 個 skill），逐個睇摘要、Key facts、原文，撳批准或者拒絕。決定存喺頁面，之後叫 Claude「套用 vault review 決定」就用 `scripts/review_queue.py apply` 寫入 vault。
