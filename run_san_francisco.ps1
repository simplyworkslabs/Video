[CmdletBinding()]
param(
    [ValidateSet('all','en-US','zh-CN','de-DE','ru-RU','en','zh','de','ru')][string]$Language = 'all',
    [switch]$Offline,
    [switch]$VoicesOnly,
    [switch]$PlanOnly,
    [switch]$Preview,
    [switch]$Documentary
)

$ErrorActionPreference = 'Stop'
if (@($PlanOnly, $VoicesOnly, $Preview, $Documentary).Where({ $_ }).Count -gt 1) {
    throw 'Choose one of -PlanOnly, -VoicesOnly, -Preview or -Documentary.'
}
$env:PYTHONUTF8 = '1'
$ShortLanguage = @{en='en-US'; zh='zh-CN'; de='de-DE'; ru='ru-RU'}
if ($ShortLanguage.ContainsKey($Language)) { $Language = $ShortLanguage[$Language] }
$Python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $Python)) {
    $BasePython = (Get-Command python -ErrorAction Stop).Source
    if ($PlanOnly) {
        $Python = $BasePython
    } else {
        & $BasePython -m venv (Join-Path $PSScriptRoot '.venv')
        if ($LASTEXITCODE -ne 0) { throw 'Could not create the repository Python environment.' }
    }
}
$Project = Join-Path $PSScriptRoot 'output\San_Francisco'
$Arguments = @((Join-Path $Project 'scripts\production.py'), '--language', $Language)
if ($Offline) { $Arguments += '--offline' }
if ($VoicesOnly) { $Arguments += '--voices-only' }
if ($Preview) { $Arguments += '--preview' }
if ($Documentary) { $Arguments += '--documentary' }
if ($PlanOnly) {
    & $Python @Arguments --plan-only
    if ($LASTEXITCODE -ne 0) { throw 'San_Francisco preflight failed. See the error above.' }
    return
}
foreach ($Tool in @('ffmpeg','ffprobe')) {
    if (-not (Get-Command $Tool -ErrorAction SilentlyContinue)) { throw "Missing $Tool on PATH." }
}
$Imports = 'import numpy; import PIL'
$Dependencies = @('numpy>=1.26,<3', 'Pillow>=10,<13')
if (-not $Offline) {
    $Imports += '; from edge_tts.exceptions import IncompleteAudio'
    $Dependencies += 'edge-tts>=7.4.1,<8'
}
& $Python -c $Imports
if ($LASTEXITCODE -ne 0) {
    if ($Offline) { throw 'Install the local Python dependencies before running offline.' }
    & $Python -m pip --isolated install --index-url https://pypi.org/simple @Dependencies
    if ($LASTEXITCODE -ne 0) { throw 'Could not install the San_Francisco dependencies.' }
}

$Cache = Join-Path $Project 'cache'
[System.IO.Directory]::CreateDirectory($Cache) | Out-Null
try {
    $Lock = [System.IO.File]::Open((Join-Path $Cache 'launcher.lock'), 'OpenOrCreate', 'ReadWrite', 'None')
} catch [System.IO.IOException] {
    throw 'Another San_Francisco build is running or the workspace is locked.'
}
try {
    & $Python @Arguments
    if ($LASTEXITCODE -ne 0) { throw 'San_Francisco build did not finish. See the error above. Existing exports and cached takes were preserved.' }
    if (-not ($VoicesOnly -or $Preview -or $Documentary)) {
        $Covers = @((Join-Path $PSScriptRoot 'generate_travel_thumbnails.py'), '--city', 'San_Francisco')
        if ($Language -ne 'all') { $Covers += @('--language', $Language) }
        & $Python @Covers
        if ($LASTEXITCODE -ne 0) { throw 'San_Francisco MP4s were built. Thumbnail generation failed.' }
        if ($Language -eq 'all') {
            & $Python (Join-Path $Project 'scripts\review_exports.py')
            if ($LASTEXITCODE -ne 0) { throw 'San_Francisco MP4s and thumbnails were built. The delivery QA check failed.' }
        }
    }
} finally {
    $Lock.Dispose()
}
