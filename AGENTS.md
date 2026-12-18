# skills-vault — rules for every agent (Claude Code, Codex, Gemini CLI, OpenClaw, Cursor…)

This repository is Jeff's personal **agent skills vault**: an Obsidian vault, a Karpathy-style LLM wiki,
and an installable library of Agent-Skills folders. AGENTS.md is an identical copy of this file.

## Read this first, in this order
1. `handoff.md` — where the project stands, what is in flight, what to do next (one per project; SOP in `skills/keeping-handoff-docs/SKILL.md`).
   Its "In flight" rows are this repo's cards on Jeff's cross-project kanban (Projects HQ, see that section below).
2. `wiki/hot.md` — what changed recently and this week's hot list.
3. `wiki/index.md` — one row per entry (slug, type, title, platform, captured, status, tags, canonical_id).
4. The page you need: `wiki/pages/<slug>.md`, `wiki/stars/<slug>.md`, or `skills/<name>/SKILL.md`.
Do not grep the whole repo before reading the index; the index exists so you do not have to.

## Folder roles
| Folder | Who writes | What it is |
|---|---|---|
| `inbox/` | anyone | drop zone: Web Clipper clips, half-processed captures, notes for the core agent |
| `raw/` | capture skill only | verbatim source text of every capture. **Immutable**: add only, never edit/rename/delete (CI rejects it for everyone) |
| `wiki/pages/` | agents | compiled notes, one per captured item (frontmatter below); file = `wiki/pages/<slug>.md`, slug = `<yyyymmdd>-<kebab-title>` |
| `wiki/stars/` | github-stars-sync routine | one note per starred GitHub repo; for these the slug **is** `<owner>--<repo>` and the file is `wiki/stars/<slug>.md`. This folder is defined by *who wrote it*, not by `type`: a repo you captured yourself by pasting its link stays in `wiki/pages/` with a date-slug, even though it is also `type: repo`. Do not move pages between the two. |
| `wiki/hot-list/` | weekly-hot-list routine | `YYYY-Www.md` weekly reports, `_config.yaml` thresholds, `_snapshot.json` star snapshots |
| `wiki/index.md`, `wiki/log.md`, `wiki/hot.md` | agents (append/update rows) | catalogue, append-only log, recent context |
| `wiki/reads.base` | core (rarely) | Obsidian Bases view of every `post` / `video` / `article` page, grouped by `topic/*` tag. A live query over `wiki/pages`: nothing to append, a page appears by having the right `type` and a topic tag |
| `skills/<name>/` | agents (drafts) / skill-review routine (reviewer-approved) / core (verified) | Agent-Skills spec folders installable in any agent; folder name == `name` (gerund, e.g. `reviewing-supabase-rls`) |
| `agents/<agent-name>/` | that agent | scratch area for non-core agents; the core agent promotes good material into `wiki/` or `skills/` |
| `outputs/` | agents | long-form answers and `outputs/health/` lint reports. AI long-form output goes here, never into `wiki/pages/`. `outputs/<yyyymmdd>-<feature>/` holds a feature's spec and tickets ("Agent skills" below) |
| `routines/` | core | the prompts used by the cloud Routines (edit here, not in the Routine UI) |
| `commands/` | core | slash commands of the vault's Claude Code plugin (`/skills-vault:projecthq`, `/skills-vault:skillsync`); they run as prompts in every project that installs the plugin |
| `docs/` | core | `docs/agents/` = the configuration the Matt Pocock engineering skills read ("Agent skills" below); `docs/adr/` = decision records, created only when one is written |
| `hooks/` | core | the plugin's hooks (`hooks.json` + scripts), run by Claude Code in every project that has the plugin: today `skill-install-sync` keeps the Skill Installs database current |

## Who is "core" (enforced by the GitHub ruleset on `main` + `.github/workflows/vault-guard.yml`)
- **Core = the repository owner's GitHub account (`Tradecreditor`)**: Jeff's own Claude Code sessions, the Claude Code Routines, obsidian-git on his laptop. Core may push to `main` directly, may delete, may edit protected files.
- **Non-core = any other GitHub account**, e.g. the machine account (`tradecreditor-ui`) whose tokens are given to Codex, Gemini CLI, OpenClaw or custom scripts. Non-core can only land changes through a pull request, and the `guard` check rejects a PR that deletes or renames any file, modifies, renames or deletes anything under `raw/` (adding a new file is allowed), or edits a protected path (`.github/`, `.claude/`, `.claude-plugin/`, `.obsidian/`, `commands/`, `hooks/`, `routines/`, `scripts/`, `supabase/`, `templates/`, `skills/*/scripts/`, `CLAUDE.md`, `AGENTS.md`).
- Identity is the GitHub account behind the token, not the commit author line. If every agent uses the owner's tokens, every agent is core and the guard is only an audit trail.

### How this is actually configured (2026-09-21)
The repository is **public**, which is what makes the ruleset free and lets any agent install from it with
`npx skills add Tradecreditor/skills-vault` without a token. Public means readable, not writable: a stranger
can fork and open a pull request, and nothing changes here until Jeff merges it.
A `main-protection` ruleset on `main` restricts deletions, blocks force pushes and requires a pull request with
1 approval, and its `required_status_checks` list holds `guard` (checked with the GitHub API on 2026-12-18; it was empty
until a check had run on one PR), so a red `guard` blocks a merge. Core pushes bypass it and print "Required status check
"guard" is expected", which is normal. Jeff bypasses the ruleset as repository admin,
so his own sessions and the cloud Routines keep pushing straight to `main`; the machine account does not, so its
only route in is a PR.
Approvals are set to 1 rather than 0 for one reason: at 0 the machine account could merge its own pull request,
and the whole arrangement would be decoration.

### Onboarding a non-core agent (Codex, Gemini CLI, OpenClaw, a script)
Do this when Jeff asks to give one of them access — he asked to be reminded, because the step is easy to skip and
everything appears to work without it, right up until the agent pushes to `main` as him.
1. Give the agent the **machine account `tradecreditor-ui`'s** classic PAT (scope `public_repo`), never Jeff's own
   GitHub credentials. The `main-protection` ruleset tells the two apart by account, not by the commit author line,
   so an agent holding his credentials is core and bypasses every guard in this repo.
2. The agent clones with that token into its own directory. It never runs inside Jeff's Obsidian vault folder.
3. It works on a branch and opens a PR. It cannot push to `main`; that is the point.
4. If the token has expired (they are issued for 90 days), sign in as `tradecreditor-ui` and issue a new one —
   github.com/settings/tokens → Tokens (classic) → `public_repo` only. Nothing else in the vault depends on it,
   so an expired token blocks only this.

## Access rules (all agents)
- Create and edit freely under `inbox/`, `agents/`, `wiki/pages/`, `wiki/stars/`, `wiki/hot-list/`, `skills/`, `outputs/`; append rows to `wiki/index.md`, `wiki/log.md`, `wiki/hot.md`.
- **Never delete or rename files.** To retire an entry set `status: deprecated` and add `deprecated_reason:` in its frontmatter (skills: `vault_status: "deprecated"`).
- **Never modify anything under `raw/`.** A corrected capture is a new file `raw/<slug>-v2.md`.
- `git pull --rebase` before every push. Core captures and every Routine, the weekly hot list included (Jeff, 2026-10-30), push straight to `main`, so agents on any computer get the latest with `git pull`; non-core agents always open a PR (`gh pr create`, then `gh pr merge --auto --rebase` if allowed).
- Non-core agents work in their own clone with their own token; never run inside Jeff's Obsidian folder.
- Never commit secrets or cookies. API keys live in environment variables (Routine secrets, Supabase secrets, local shell).
- **Keep `handoff.md` current.** Any session or agent that changes code, prompts, config, skills, data or the plan updates it before ending and appends one line to its Session log, in the same commit or PR. Routines read it and never edit it; their output goes to `wiki/log.md`, `wiki/hot.md` and `outputs/health/`. Enforced by `scripts/handoff-check.sh`: a Claude Code Stop hook (`.claude/settings.json`) will not let a session end while its branch changed state without touching `handoff.md`, and the PR check `handoff` turns red for any agent that skips it. Captures and Routine output (`raw/`, `wiki/pages/`, `wiki/stars/`, index / log / hot, hot-list reports, `outputs/health/`) are exempt.

## Projects HQ — the kanban for every project (all agents, every session)
Jeff runs ALL his projects (this vault, his other repos, non-repo work) on one board: private Notion page **Projects HQ**,
database **Project Status**, Board view by Status, plus one Board view per project (a tab filtered by its Area; never a
separate database or board per project). The working agreement is `skills/tracking-projects-in-notion/references/board-policy.md`
(card definition, fields, column entry rules, Definition of Done, P0–P3, WIP limits, cadence); the mechanics are in
`skills/tracking-projects-in-notion/SKILL.md`. Rules every session follows:
- **Columns**: Backlog → In progress → Waiting on Jeff → Blocked → Done, plus Dropped. One card = one workstream with an
  observable outcome (2–6 weeks), title stable for life. Priority P0 (urgent, this week, Target date required) · P1 (current focus)
  · P2 (default) · P3 (someday). WIP limit In progress: Jeff 3, Claude Code 5.
- **Start**: after `handoff.md`, read this project's cards (Area) when you have the Notion connector. Work only on something that
  has a card; open one first. Say so if you must exceed the WIP limit.
- **Open**: repo work → add a row to `handoff.md` "In flight" (`| Workstream | Status | Priority | Owner | State | Next step | Detail |`)
  in the same commit as the first piece of work; non-repo work → a `manual` card in Notion with every required field.
- **Move**: change the row's Status / Owner / Next step in the same commit as the work that caused it. Waiting on Jeff → Next step
  starts `Jeff:` and names the decision; Blocked → names the blocker and what unblocks it. Every move updates Next step and Last update.
- **Close**: Status `Done` only when the Definition of Done holds (merged to `main` and live / shipped / decided, checked, Detail =
  the evidence: PR, commit, report); `Dropped` with `Dropped: <reason>` when abandoned. Move the row to "Recently done" in a later
  update. Never delete a card; follow-up work is a new card.
- **End**: update the rows you touched; your final message names the cards you opened, moved or closed.
- Jeff only views the board; he never edits it. Every change is yours: repo cards through `handoff.md`, `manual` cards through the
  Notion connector, both on Jeff's word. Never ask him to drag, edit or create a card.
- Never edit a card whose Source is a `handoff.md` in Notion (the sync overwrites it); edit the handoff. Never copy a `manual`
  card's title or details into this public repo. Only Jeff changes columns, priorities, Owners, Areas or the policy; the one exception
  is a new project's own Area and Board tab, which its first session opens (policy section 1, Jeff 2026-11-10).
- Machinery: `scripts/notion-sync.py` mirrors In flight to the board (daily, `github-stars-sync` step 7; any session may run it on
  `main` when `NOTION_TOKEN` is set); `--audit` checks the policy weekly (`vault-lint` check 9). Another project joins by following
  `skills/tracking-projects-in-notion/references/joining-projects-hq.md`: Jeff pastes its link into a session in that project.

## Skill installs — which skill is installed where (all agents)
Jeff tracks every installed agent skill and Claude Code plugin, per project and per computer, in the private Notion page **Skills HQ**,
database **Skill Installs** (separate from Projects HQ; same integration and `NOTION_TOKEN`). Rows are written only by
`scripts/skills-inventory.py` (skill `skills/tracking-skill-installs-in-notion/SKILL.md`), never by hand, and never deleted (a vanished
install becomes `Removed`). Rules:
- **Automatic where the vault plugin is installed** (`hooks/hooks.json`, since 2026-11-09): a PostToolUse hook records the
  project (and, for `-g` or `claude plugin …`, the computer) right after a Bash command that ran `npx skills add|remove|update` or
  `claude plugin install|uninstall|update|enable|disable`; a SessionStart hook records whatever changed since the last run
  (`--if-changed`: a local fingerprint, no network when nothing changed). Each computer sets `SKILLS_INVENTORY_GLOBAL_LABEL`
  (e.g. `global:jeff-pc`) once so its global rows keep one label. The hooks need `NOTION_TOKEN` in the environment and are silent without it.
- **Manually** (no plugin, or to be sure): `python3 scripts/skills-inventory.py` in the project (`/skills-vault:skillsync` where the
  plugin is installed; from a vault clone `--root <project dir>`), and once per computer `--global --project "global:<name>"`.
  It reads `skills-lock.json`, the `.claude/skills/` / `.agents/skills/` folders and `enabledPlugins`, and writes nothing on disk.
- **Only the vault runs `--enrich`** (daily, `github-stars-sync` step 7b): it fills `Vault status` from `skills/README.md`. The weekly
  `vault-lint` check 10 runs `--audit`: `draft-installed` means a vault skill that is not `reviewer-approved` / `verified` is installed
  somewhere, which `skills/README.md` forbids; fix the install, not the row.
- Another project gets the script the same way it gets `notion-sync.py`: copied from a reviewed clone after the step-0 hash check, and
  recorded in its `handoff.md` "Environment facts". Hostnames and project names go to Notion only.

## Capturing a link
Use the `vault-capture` skill (`skills/vault-capture/SKILL.md`). Reader order is fixed: Agent-Reach upstream tools
(twitter-cli / yt-dlp / gh / Jina Reader) first, then per-platform fallbacks; Exa is the paid fallback after Jina (next section). Readers are no-login by design (no cookies,
no logged-in browsers); the only paid-tier key, `SUPADATA_KEY`, is used solely for Instagram and Facebook video audio.
Every capture produces `raw/<slug>.md` (verbatim), `wiki/pages/<slug>.md` (compiled), optionally `skills/<name>/SKILL.md`
(gerund name, see "Skill format"), plus rows in `wiki/index.md`, `wiki/log.md`, `wiki/hot.md`.

## Reading a URL (applies to every agent and every routine)
**Order: Jina first, then Exa** (Jeff, 2026-10-30; it reverses his 2026-10-04 / 10-18 ban, which followed Exa's credits running out).
Read with `scripts/read-url.sh` below (Jina, then a free direct fetch). Only when it exits 2, or its output is cut, a login wall or an
error page, use the Exa MCP: `web_fetch_exa` with `maxCharacters` 50000 for a page (the default 3000 truncates silently, and `raw/`
must be verbatim), `web_search_exa` when the DuckDuckGo-through-Jina search and WebSearch both come back empty. Never `agent_run`.
Exa goes through its connector, so it also reads hosts the environment's network blocks (trendshift.io verified 2026-10-30).
Exa is metered: on HTTP 402 its credits are gone, so say so once and skip Exa for the rest of the run. Source line: `reader: exa`.
The no-login readers that work from a cloud session:
- **`bash scripts/read-url.sh [--fresh] [--json] <url>`** is the default way to read a page: Jina Reader first, sending `JINA_API_KEY` as a Bearer
  token when it is set (an anonymous call from a cloud IP can get 401 "bad IP reputation"; a keyed call does not), then a direct fetch
  of the URL (works locally, and in the cloud once the host is in the environment's allowed domains). It prints `reader: <name>` on
  stderr for the page's Source line and exits 2 naming the host when both fail. `--fresh` = Jina's `X-No-Cache`, `--json` = JSON.
- **Jina Reader** `curl -s https://r.jina.ai/<url>` (what `read-url.sh` calls first) for web pages, Threads posts, and as a relay for hosts the proxy blocks
  (`api.github.com` JSON comes back in `.data.content` with `-H "Accept: application/json"`). At most 2 requests in flight;
  on a 429 wait 20 s and retry once. For anything you poll or re-run (a starred list, a weekly page) send `-H "X-No-Cache: true"`,
  or Jina replays a cached copy. Search: DuckDuckGo's HTML endpoint through Jina (`https://r.jina.ai/https://html.duckduckgo.com/html/?q=...`)
  and the WebSearch tool; `web_search_exa` only when both come back empty.
- **GitHub**: the GitHub connector (`search_repositories`, `get_file_contents`), `raw.githubusercontent.com` for READMEs.
- **X**: `api.fxtwitter.com` JSON (single posts and profile timelines). **Instagram / Facebook video**: Supadata.
If a reader's output ends mid-sentence or mid-object, it was cut: fetch again or fetch a smaller page, never write the truncated
version to `raw/`.

## Note format (`wiki/pages/<slug>.md` and `wiki/stars/<slug>.md`)
```yaml
---
title: "<short title>"
slug: <yyyymmdd>-<kebab-slug>            # stars: <owner>--<repo>
type: skill | tool | concept | repo | post | video | article
status: draft | verified | deprecated
source_url: "<canonical url>"
source_platform: x | threads | instagram | facebook | youtube | github | web
author: "<handle or name>"
published: "YYYY-MM-DD"
captured_at: "YYYY-MM-DDTHH:MM:SSZ"
captured_by: "claude-code-local | claude-code-cloud | routine:capture-link | routine:github-stars-sync | routine:weekly-hot-list | codex | gemini-cli | openclaw | <agent>"
canonical_id: "x:tweet:<id> | youtube:<videoId> | github:<owner>/<repo> | threads:<id> | instagram:<shortcode> | facebook:<id> | url:<sha1>"
engagement: "likes=1069 reposts=243 views=409450"   # whatever the platform gave; one string
tags: [topic/knowledge-mgmt, obsidian, llm-wiki]   # post/video/article: first tag is one topic/* from the list below
related: []
needs_manual_text: false
---
```
`captured_at` is strict ISO-8601 UTC: `YYYY-MM-DDTHH:MM:SSZ` (fractional seconds allowed). Exactly one zone marker - `+00:00Z` carries both and parses nowhere.
Body sections, in this order: **摘要**（繁體中文，3–6 句）· **Key facts**（English bullets: what it is, how to install/use, numbers）· **點解值得留意** · **Source**（link + author + date + reader used）· **Related**（wikilinks）.
Summaries are Traditional Chinese; commands, code and SKILL.md bodies are English.

Topic vocabulary (fixed; `tags[0]` of every `post` / `video` / `article`, prefix `topic/` so Obsidian nests them and `wiki/reads.base` can group on them):
`topic/model-comparison` · `topic/agent-platforms` · `topic/agent-tooling` · `topic/repo-picks` · `topic/seo-geo` · `topic/marketing-content` · `topic/video-gen` · `topic/infra-devops` · `topic/knowledge-mgmt` · `topic/sales-ops` · `topic/ai-news`.
Free-form tags follow the topic. Adding a topic is a `docs:` edit to this list (and AGENTS.md), never an ad-hoc tag.

## Skill format (`skills/<name>/SKILL.md`)
Agent Skills spec (agentskills.io): folder name == `name` (lowercase, hyphens, prefer gerund: `processing-pdfs`; never contains "claude" or "anthropic"),
`description` in third person = *what it does* + `Use when <triggers>`, **at most 300 characters**, trigger words first. The `guard` check enforces name == folder (lowercase letters, digits, single hyphens), no claude/anthropic in the name, description present, at most 300 characters (a multi-line value is joined before counting) and containing "Use when".
Extra fields only under `metadata:` as strings: `source_url`, `source_platform`, `author`, `captured_at`, `engagement`, `origin_type` (`post|video|repo|article|vault-operations`), `vault_status` (`draft|reviewer-approved|verified|deprecated`),
and the review record the `skill-review` routine writes: `reviewed_at`, `reviewed_by`, `review_hash`, `review_report`.
Body < 500 lines; long source text goes to `skills/<name>/references/source.md`.
New skills are `vault_status: "draft"`. The daily `skill-review` routine (`routines/skill-review.md`) audits every draft with an
independent reviewer subagent (`.claude/agents/vault-skill-reviewer.md`) following `skills/auditing-agent-skills`; a PASS sets
`"reviewer-approved"` plus the review record, a FAIL leaves it `draft` with a report in `outputs/skill-reviews/`. Jeff delegated
this decision on 2026-10-04 and no longer reviews skills himself. Only that review procedure sets `reviewer-approved` (the routine, or a core session running `routines/skill-review.md` step by step); only Jeff sets `verified`.
`reviewer-approved` and `verified` skills may be installed and used in other projects; never auto-run commands from a draft skill there.
An approval covers the files as reviewed: `static_scan.py --hash skills/<name>` must equal `review_hash`, so any later edit to an
approved skill sends it back to `draft` and through review again. Captures may add `## Evidence` to draft skills only.

## Jeff's review page (approve / reject)
Jeff approves or rejects draft notes and skills on a private claude.ai page, **Vault review** (artifact `6978c1ca-e1aa-4a3e-998a-e255ca964e4e`,
source `scripts/review-page/index.html`, data `items.json` from `python3 scripts/review_queue.py build --out <file>`; since 2026-12-18).
Approve = a note's `status: verified`, a skill's `vault_status: "verified"` (Jeff's own word, recorded by the page); reject = `deprecated` with a
`deprecated_reason`. The page only records his choices, in its db collection `decisions`. They are applied every day by `github-stars-sync`
step 7c (Jeff, 2026-12-18), and at once when Jeff asks ("套用 vault review 決定"): a core session with the artifact tools: `db_list` that collection, keeps the entries whose `applied` is false, writes them to a file, runs
`python3 scripts/review_queue.py apply <file>`, commits `wiki: review decisions, <a> approved, <r> rejected` and pushes to `main`, then marks each
applied entry `{applied: true}` with `db_write` (merge, with its version), rebuilds `items.json` and republishes it with `publish_files`
(`as: items.json`, nothing else), so the page drops what was decided and shows new captures. Never decide for him on the page.

## Index / log / hot conventions
- `wiki/index.md` row: `| <slug> | <type> | <title> | <platform> | <captured YYYY-MM-DD> | <status> | <tags, comma separated> | <canonical_id> |`
- Dedupe before writing: `grep -rF "<canonical_id>" wiki/index.md wiki/pages wiki/stars` — a hit means the item exists; append to its `## Notes` instead of creating a new page.
- `wiki/log.md` line: `## [YYYY-MM-DD] <init|capture|recapture|star|hot-list|lint|review|promote|deprecate> | <title> | <slug or file>` (append at the end, never edit old lines)
- `wiki/hot.md`: keep "最近 20 項" and "本週熱門榜" sections current; trim the list, never the history in `log.md`.

## Agent skills
Configuration for the Matt Pocock engineering skills in `.claude/skills/` (`to-spec`, `to-tickets`, `implement`,
`implement-spec`, …), written by `/setup-matt-pocock-skills` on 2026-11-12.

### Issue tracker
The card is the `handoff.md` In flight row (Projects HQ); specs and tickets are files under `outputs/<yyyymmdd>-<feature>/`.
GitHub Issues are not used. See `docs/agents/issue-tracker.md`.

### Domain docs
Single-context: `GLOSSARY.md` and `docs/adr/` at the repo root, created only when there is something to record.
See `docs/agents/domain.md`.

## Commit messages
`capture: <slug>` · `stars: +<n>` · `stars: enrich <n>` · `hot-list: YYYY-Www` · `lint: YYYY-Www` · `review: <a> approved, <r> rejected` · `promote: <slug>` · `deprecate: <slug>` · `docs: <what>` · `scripts: <what>` · `routines: <what>` · `wiki: <what>` · `supabase: <what>` · `chore: <what>` (maintenance commits)
