$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$edgePath = Join-Path $projectRoot '.venv\Scripts\edge-tts.exe'
$renderer = Join-Path $projectRoot 'nvda_short\render_nvda.py'
$validator = Join-Path $projectRoot 'nvda_short\validate_nvda.py'

if (-not (Test-Path -LiteralPath $edgePath)) {
    throw 'Neural voice support is missing. Run install_neural_voice.ps1 first.'
}
if (-not (Test-Path -LiteralPath $renderer)) {
    throw 'NVDA renderer is missing.'
}

Push-Location $projectRoot
try {
    $env:VIDEO_USE_CACHE = '1'
    python $renderer
    python $validator
}
finally {
    Pop-Location
}

Write-Host ''
Write-Host 'Completed NVDA_Down_48_Percent_Should_You_Buy.mp4 with neural narration.' -ForegroundColor Green
