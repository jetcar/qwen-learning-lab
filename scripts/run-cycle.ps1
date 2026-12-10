param([switch]$DryRun)

$ErrorActionPreference = 'Continue'
$root = 'E:\repo\qwen-learning-lab'
$cliRoot = Join-Path $env:APPDATA 'ai.opencode.desktop\cli'
$oc = Get-ChildItem $cliRoot -Recurse -Filter 'opencode-cli.exe' -ErrorAction SilentlyContinue |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1 -ExpandProperty FullName
$logDir = Join-Path $env:LOCALAPPDATA 'qwen-agent\cycle-logs'
New-Item -ItemType Directory -Path $logDir -Force | Out-Null
$stamp = (Get-Date).ToUniversalTime().ToString('yyyyMMddTHHmmssZ')
$log = Join-Path $logDir "cycle-$stamp.log"

function Log([string]$message) {
    "$(Get-Date -Format s) $message" | Tee-Object -FilePath $log -Append
}

$mutex = New-Object System.Threading.Mutex($false, 'Global\QwenLearningCycle')
if (-not $mutex.WaitOne(0)) {
    Log 'another cycle is already running; skip'
    exit 0
}

try {
    if (-not (Test-Path $oc)) { Log "runner missing: $oc"; exit 2 }
    if (-not (Test-Path $root)) { Log "repository missing: $root"; exit 2 }
    Set-Location $root

    $dirty = git status --porcelain
    if ($LASTEXITCODE -ne 0) { Log 'git status failed'; exit 2 }
    if ($dirty) {
        Log "working tree is dirty; refusing to start a cycle"
        $dirty | ForEach-Object { Log "dirty: $_" }
        exit 0
    }

    $prompt = @'
You are the coordinator for the qwen-learning-lab intent-understanding experiment.
Repository: E:\repo\qwen-learning-lab. Do exactly ONE bounded stage, then stop.

Read first: AGENTS.md, docs/INTENT-PLAN.md (last dated entries), docs/INTENT-HIERARCHY.md (last sections), and C:\Users\user\.codex\automations\qwen\memory.md.

Rules:
- Qwen only understands text. A separate deterministic component selects actions. Never delegate tool choice, planning, or code writing to Qwen.
- Before a stage, state the hypothesis and acceptance criterion in the docs. Change one substantial factor per comparison.
- Never tune to observed heldout. After inspecting heldout errors, author a new independent set for verification.
- Use synthetic projects and the built-in catalog only. Never access bank files, tests, or logs. No paid services beyond this coordinator session. Do not change model weights or global settings. Never run lab.job_watch.
- If the last entry says the next step is implementation or development, do a development-only stage with synthetic tests and no model calls. Otherwise run at most one evaluation on a fresh, predeclared set.
- Run `python -m unittest discover -s tests -v` and verify results. Do not claim success without evidence.
- Update docs/INTENT-PLAN.md and docs/INTENT-HIERARCHY.md with a dated factual entry: what was done, verified numbers, failures, next step.
- After every cycle, replace the text between `<!-- CYCLE-STATUS:START -->` and `<!-- CYCLE-STATUS:END -->` in README.md with the current state: UTC date/time, stage, verified result with numbers, next step, and latest commit. Keep both markers and keep the block short.
- Commit only verified stage work with a meaningful message and push to origin main (never force-push). Do not commit unverified success.
- Update C:\Users\user\.codex\automations\qwen\memory.md with stage, result, commit, next step, and consecutive failures.
- If the working tree is dirty, or an external blocker prevents safe work, change nothing, record the blocker in memory, and stop.
- Stop after one stage. Do not start unrelated work.
'@

    if ($DryRun) {
        Log 'dry run OK: runner and repository present, working tree clean'
        exit 0
    }

    Log 'starting cycle'
    & $oc run --auto --model deepseek/deepseek-flash --title "qwen-cycle $stamp" $prompt *>> $log
    $code = $LASTEXITCODE
    Log "cycle finished exit=$code"

    $latest = Join-Path $logDir 'LATEST.md'
    $history = Join-Path $logDir 'history.md'
    try {
        $sessionLine = & $oc session list 2>$null |
            Where-Object { $_ -match [regex]::Escape("qwen-cycle $stamp") } |
            Select-Object -First 1
        if ($sessionLine) {
            $sessionId = ($sessionLine -split "`t")[0].Trim()
            $export = Join-Path $logDir "export-$stamp.json"
            cmd /c "`"$oc`" session export $sessionId > `"$export`""
            $py = (Get-Command python -ErrorAction SilentlyContinue).Source
            if ($py) {
                & $py (Join-Path $root 'scripts\summarize-cycle.py') $export $latest $history *>> $log
                Copy-Item $latest (Join-Path $root 'runs\LATEST-CYCLE.md') -Force
            } else {
                Log 'python not found; summary skipped'
            }
            Remove-Item $export -ErrorAction SilentlyContinue
        }
        else {
            Log 'could not locate the cycle session for a summary'
        }
    }
    catch {
        Log "summary failed: $($_.Exception.Message)"
    }

    $post = git status --porcelain
    if ($post) { $post | ForEach-Object { Log "uncommitted: $_" } } else { Log 'working tree clean after cycle' }
    exit $code
}
finally {
    $mutex.ReleaseMutex()
    $mutex.Dispose()
}
