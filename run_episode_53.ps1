param(
    [ValidateSet('all','en','zh','de','ru')][string]$Language = 'all',
    [switch]$Offline,
    [switch]$VoicesOnly,
    [switch]$VisualsOnly
)
$ErrorActionPreference = 'Stop'
if ($VoicesOnly -and $VisualsOnly) { throw 'Choose -VoicesOnly or -VisualsOnly.' }
$env:PYTHONUTF8 = '1'
$Python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
$Project = Join-Path $PSScriptRoot 'Season_6_Architectural_Icons\Episode_53_Acropolis_of_Athens\project'
if (-not (Test-Path -LiteralPath $Python)) { throw "Missing project Python: $Python" }
foreach ($Tool in @('ffmpeg','ffprobe')) {
    if (-not (Get-Command $Tool -ErrorAction SilentlyContinue)) { throw "Missing $Tool on PATH." }
}
& $Python -c 'import numpy, edge_tts'
if ($LASTEXITCODE -ne 0) {
    & $Python -m pip install -r (Join-Path $Project 'requirements.txt')
    if ($LASTEXITCODE -ne 0) { throw 'Could not install Episode 53 dependencies.' }
}
$Arguments = @((Join-Path $Project 'render_acropolis.py'), '--language', $Language)
if ($VoicesOnly) { $Arguments += '--voices-only' }
if ($VisualsOnly) { $Arguments += '--visuals-only' }
if ($Offline) { $Arguments += '--offline' }
$LockPath = Join-Path $Project 'cache\launcher.lock'
[System.IO.Directory]::CreateDirectory((Split-Path -Parent $LockPath)) | Out-Null
try {
    $Lock = [System.IO.File]::Open($LockPath, 'OpenOrCreate', 'ReadWrite', 'None')
} catch [System.IO.IOException] {
    throw 'Could not lock the Episode 53 workspace. If another Episode 53 run is open, let it finish before rerunning.'
}
try {
    & $Python @Arguments
    $ExitCode = $LASTEXITCODE
} finally {
    $Lock.Dispose()
}
if ($ExitCode -ne 0) { throw 'Episode 53 is incomplete. See the Python error and the episode qa folder. Cached inputs and successful finals are preserved.' }
