$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$Python = (Get-Command python -ErrorAction Stop).Source
$Renderer = Join-Path $ProjectRoot "Spinach_Oxalates_Shorts\render_spinach.py"
$Validator = Join-Path $ProjectRoot "Spinach_Oxalates_Shorts\validate_spinach.py"
$env:VIDEO_USE_CACHE = "1"

if (-not (Test-Path (Join-Path $ProjectRoot ".venv\Scripts\edge-tts.exe"))) {
    throw "Neural voice is not installed. Run install_neural_voice.ps1 first."
}

& $Python $Renderer --language both
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

& $Python $Validator
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Finished both neural-voice videos."
Write-Host (Join-Path $ProjectRoot "Spinach_Oxalates_Shorts\Spinach_Oxalates_Chinese_Short.mp4")
Write-Host (Join-Path $ProjectRoot "Spinach_Oxalates_Shorts\Spinach_Oxalates_English_Short.mp4")
