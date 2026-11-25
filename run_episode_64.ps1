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
$Project = Join-Path $PSScriptRoot 'Season_6_Architectural_Icons\Episode_64_Moscow_Kremlin_Red_Square\project'
if (-not (Test-Path -LiteralPath $Python)) { throw "Missing project Python: $Python" }
foreach ($Tool in @('ffmpeg','ffprobe')) {
    if (-not (Get-Command $Tool -ErrorAction SilentlyContinue)) { throw "Missing $Tool on PATH." }
}
$Imports = if ($VisualsOnly -or $Offline) { 'import numpy' } else { 'import numpy, edge_tts' }
& $Python -c $Imports
if ($LASTEXITCODE -ne 0) {
    if ($Offline) { throw 'NumPy is required. Run the launcher once with internet access to set up the free dependencies.' }
    & $Python -m pip --isolated install --index-url https://pypi.org/simple -r (Join-Path $Project 'requirements.txt')
    if ($LASTEXITCODE -ne 0) { throw 'Could not install Episode 64 dependencies.' }
}
$Arguments = @((Join-Path $Project 'render_moscow_kremlin_red_square.py'), '--language', $Language)
if ($VoicesOnly) { $Arguments += '--voices-only' }
if ($VisualsOnly) { $Arguments += '--visuals-only' }
if ($Offline) { $Arguments += '--offline' }
$LockPath = Join-Path $Project 'cache\launcher.lock'
[System.IO.Directory]::CreateDirectory((Split-Path -Parent $LockPath)) | Out-Null
try {
    $Lock = [System.IO.File]::Open($LockPath, 'OpenOrCreate', 'ReadWrite', 'None')
} catch [System.IO.IOException] {
    throw 'Could not lock the Episode 64 workspace. If another Episode 64 run is open, let it finish before rerunning.'
}
try {
    & $Python @Arguments
    $ExitCode = $LASTEXITCODE
} finally {
    $Lock.Dispose()
}
if ($ExitCode -ne 0) { throw 'Episode 64 is incomplete. See the Python error and the episode qa folder. Cached inputs and successful finals are preserved.' }
