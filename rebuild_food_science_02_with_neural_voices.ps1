$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$Python = (Get-Command python -ErrorAction Stop).Source
$Episode = Join-Path $ProjectRoot "Food_Science_Explained\Episode_02_Tomatoes"
$Renderer = Join-Path $Episode "render_episode_02.py"
$Validator = Join-Path $Episode "validate_episode_02.py"
$env:VIDEO_USE_CACHE = "1"

if (-not (Test-Path (Join-Path $ProjectRoot ".venv\Scripts\edge-tts.exe"))) {
    throw "Neural voice is not installed. Run install_neural_voice.ps1 first."
}

& $Python $Renderer --language both
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $Python $Validator
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Finished Food Science Explained Episode 02."
Write-Host (Join-Path $Episode "Food_Science_02_Tomatoes_Chinese.mp4")
Write-Host (Join-Path $Episode "Food_Science_02_Tomatoes_English.mp4")
