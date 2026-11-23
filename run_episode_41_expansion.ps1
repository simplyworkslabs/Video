param(
    [ValidateSet('all','de','es','pt','ru')][string]$Language = 'all',
    [switch]$PrepareOnly,
    [switch]$VoicesOnly,
    [switch]$Offline
)
$ErrorActionPreference = 'Stop'
if ($PrepareOnly -and $VoicesOnly) { throw 'Choose -PrepareOnly or -VoicesOnly.' }
$env:PYTHONUTF8 = '1'
$Python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
$Project = Join-Path $PSScriptRoot 'Season_05_Wonders_of_the_World\Episode_41_Great_Wall_of_China\project'
if (-not (Test-Path -LiteralPath $Python)) { throw "Missing project Python: $Python" }
foreach ($Tool in @('ffmpeg','ffprobe')) {
    if (-not (Get-Command $Tool -ErrorAction SilentlyContinue)) { throw "Missing $Tool on PATH." }
}
if (-not (Test-Path -LiteralPath 'C:\Windows\Fonts\segoeui.ttf')) { throw 'Install the Segoe UI system font first.' }
& $Python -c 'import numpy, edge_tts'
if ($LASTEXITCODE -ne 0) {
    & $Python -m pip install -r (Join-Path $Project 'requirements.txt')
    if ($LASTEXITCODE -ne 0) { throw 'Could not install the Episode 41 Python dependencies.' }
}
$Arguments = @((Join-Path $Project 'expand_languages.py'), '--language', $Language)
if ($PrepareOnly) { $Arguments += '--prepare-only' }
if ($VoicesOnly) { $Arguments += '--voices-only' }
if ($Offline) { $Arguments += '--offline' }
& $Python @Arguments
if ($LASTEXITCODE -ne 0) { throw 'Episode 41 expansion is incomplete. See the Python error and qa\expansion in the episode folder. Cached audio is preserved.' }
