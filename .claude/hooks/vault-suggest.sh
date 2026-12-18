#!/usr/bin/env bash
# SessionStart hook: suggest vault entries relevant to the current project (title + tags of index rows, skill descriptions).
# Register in ~/.claude/settings.json (see templates/claude-settings-user.json). Exits 0 silently when nothing matches.
set -u
INPUT=$(cat 2>/dev/null || true)
CWD=$(printf '%s' "$INPUT" | sed -n 's/.*"cwd"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -1)
[ -z "$CWD" ] && CWD="$PWD"
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
V="$HERE/../.."; [ -f "$V/wiki/index.md" ] || V="${VAULT_DIR:-}"; [ -n "$V" ] && [ -f "$V/wiki/index.md" ] || V="$HOME/skills-vault"
[ -f "$V/wiki/index.md" ] || exit 0
V=$(cd "$V" && pwd)
case "$CWD" in "$V"|"$V"/*) exit 0;; esac                    # inside the vault itself: nothing to suggest
W=""   # sync warnings, one sentence each
emit() {  # print $1 (may be empty) plus any sync warnings as SessionStart context, then exit
  CTX="$1"
  [ -n "$W" ] && CTX="Skills vault sync warning (tell the user):$W${CTX:+
$CTX}"
  [ -z "$CTX" ] && exit 0
  CTX_JSON=""
  command -v python3 >/dev/null 2>&1 && CTX_JSON=$(printf '%s' "$CTX" | python3 -c 'import json,sys; print(json.dumps(sys.stdin.read()))' 2>/dev/null || true)
  if [ -z "$CTX_JSON" ]; then
    CTX_JSON="\"$(printf '%s' "$CTX" | tr '\t\r' '  ' | tr -d '\000-\010\013\014\016-\037' | sed 's/\\/\\\\/g; s/"/\\"/g' | tr '\n' ' ')\""
  fi
  printf '{"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":%s}}\n' "$CTX_JSON"
  exit 0
}

# Always sync main, never "whatever branch is checked out": from 2026-11-10 to 12-18 the vault sat on a
# feature branch, every pull followed that branch's dead upstream, and nothing said so for 38 days.
T=""; command -v timeout >/dev/null 2>&1 && T="timeout 20"; command -v gtimeout >/dev/null 2>&1 && T="gtimeout 20"
FETCH_OK=0
GIT_TERMINAL_PROMPT=0 $T git -C "$V" -c core.askPass=true fetch -q origin main >/dev/null 2>&1 && FETCH_OK=1
[ "$FETCH_OK" = 1 ] || W="$W could not fetch origin/main (offline, timed out or credentials), so the local copy may be stale."
# Change nothing while another git operation (or a live session) is mid-way: never abort what this run did not start.
GD=$(git -C "$V" rev-parse --absolute-git-dir 2>/dev/null); BUSY=""
for f in rebase-merge rebase-apply MERGE_HEAD CHERRY_PICK_HEAD index.lock; do [ -n "$GD" ] && [ -e "$GD/$f" ] && BUSY=1; done
B=$(git -C "$V" branch --show-current 2>/dev/null)
if [ -n "$BUSY" ]; then
  W="$W another git operation (merge, rebase or commit) is in progress there, so nothing was changed; finish or abort it (or delete .git/index.lock if no git command is running)."
elif [ "$B" != main ]; then
  # Switch only a branch that is clean, idle for a day and fully on main (ancestor or rebase-merged): any other
  # branch may be a live session's work, and switching it away would put that session's next commit on main.
  L=${B:-a detached HEAD}; WHY=""
  # time of HEAD's last move ("HEAD@{1766030000}"); %ct would be the commit's own date
  LAST=$(git -C "$V" log -g -1 --date=unix --format=%gd HEAD 2>/dev/null | tr -cd '0-9'); case "$LAST" in ''|*[!0-9]*) LAST=0;; esac
  if [ -n "$(git -C "$V" --no-optional-locks status --porcelain 2>/dev/null)" ]; then WHY="it has uncommitted changes"
  elif [ $(( $(date +%s) - LAST )) -lt 86400 ]; then WHY="it was used in the last 24 hours"
  elif ! C=$(git -C "$V" cherry origin/main HEAD 2>/dev/null) || printf '%s\n' "$C" | grep -q '^+'; then WHY="it has commits that are not on main"
  fi
  if [ -n "$WHY" ]; then W="$W it is on '$L' and was not switched to main because $WHY; finish that work, then check out main."
  elif git -C "$V" checkout -q main >/dev/null 2>&1; then W="$W it was on '$L'; switched back to main."; B=main
  else W="$W it is on '$L' and could not be switched to main."
  fi
fi
N=$(git -C "$V" rev-list --count HEAD..origin/main 2>/dev/null)
# Fast-forward only: no stash, no rebase, nothing to abort. Local commits or edits in the way leave main as it is.
if [ -z "$BUSY" ] && [ "$B" = main ] && [ "$FETCH_OK" = 1 ] && [ "${N:-0}" -gt 0 ] 2>/dev/null \
   && ! git -C "$V" merge --ff-only -q origin/main >/dev/null 2>&1; then
  W="$W main could not be fast-forwarded (local commits or uncommitted edits in the way); merge origin/main by hand."
fi
N=$(git -C "$V" rev-list --count HEAD..origin/main 2>/dev/null)
case "$N" in ''|0|*[!0-9]*) ;; *) W="$W the local copy is $N commits behind origin/main.";; esac

STOP='dependencies|devdependencies|peerdependencies|version|scripts|name|description|license|private|type|main|true|false|null|import|from|const|function|return|http|https|github|readme|project|this|that|with|your|have|will|when|then|file|files|using|used|make|sure|also|into|about|should|other|more|than|each|only|does|which|what|node_modules|package|packages|build|start|test|tests|testing|lint|dev|prod|src|dist|latest|index|config|default|example|json|yaml|yml|todo|note|notes|user|users|data|app|apps|api|web|site|page|pages|list|item|items|value|values|key|keys|new|old|add|set|get|run|runs|open|close|read|write|create|update|delete|remove|install|npm|npx|yarn|pnpm|pip|python|node|shell|bash|code|codes|tool|tools|skill|skills|repo|repos|post|posts|video|videos|article|concept|draft|verified|deprecated|threads|youtube|instagram|twitter|small|internal|simple|basic|module|modules|library|support|feature|features|require|requires|engines|author|email|homepage|bugs|keywords|workspaces|resolutions|overrides|typescript|javascript|react|next|vite'
KW=$(cat "$CWD"/package.json "$CWD"/requirements*.txt "$CWD"/pyproject.toml "$CWD"/go.mod "$CWD"/Cargo.toml "$CWD"/Gemfile "$CWD"/README.md "$CWD"/CLAUDE.md 2>/dev/null \
  | tr -cs 'A-Za-z0-9._-' '\n' | tr 'A-Z' 'a-z' | sed -E 's/^[._-]+//; s/[._-]+$//' \
  | grep -E '^[a-z][a-z0-9._-]{3,30}$' | grep -vxE "$STOP" \
  | sort | uniq -c | sort -rn | awk '{print $2}' | head -60)
[ -z "$KW" ] && emit ""
PAT=$(printf '%s\n' "$KW" | sed -E 's/[][\\.*^$+?(){}|\/]/\\&/g' | paste -sd'|' -)
MATCHES=$( {
  grep -E '^\| ' "$V/wiki/index.md" | grep -vE '^\| slug |^\|-' \
    | awk -F'|' -v pat="$PAT" 'BEGIN{IGNORECASE=1} { t=$4; g=$8; gsub(/^ +| +$/,"",t); gsub(/^ +| +$/,"",g); s=$2; gsub(/^ +| +$/,"",s); if (tolower(t" "g) ~ pat) print t" ("s")" }' ;
  grep -ilE "^description:.*($PAT)" "$V"/skills/*/SKILL.md 2>/dev/null \
    | while IFS= read -r f; do grep -qE '^[[:space:]]+vault_status:[[:space:]]*"?(reviewer-approved|verified)"?[[:space:]]*$' "$f" && printf '%s\n' "$f"; done \
    | sed 's#.*/skills/\([^/]*\)/SKILL.md#skill: \1#' ;   # only skills cleared for other projects (CLAUDE.md "Skill format")
} | sort -u | head -6 )
[ -z "$MATCHES" ] && emit ""
emit "$(printf 'Skills vault (Tradecreditor/skills-vault) entries that look relevant to this project:\n%s\nInstall a skill: npx skills add Tradecreditor/skills-vault --skill <name>  (Claude Code: /plugin install skills-vault@tradecreditor-vault). For more, read %s/wiki/hot.md then wiki/index.md, or run the vault-search skill.' "$(printf '%s\n' "$MATCHES" | sed 's/^/- /')" "$V")"
