# SessionStart hook (Windows): suggest vault entries relevant to the current project.
# Register in C:/Users/<you>/.claude/settings.json - see templates/claude-settings-user.windows.json (note: %USERPROFILE% is NOT expanded in a hook command).
# Prints nothing and exits 0 when there is no vault or no match.
$ErrorActionPreference = "SilentlyContinue"
# Windows PowerShell 5.1 reads files and writes stdout in the system ANSI code page, not UTF-8, so a
# Traditional Chinese title comes back as mojibake ("2026 ?? Obsidian ..."). Force UTF-8 on both sides:
# every Get-Content/Select-String below passes -Encoding UTF8, and this fixes what we hand back to the host.
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { }

$raw = [Console]::In.ReadToEnd()
$cwd = $null
try { $cwd = ($raw | ConvertFrom-Json).cwd } catch { }
if (-not $cwd) { $cwd = (Get-Location).Path }

$vault = $null
if ($PSScriptRoot) {
  $scriptVault = Join-Path $PSScriptRoot "../.."
  if (Test-Path (Join-Path $scriptVault "wiki/index.md")) { $vault = $scriptVault }
}
if (-not $vault) { $vault = $env:VAULT_DIR }
if (-not $vault -or -not (Test-Path (Join-Path $vault "wiki/index.md"))) {
  $vault = Join-Path $HOME "skills-vault"
}
if (-not (Test-Path (Join-Path $vault "wiki/index.md"))) { exit 0 }
$vault = (Resolve-Path $vault).Path
$vaultSep = $vault + [IO.Path]::DirectorySeparatorChar
if ($cwd.Equals($vault, [StringComparison]::OrdinalIgnoreCase) -or $cwd.StartsWith($vaultSep, [StringComparison]::OrdinalIgnoreCase)) { exit 0 }   # inside the vault itself (exact match or a real subdirectory - "skills-vault-foo" must NOT match "skills-vault")

$warn = @()
function Send-Context($lines) {
  if ($warn) { $lines = @("Skills vault sync warning (tell the user): " + ($warn -join " ")) + @($lines) }
  $lines = @($lines | Where-Object { $_ })
  if ($lines) { @{ hookSpecificOutput = @{ hookEventName = "SessionStart"; additionalContext = ($lines -join "`n") } } | ConvertTo-Json -Compress -Depth 5 }
  exit 0
}

# Always sync main, never "whatever branch is checked out": from 2026-11-10 to 12-18 the vault sat on a
# feature branch, every pull followed that branch's dead upstream, and nothing said so for 38 days.
# GIT_TERMINAL_PROMPT=0 matters: without it a repo whose credentials have expired blocks on a username
# prompt until the hook's 30s timeout, on every single session start, with nothing on screen to explain it.
$env:GIT_TERMINAL_PROMPT = "0"
# Bounded like the .sh's `timeout 20`: a hung fetch (bad remote, a prompt that snuck past
# GIT_TERMINAL_PROMPT) must not eat the hook's whole 30s budget. Kill it at 20s and move on.
$fetchOk = $false
try {
  # Start-Process refuses the same target for both redirects, so use two scratch files (not NUL twice).
  $gitOut = Join-Path $env:TEMP "vault-suggest-git-$PID.out"; $gitErr = Join-Path $env:TEMP "vault-suggest-git-$PID.err"
  $gitFetch = Start-Process -FilePath "git" -ArgumentList @("fetch","-q","origin","main") -WorkingDirectory $vault -NoNewWindow -PassThru -RedirectStandardOutput $gitOut -RedirectStandardError $gitErr
  $null = $gitFetch.Handle   # without touching Handle, ExitCode stays $null after the process ends
  if ($gitFetch.WaitForExit(20000)) { $fetchOk = ($gitFetch.ExitCode -eq 0) }
  else { try { Stop-Process -Id $gitFetch.Id -Force -ErrorAction SilentlyContinue } catch { } }
  Remove-Item $gitOut, $gitErr -Force -ErrorAction SilentlyContinue
} catch { }
if (-not $fetchOk) { $warn += "could not fetch origin/main (offline, timed out or credentials), so the local copy may be stale." }
# Change nothing while another git operation (or a live session) is mid-way: never abort what this run did not start.
$gitDir = "$(& git -C $vault rev-parse --absolute-git-dir 2>$null)"
$busy = $gitDir -and @("rebase-merge","rebase-apply","MERGE_HEAD","CHERRY_PICK_HEAD","index.lock" | Where-Object { Test-Path (Join-Path $gitDir $_) })
$branch = "$(& git -C $vault branch --show-current 2>$null)"
if ($busy) {
  $warn += "another git operation (merge, rebase or commit) is in progress there, so nothing was changed; finish or abort it (or delete .git/index.lock if no git command is running)."
} elseif ($branch -ne "main") {
  # Switch only a branch that is clean, idle for a day and fully on main (ancestor or rebase-merged): any other
  # branch may be a live session's work, and switching it away would put that session's next commit on main.
  $label = if ($branch) { $branch } else { "a detached HEAD" }
  $why = $null
  if (& git -C $vault --no-optional-locks status --porcelain 2>$null) { $why = "it has uncommitted changes" }
  else {
    $last = "$(& git -C $vault log -g -1 --date=unix --format=%gd HEAD 2>$null)" -replace '\D', ''   # time of HEAD's last move ("HEAD@{1766030000}"); %ct would be the commit's own date
    if ($last -match '^\d+$' -and ([DateTimeOffset]::UtcNow.ToUnixTimeSeconds() - [long]$last) -lt 86400) { $why = "it was used in the last 24 hours" }
    else {
      $cherry = @(& git -C $vault cherry origin/main HEAD 2>$null)
      if ($LASTEXITCODE -ne 0 -or ($cherry -match '^\+')) { $why = "it has commits that are not on main" }
    }
  }
  if ($why) { $warn += "it is on '$label' and was not switched to main because $why; finish that work, then check out main." }
  else {
    & git -C $vault checkout -q main 2>$null | Out-Null
    if ($LASTEXITCODE -eq 0) { $warn += "it was on '$label'; switched back to main."; $branch = "main" }
    else { $warn += "it is on '$label' and could not be switched to main." }
  }
}
$behind = "$(& git -C $vault rev-list --count HEAD..origin/main 2>$null)"
if (-not $busy -and $branch -eq "main" -and $fetchOk -and $behind -match '^[1-9]\d*$') {
  # Fast-forward only: no stash, no rebase, nothing to abort. Local commits or edits in the way leave main as it is.
  & git -C $vault merge --ff-only -q origin/main 2>$null | Out-Null
  if ($LASTEXITCODE -ne 0) { $warn += "main could not be fast-forwarded (local commits or uncommitted edits in the way); merge origin/main by hand." }
}
$behind = "$(& git -C $vault rev-list --count HEAD..origin/main 2>$null)"
if ($behind -match '^\d+$' -and [int]$behind -gt 0) { $warn += "the local copy is $behind commits behind origin/main." }

$stop = @('dependencies','devdependencies','peerdependencies','version','scripts','name','description','license','private','type','main','true','false','null','import','from','const','function','return','http','https','github','readme','project','this','that','with','your','have','will','when','then','file','files','using','used','make','sure','also','into','about','should','other','more','than','each','only','does','which','what','node_modules','package','packages','build','start','test','tests','testing','lint','dev','prod','src','dist','latest','index','config','default','example','json','yaml','yml','todo','note','notes','user','users','data','app','apps','api','web','site','page','pages','list','item','items','value','values','key','keys','new','old','add','set','get','run','runs','open','close','read','write','create','update','delete','remove','install','npm','npx','yarn','pnpm','pip','python','node','shell','bash','code','codes','tool','tools','skill','skills','repo','repos','post','posts','video','videos','article','concept','draft','verified','deprecated','threads','youtube','instagram','twitter','small','internal','simple','basic','module','modules','library','support','feature','features','require','requires','engines','author','email','homepage','bugs','keywords','workspaces','resolutions','overrides','typescript','javascript','react','next','vite')

$text = ""
foreach ($f in @("package.json","pyproject.toml","go.mod","Cargo.toml","Gemfile","README.md","CLAUDE.md")) {
  $p = Join-Path $cwd $f
  if (Test-Path $p) { $text += (Get-Content $p -Raw -Encoding UTF8 -ErrorAction SilentlyContinue) + "`n" }
}
foreach ($rf in (Get-ChildItem -Path $cwd -Filter "requirements*.txt" -File -ErrorAction SilentlyContinue)) {
  $text += (Get-Content $rf.FullName -Raw -Encoding UTF8 -ErrorAction SilentlyContinue) + "`n"
}
if (-not $text) { Send-Context @() }

$words = [regex]::Matches($text.ToLower(), '[a-z][a-z0-9._-]{3,30}') | ForEach-Object { $_.Value.Trim('._-') } |
  Where-Object { $_.Length -ge 4 -and $stop -notcontains $_ } |
  Group-Object | Sort-Object Count -Descending | Select-Object -First 60 -ExpandProperty Name
if (-not $words) { Send-Context @() }
$pat = ($words | ForEach-Object { [regex]::Escape($_) }) -join "|"

# $hits, not $matches: $matches is a PowerShell automatic variable that every -imatch below overwrites with its
# capture groups, so accumulating into it silently produced one "System.Collections.Hashtable" line.
$hits = @()
foreach ($line in (Get-Content (Join-Path $vault "wiki/index.md") -Encoding UTF8 -ErrorAction SilentlyContinue)) {
  if ($line -notmatch '^\| ' -or $line -match '^\| slug ' -or $line -match '^\|-') { continue }
  $c = $line.Split('|')
  if ($c.Count -lt 8) { continue }
  $title = $c[3].Trim(); $tags = $c[7].Trim(); $slug = $c[1].Trim()
  if ("$title $tags" -imatch $pat) { $hits += "$title ($slug)" }
}
foreach ($sk in (Get-ChildItem (Join-Path $vault "skills") -Directory -ErrorAction SilentlyContinue)) {
  $sm = Join-Path $sk.FullName "SKILL.md"
  if (-not (Test-Path $sm)) { continue }
  # only skills cleared for other projects (CLAUDE.md "Skill format")
  if (-not (Select-String -Path $sm -Pattern '^\s+vault_status:\s*"?(reviewer-approved|verified)"?\s*$' -Encoding UTF8 -Quiet -ErrorAction SilentlyContinue)) { continue }
  $desc = (Select-String -Path $sm -Pattern '^description:' -Encoding UTF8 -ErrorAction SilentlyContinue | Select-Object -First 1).Line
  if ($desc -and $desc -imatch $pat) { $hits += "skill: $($sk.Name)" }
}
$hits = $hits | Select-Object -Unique | Select-Object -First 6
if (-not $hits) { Send-Context @() }

$ctx = "Skills vault (Tradecreditor/skills-vault) entries that look relevant to this project:`n" +
       (($hits | ForEach-Object { "- $_" }) -join "`n") +
       "`nInstall a skill: npx skills add Tradecreditor/skills-vault --skill <name>  (Claude Code: /plugin install skills-vault@tradecreditor-vault). For more, read $vault\wiki\hot.md then wiki\index.md, or run the vault-search skill."
Send-Context @($ctx)
