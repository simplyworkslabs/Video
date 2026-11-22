$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$edgePath = Join-Path $projectRoot '.venv\Scripts\edge-tts.exe'

if (-not (Test-Path -LiteralPath $edgePath)) {
    throw 'Neural voice support is missing. Run install_neural_voice.ps1 first.'
}

Push-Location $projectRoot
try {
    $env:VIDEO_USE_CACHE = '1'
    python generate_video.py
    python validate_outputs.py
}
finally {
    Pop-Location
}

Write-Host ''
Write-Host 'Rebuilt the final MP4 with the neural voice.' -ForegroundColor Green
