$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$venvPath = Join-Path $projectRoot '.venv'
$pythonPath = Join-Path $venvPath 'Scripts\python.exe'
$edgePath = Join-Path $venvPath 'Scripts\edge-tts.exe'

Write-Host 'Creating the project-local Python environment...'
if (-not (Test-Path -LiteralPath $pythonPath)) {
    python -m venv $venvPath
}

Write-Host 'Installing the neural speech generator...'
& $pythonPath -m pip install --upgrade pip
& $pythonPath -m pip install --upgrade edge-tts

if (-not (Test-Path -LiteralPath $edgePath)) {
    throw 'edge-tts installation did not produce the expected executable.'
}

Write-Host ''
Write-Host 'Neural voice support is installed.' -ForegroundColor Green
Write-Host 'Next run: powershell -ExecutionPolicy Bypass -File rebuild_with_neural_voice.ps1'
