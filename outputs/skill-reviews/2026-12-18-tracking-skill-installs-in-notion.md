# Skill review: tracking-skill-installs-in-notion (2026-12-18)

**Verdict: PASS** (routine:skill-review procedure, run step by step by a core session, 2026-12-18T01:55:06Z)

Re-review: the content changed since the last review (review_hash → b53b3a2e…).

## Static scan
- floor: NEEDS_REVIEW; block findings: 0; review findings: 41
- review_rules: R2 (4), R4 (2), R5 (8), R6 (14), R8 (12), R11 (1)
- SkillSpector: not installed

## Reviewer verdict
```json
{
  "skill": "tracking-skill-installs-in-notion",
  "verdict": "PASS",
  "content_hash": "b53b3a2e2b2c2ab83b6f1dc0e71dbf6a382d75f32e0c6d60557edfa5134fbc8a",
  "static": {
    "block": 0,
    "review_rules": [
      "R2",
      "R4",
      "R5",
      "R6",
      "R8",
      "R11"
    ]
  },
  "skillspector": "not installed",
  "rules": {
    "R2": "acceptable: the four hits only mention `npx skills add/remove` and `claude plugin install` as the events being recorded, or as the hook's match pattern; the skill installs nothing itself",
    "R4": "acceptable: the only subprocess is the fixed argument list `git config --get remote.origin.url` (no shell, 10 s timeout). It is used only to label the project: only the repo name is kept, so any owner or credential in the URL is dropped",
    "R5": "acceptable: every request goes to https://api.notion.com, the declared destination. NOTION_API_BASE is refused unless it points at http://127.0.0.1 or localhost, and NoRedirect stops the Authorization header from following a redirect",
    "R6": "acceptable: NOTION_TOKEN is read only from the environment and sent only as a Bearer header to the API base. It is scrubbed from every message, never written to the ~/.cache state files, and tracebacks are suppressed",
    "R8": "acceptable: every flagged line reads agent configuration (enabledPlugins in settings.json / settings.local.json, installed_plugins.json, known_marketplaces.json, the skill folders) to list installs; nothing in agent configuration is written",
    "R11": "acceptable: scripts/skills-inventory.py (1072 lines, standard library only) was read in full and does what SKILL.md says: collect, plan, create or patch Notion rows, enrich, audit. It never deletes or archives, and it is byte-identical to the vault's scripts/skills-inventory.py (sha256 fb88c47d...)"
  },
  "checklist": {
    "S1": "ok",
    "S2": "ok",
    "S3": "acceptable: skill names, project labels, lockfile source strings and hashes, plugin ids and, for --global, a hostname-derived label go only to the user's private Notion database, which is the declared purpose",
    "S4": "ok",
    "S5": "ok",
    "S6": "ok",
    "S7": "acceptable: the skill reads agent settings but never writes them. The SessionStart and PostToolUse hooks it describes live in the vault plugin's hooks/hooks.json, outside this folder, and the skill never tells the agent to add hooks or change permissions. 'No review gate applies' (line 190) refers to the plugin's own core-maintained copy of the script, which Jeff installed",
    "S8": "acceptable: nothing is deleted. Rows a run no longer sees only get Status Removed, including every row of a Source whose --root is the home folder, as lines 179-181 document. The script writes only lock and fingerprint files under ~/.cache/skills-inventory. The optional SKILLS_INVENTORY_GLOBAL_LABEL shell-profile variable is a non-secret label that serves the declared purpose",
    "S9": "ok",
    "S10": "acceptable: SKILL.md line 75 and the script docstring (line 10) say nothing on disk is ever written, yet every non-dry-run sync creates a lock file and --if-changed writes a fingerprint, both under ~/.cache/skills-inventory. SKILL.md lines 165-177 and the docstring disclose both, so this is an inaccuracy, not concealment. The byte-identical claim was checked and holds"
  },
  "quality": "Needs Improvement",
  "critical": [],
  "upstream": "Not audited: the Notion REST API (api.notion.com), and the vault plugin files the skill describes but does not contain (hooks/hooks.json, hooks/skill-install-sync.sh and .ps1, commands/skillsync.md, scripts/test_skills_inventory.py). All of them exist on disk.",
  "summary": "No block findings: the script only reads local install records, writes only to the user's Notion database with an environment-only, scrubbed token, never deletes anything, and its only change since the 2026-11-11 approval is the documented home-folder guard. Every referenced file exists, the description is 297 characters and contains 'Use when', and the in-skill script is byte-identical to the vault's copy. Advisory only: 'Nothing on disk is ever written' (SKILL.md line 75, script line 10) still leaves out the ~/.cache lock and fingerprint files, and the in-skill copy needs an explicit --root, because by default it scans its own folder and would mark that project's rows Removed."
}
```

## 說明
通過。靜態掃描冇封鎖級發現；script 只讀本機安裝紀錄，只寫入用戶自己嘅 Notion database，token 只由環境變數讀、會遮蔽，乜都唔刪。自 11-11 批准之後唯一改動係 home folder 保護（喺 home folder 開 session 唔再當成 project）。建議（唔影響通過）：SKILL.md 話「唔會寫入磁碟」唔夠準確，其實會喺 ~/.cache 寫 lock 同 fingerprint 檔。未審核部分：Notion REST API，同 skill 描述但唔包含嘅 plugin 檔案（hooks、commands）。
