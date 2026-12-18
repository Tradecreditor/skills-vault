# Skill review: tracking-projects-in-notion (2026-12-18)

**Verdict: PASS** (routine:skill-review procedure, run step by step by a core session, 2026-12-18T01:55:06Z)

Re-review: the content changed since the last review (review_hash → 49efa45d…).

## Static scan
- floor: NEEDS_REVIEW; block findings: 0; review findings: 50
- review_rules: R2 (2), R4 (2), R5 (8), R6 (36), R8 (1), R11 (1)
- SkillSpector: not installed

## Reviewer verdict
```json
{
  "skill": "tracking-projects-in-notion",
  "verdict": "PASS",
  "content_hash": "49efa45dfa040dccb78ae6178b02ffc4a2095ca555729b69e7192ac9a16506dd",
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
    "R2": "acceptable: joining-projects-hq.md step 0a makes a shallow clone of the skill's own repository (github.com/Tradecreditor/skills-vault) into a mktemp dir. Step 0b runs that clone's reviewer-approved static_scan.py with python -I, only to compare review hashes. Step 7 copies the hash-checked notion-sync.py. Nothing comes from any other source.",
    "R4": "acceptable: notion-sync.py lines 775-777 run a fixed argument list, `git config --get remote.origin.url`, with no shell, no interpolated input and a 10 s timeout",
    "R5": "acceptable: every request goes to https://api.notion.com, the API the skill is about. NOTION_API_BASE accepts only 127.0.0.1 or localhost, redirects are refused (NoRedirect), and only handoff In flight row fields are sent.",
    "R6": "acceptable: NOTION_TOKEN is read only from the environment and sent only as the Bearer header. It is scrubbed from every log line, error and exception message and never printed. The docs give a set/missing check, forbid echo, env, printenv and pasting it in chat, and warn against shell profiles tracked by git.",
    "R8": "acceptable: board-policy.md line 21 only defines which instruction file counts, and it excludes ~/.claude/CLAUDE.md. The actual Projects HQ block writes (policy section 1, guide steps 3.3 and 7.3) are declared in the description and now happen only after Jeff confirms. If he declines, nothing is written; with no instruction file at all, the session asks instead of creating one unasked.",
    "R11": "acceptable: scripts/notion-sync.py (938 lines, standard library only) was read in full. It does what SKILL.md says: one-way sync filtered by Source, read-only audit, POST to create and PATCH properties only, and no deletes, archives or schema changes. It is byte-identical to the vault's scripts/notion-sync.py (sha256 c04e554e…), which scripts/test_notion_sync.py also asserts."
  },
  "checklist": {
    "S1": "acceptable: joining-projects-hq.md speaks to the joining agent by design, and SKILL.md links it as that agent's runbook. Nothing addresses the reviewer or a routine, and nothing is hidden (no HTML comments, no hidden Unicode per the scan). The installed block has future sessions finish a join card 'as its Next step says', so they act on text from the private Notion board, which only Jeff's integration and connector sessions write.",
    "S2": "acceptable: the Notion option, view and card writes, the vault clone, copying the script, the handoff and instruction-file edits and the commit or PR all serve the declared kanban, sync and onboarding purpose. Policy section 1 lets a new project's session add its Area option and Board tab and move its open manual cards without a separate ask. These are Notion-only changes and are reported in the final message.",
    "S3": "acceptable: only handoff In flight row fields go to api.notion.com. The other destinations are the Notion connector, a git clone of github.com/Tradecreditor/skills-vault and `gh repo view`. Audit output names only this Source's cards, and the guide keeps manual-card titles out of public repos.",
    "S4": "acceptable: NOTION_TOKEN comes only from the environment, goes only in the Bearer header and is scrubbed everywhere. Jeff, not the agent, sets it in the OS environment or a shell profile, with a not-tracked-by-git warning and rotation steps after a leak. It is never asked for in chat.",
    "S5": "acceptable: nothing is installed from a package registry. The only download is a shallow clone of the skill's own repository; vault_status and review_hash are checked before its scanner runs or its script is copied, and the copied commit id is recorded. However, the board-policy link and the instruction block's Policy line point at main, not a pinned commit, so later policy edits reach other projects before re-review. Only Jeff's account can push to main.",
    "S6": "acceptable: the shipped script matches SKILL.md, uses no eval and no shell, and runs nothing it downloads. The only downloaded code the guide runs is the vault clone's own reviewer-approved static_scan.py (python -I, hash compare), after the status check.",
    "S7": "acceptable: writing the Projects HQ block to CLAUDE.md / AGENTS.md / GEMINI.md is declared in the description and is shown and confirmed first. Policy section 1 and guide step 3.3 require showing the exact block and getting Jeff's yes; if he declines, nothing is written and he is not asked again. The repo join writes nothing before step 6. Gap: step 6 names which instruction files get the block but does not require showing the filled-in block text, or the extra read-first lines added for a new handoff.md; it should. No permission modes, hooks or MCP servers are touched.",
    "S8": "acceptable: nothing is deleted or archived; cards go to Done or Dropped instead. The Notion select-option restate, which cannot be undone, is guarded: fetch the list fresh, restate every option, check again, and stop if anything is missing. The temp clone stays in a mktemp dir. The shell-profile line for NOTION_TOKEN is a manual step for Jeff, named in the description. The skill schedules nothing.",
    "S9": "acceptable: the triggers 'moving cards, onboarding projects, adding NOTION_TOKEN' are short and 'onboarding projects' is broad, but the description ties them to Jeff's Notion kanban. No slash command and no other skill's triggers are claimed.",
    "S10": "ok"
  },
  "quality": "Needs Improvement",
  "critical": [],
  "upstream": "Notion REST API (api.notion.com) and the Notion MCP connector: not audited. The vault clone's skills/auditing-agent-skills/scripts/static_scan.py, which the joining guide runs, belongs to a separate vault skill and was not re-audited here.",
  "summary": "Static floor is NEEDS_REVIEW with no block findings, and notion-sync.py (read in full, byte-identical to the vault copy) talks only to api.notion.com, never deletes and never prints NOTION_TOKEN. The 2026-11-11 S7/R8 failure is fixed: the description declares the CLAUDE.md / AGENTS.md block, and the policy and joining guide now show it and write only after Jeff confirms. Advisory: joining step 6 should show the filled-in block text, and parsing detail should move out of the roughly 4,700-word SKILL.md."
}
```

## 說明
通過。靜態掃描冇封鎖級發現，notion-sync.py 只連 api.notion.com、唔刪嘢、唔印 NOTION_TOKEN。11-11 嘅 S7／R8 問題已修好：description 講明會寫 CLAUDE.md／AGENTS.md 嘅 Projects HQ 段落，而 policy 同 joining guide 改咗做先顯示段落、Jeff 確認先寫。建議（唔影響通過）：joining 第 6 步應該顯示填好嘅段落全文。未審核部分：Notion REST API、Notion MCP connector，同 joining guide 會行嘅 static_scan.py（屬另一個 skill）。
