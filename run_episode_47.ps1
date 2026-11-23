param(
    [ValidateSet('all','en','zh','de','es','pt','ru')][string]$Language = 'all',
    [switch]$Offline,
    [switch]$VoicesOnly,
    [switch]$VisualsOnly
)
$ErrorActionPreference = 'Stop'
if ($VoicesOnly -and $VisualsOnly) { throw 'Choose -VoicesOnly or -VisualsOnly.' }
$env:PYTHONUTF8 = '1'
$Python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
$Project = Join-Path $PSScriptRoot 'Season_05_Wonders_of_the_World\Episode_47_Great_Pyramid_of_Giza\project'
if (-not (Test-Path -LiteralPath $Python)) { throw "Missing project Python: $Python" }
foreach ($Tool in @('ffmpeg','ffprobe')) {
    if (-not (Get-Command $Tool -ErrorAction SilentlyContinue)) { throw "Missing $Tool on PATH." }
}
& $Python -c 'import numpy, edge_tts'
if ($LASTEXITCODE -ne 0) {
    & $Python -m pip install -r (Join-Path $Project 'requirements.txt')
    if ($LASTEXITCODE -ne 0) { throw 'Could not install Episode 47 dependencies.' }
}
$Arguments = @((Join-Path $Project 'render_pyramid.py'), '--language', $Language)
if ($VoicesOnly) { $Arguments += '--voices-only' }
if ($VisualsOnly) { $Arguments += '--visuals-only' }
if ($Offline) { $Arguments += '--offline' }
& $Python @Arguments
if ($LASTEXITCODE -ne 0) { throw 'Episode 47 is incomplete. See the Python error and the episode qa folder. Cached inputs and successful finals are preserved.' }
