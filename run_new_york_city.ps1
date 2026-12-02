[CmdletBinding()]
param(
    [ValidateSet('all','en-US','zh-CN','de-DE','ru-RU')][string]$Language = 'all',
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
$Project = Join-Path $PSScriptRoot 'output\New_York_City'
$Arguments = @((Join-Path $Project 'scripts\production.py'), '--language', $Language)
if ($Offline) { $Arguments += '--offline' }
if ($VoicesOnly) { $Arguments += '--voices-only' }
if ($Preview) { $Arguments += '--preview' }
if ($Documentary) { $Arguments += '--documentary' }
if ($PlanOnly) {
    & $Python @Arguments --plan-only
    if ($LASTEXITCODE -ne 0) { throw 'New_York_City preflight failed. See the error above.' }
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
    if ($LASTEXITCODE -ne 0) { throw 'Could not install the New_York_City dependencies.' }
}

$Cache = Join-Path $Project 'cache'
[System.IO.Directory]::CreateDirectory($Cache) | Out-Null
try {
    $Lock = [System.IO.File]::Open((Join-Path $Cache 'launcher.lock'), 'OpenOrCreate', 'ReadWrite', 'None')
} catch [System.IO.IOException] {
    throw 'Another New_York_City build is running or the workspace is locked.'
}
try {
    & $Python @Arguments
    if ($LASTEXITCODE -ne 0) { throw 'New_York_City build did not finish. See the error above. Existing exports and cached takes were preserved.' }
} finally {
    $Lock.Dispose()
}
