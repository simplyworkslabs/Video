param(
    [switch]$Offline,
    [switch]$PlanOnly,
    [switch]$VoicesOnly,
    [switch]$VisualsOnly
)

$ErrorActionPreference = 'Stop'
if (@($PlanOnly, $VoicesOnly, $VisualsOnly).Where({ $_ }).Count -gt 1) {
    throw 'Choose one of -PlanOnly, -VoicesOnly or -VisualsOnly.'
}
$env:PYTHONUTF8 = '1'
$Python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
$Project = Join-Path $PSScriptRoot 'Season_7_Lost_Cities\Episode_67_Persepolis\project'
if (-not (Test-Path -LiteralPath $Python)) { throw "Missing repository Python at $Python." }

$Arguments = @((Join-Path $Project 'render.py'))
if ($PlanOnly) { $Arguments += '--plan-only' }
if ($Offline) { $Arguments += '--offline' }
if ($VoicesOnly) { $Arguments += '--voices-only' }
if ($VisualsOnly) { $Arguments += '--visuals-only' }

$LockPath = Join-Path $Project 'cache\launcher.lock'
[System.IO.Directory]::CreateDirectory((Split-Path -Parent $LockPath)) | Out-Null
try {
    $Lock = [System.IO.File]::Open($LockPath, 'OpenOrCreate', 'ReadWrite', 'None')
} catch [System.IO.IOException] {
    throw 'Episode 67 is already running or its workspace is locked.'
}

try {
    if (-not $PlanOnly) {
        if (-not $VoicesOnly) {
            & $Python (Join-Path $Project 'render.py') --check-visual-inputs
            if ($LASTEXITCODE -ne 0) { throw 'The original Episode 67 visual package is incomplete. Wait for the local PNGs and generation records before rerunning.' }
        }
        foreach ($Tool in @('ffmpeg','ffprobe')) {
            if (-not (Get-Command $Tool -ErrorAction SilentlyContinue)) { throw "Missing $Tool on PATH." }
        }
        $Imports = 'import numpy'
        $Dependencies = @('numpy>=1.26,<3')
        if (-not $VoicesOnly) {
            $Imports += '; import PIL'
            $Dependencies += 'Pillow>=10,<13'
        }
        if (-not $Offline -and -not $VisualsOnly) {
            $Imports += '; import edge_tts'
            $Dependencies += 'edge-tts>=7.3.1,<8'
        }
        & $Python -c $Imports
        if ($LASTEXITCODE -ne 0) {
            if ($Offline) { throw 'Install the free Episode 67 Python dependencies before running offline.' }
            & $Python -m pip --isolated install --index-url https://pypi.org/simple @Dependencies
            if ($LASTEXITCODE -ne 0) { throw 'Could not install Episode 67 dependencies.' }
        }
    }
    & $Python @Arguments
    $EpisodeExit = $LASTEXITCODE
} finally {
    $Lock.Dispose()
}
if ($EpisodeExit -ne 0) {
    throw 'Episode 67 is incomplete. See the error above and Episode_67_Persepolis\qa. Verified exports and cached source assets are preserved.'
}
