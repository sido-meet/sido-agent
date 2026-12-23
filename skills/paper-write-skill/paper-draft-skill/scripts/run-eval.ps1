# Sequential, resumable behaviour evaluation for paper-draft-skill via mcode.

param(
  [string[]]$Tasks = @(),
  [string[]]$Conditions = @('current', 'baseline', 'noskill'),
  [string]$Model = '',
  [string]$Effort = 'low',
  [int]$MaxSteps = 30,
  [int]$TimeoutSec = 300,
  [int]$MaxRetries = 2,
  [int]$RetryDelaySec = 90,
  [switch]$DryRun,
  [switch]$Force
)

$ErrorActionPreference = 'Stop'
$SkillRoot = Split-Path -Parent $PSScriptRoot
$IterRoot = Join-Path $SkillRoot 'workspace\iteration-2'
$Fixtures = Join-Path $IterRoot 'fixtures'
$RunsRoot = Join-Path $IterRoot 'runs'
$BaselineRoot = Join-Path $IterRoot 'baseline'

function Write-Log([string]$msg) {
  Write-Host ("[{0}] {1}" -f (Get-Date -Format 'HH:mm:ss'), $msg)
}

# --- quota / transient error detection -------------------------------------
$QuotaPattern = '2056|Token Plan|用量上限'
$TransientPattern = '429|rate limit|ETIMEDOUT|ECONNRESET|socket hang up'

function Invoke-McodeRun {
  param(
    [string]$Dir,
    [string]$Prompt,
    [int]$Attempt
  )
  $outFile = Join-Path $Dir 'mcode-output.json'
  $errFile = Join-Path $Dir 'mcode-stderr.txt'
  $cmd = @('exec', '--cwd', $Dir, '--output-format', 'json', '--permission', 'off',
           '--max-steps', "$MaxSteps", '--timeout', "$($TimeoutSec)s")
  if ($Model) { $cmd += @('--model', $Model) }
  if ($Effort) { $cmd += @('--effort', $Effort) }
  $cmd += $Prompt

  $sw = [System.Diagnostics.Stopwatch]::StartNew()
  $stdout = ''
  $stderr = ''
  $exit = 99
  try {
    $all = & mcode @cmd 2>&1
    $stdout = ($all | Out-String)
    $stderr = ''
    $exit = $LASTEXITCODE
  } catch {
    $stderr = $_.Exception.Message
    $exit = 98
  }
  $sw.Stop()

  # mcode prints the JSON result plus a trailing error line; keep both.
  Set-Content -Path $outFile -Value $stdout -Encoding utf8
  Set-Content -Path $errFile -Value $stderr -Encoding utf8

  $status = 'unknown'
  $quota = $false
  $transient = $false
  $parsed = $null
  # mcode prints the JSON result and may append a human-readable error line,
  # so parse the first line that is a JSON object and keep the raw text too.
  foreach ($line in ($stdout -split "\r?\n")) {
    $t = $line.Trim()
    if ($t.StartsWith('{') -and $t.EndsWith('}')) {
      try { $parsed = $t | ConvertFrom-Json -ErrorAction Stop; break } catch { }
    }
  }
  if ($parsed) {
    $status = $parsed.status
  } else {
    $status = 'unparsable'
  }
  if ($stdout -match $QuotaPattern) { $quota = $true }
  if ($stdout -match $TransientPattern) { $transient = $true }
  if ($parsed) {
    $parsed | ConvertTo-Json -Depth 10 | Set-Content -Path (Join-Path $Dir 'mcode-result.json') -Encoding utf8
  }

  $meta = [ordered]@{
    dir            = $Dir
    attempt        = $Attempt
    exit_code      = $exit
    status         = $status
    quota_blocked  = $quota
    transient      = $transient
    duration_seconds = [math]::Round($sw.Elapsed.TotalSeconds, 1)
    finished       = (Get-Date).ToString('o')
  }
  $meta | ConvertTo-Json -Depth 5 | Set-Content -Path (Join-Path $Dir 'meta.json') -Encoding utf8
  return $meta
}

# --- setup ------------------------------------------------------------------
$tasksJson = Get-Content (Join-Path $Fixtures 'tasks.json') -Raw -Encoding utf8 | ConvertFrom-Json
$taskList = @($tasksJson.tasks)
if ($Tasks.Count -gt 0) {
  $taskList = @($taskList | Where-Object { $Tasks -contains $_.id })
}
if ($taskList.Count -eq 0) { throw 'no tasks selected' }

$index = @()

foreach ($task in $taskList) {
  foreach ($cond in $Conditions) {
    $dir = Join-Path (Join-Path $RunsRoot $task.id) $cond
    $sourcesDir = Join-Path $dir 'sources'
    $skillDir = Join-Path $dir 'skill'

    # per-run directory: preserve any earlier attempt instead of deleting it
    if ($DryRun) {
      New-Item -ItemType Directory -Force -Path $sourcesDir | Out-Null
    } else {
      if (Test-Path $dir) {
        $stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
        $archive = "$dir.prev-$stamp"
        Move-Item -Path $dir -Destination $archive
        Write-Log "  archived previous run -> $archive"
      }
      New-Item -ItemType Directory -Force -Path $sourcesDir | Out-Null
    }

    # copy task sources
    foreach ($f in $task.files) {
      $src = Join-Path $Fixtures $f
      if (Test-Path $src) { Copy-Item $src -Destination $sourcesDir -Force }
    }

    # snapshot the skill under test
    if ($DryRun) {
      # nothing to snapshot in dry-run mode
    } elseif ($cond -eq 'current') {
      New-Item -ItemType Directory -Force -Path $skillDir | Out-Null
      Copy-Item (Join-Path $SkillRoot 'SKILL.md') $skillDir -Force
      foreach ($d in @('references', 'resources')) {
        Copy-Item -Path (Join-Path (Join-Path $SkillRoot $d) '*') -Destination $skillDir -Recurse -Force
      }
    } elseif ($cond -eq 'baseline') {
      New-Item -ItemType Directory -Force -Path $skillDir | Out-Null
      Copy-Item -Path (Join-Path $BaselineRoot '*') -Destination $skillDir -Recurse -Force
    }  # noskill: no skill folder at all

    $prompt = if ($cond -eq 'noskill') { $task.prompt } else {
      "Follow the skill instructions in ./skill/SKILL.md and the files it references." + [Environment]::NewLine + $task.prompt
    }
    Set-Content -Path (Join-Path $dir 'prompt.txt') -Value $prompt -Encoding utf8

    if ($DryRun) {
      Write-Log "DRY-RUN $($task.id)/$cond -> $dir"
      continue
    }

    $attempt = 0
    $meta = $null
    while ($attempt -lt ($MaxRetries + 1)) {
      $attempt++
      Write-Log "RUN $($task.id)/$cond attempt $attempt"
      $meta = Invoke-McodeRun -Dir $dir -Prompt $prompt -Attempt $attempt
      Write-Log ("  status={0} exit={1} quota={2} {3}s" -f $meta.status, $meta.exit_code, $meta.quota_blocked, $meta.duration_seconds)
      if ($meta.status -eq 'succeeded') { break }
      if ($meta.quota_blocked) {
        Write-Log '  Token Plan quota exhausted - aborting batch, rerun later to resume.'
        break
      }
      if (-not $meta.transient -and $meta.status -ne 'unparsable') { break }
      if ($attempt -le $MaxRetries) { Start-Sleep -Seconds $RetryDelaySec }
    }

    $index += [ordered]@{
      task       = $task.id
      condition  = $cond
      dir        = $dir
      status     = $meta.status
      exit_code  = $meta.exit_code
      quota_blocked = $meta.quota_blocked
      duration_seconds = $meta.duration_seconds
    }

    if ($meta.quota_blocked) { break }
  }
  if ($index | Where-Object { $_.quota_blocked }) { break }
}

$indexPath = Join-Path $RunsRoot 'index.json'
$index | ConvertTo-Json -Depth 5 | Set-Content -Path $indexPath -Encoding utf8
Write-Log "index written: $indexPath"
