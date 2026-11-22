param([switch]$VisualsOnly,[switch]$Offline)
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
$python=Join-Path $root '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $python)) { throw 'Use the existing project Python environment with NumPy and edge-tts.' }
$project=Join-Path $root 'Season_05_Wonders_of_the_World\Episode_41_Great_Wall_of_China\project'
$arguments=@((Join-Path $project 'render_zh.py'))
if ($VisualsOnly) { $arguments += '--visuals-only' }
if ($Offline) { $arguments += '--offline' }
& $python @arguments
if ($LASTEXITCODE -ne 0) { throw 'Chinese build incomplete. Completed clips and voice caches are preserved. See qa/zh_build_failure.json.' }
$checks=@((Join-Path $project 'validate_bilingual.py'))
if ($VisualsOnly) { $checks += '--review' }
& $python @checks
if ($LASTEXITCODE -ne 0) { throw 'Bilingual validation did not pass. See qa/bilingual_validation.json.' }
$proof=@((Join-Path $project 'proof_zh.py'))
if ($VisualsOnly) { $proof += '--review' }
& $python @proof
if ($LASTEXITCODE -ne 0) { throw 'Chinese proof-frame extraction failed; check the output before release.' }
