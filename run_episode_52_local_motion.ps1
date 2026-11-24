param(
    [ValidateSet('GPU','CPU')][string]$Device = 'GPU'
)

$ErrorActionPreference = 'Stop'
$Episode = Join-Path $PSScriptRoot 'Season_6_Architectural_Icons\Episode_52_Statue_of_Liberty'
$PilotDir = Join-Path $Episode 'project\cache\local_motion'
$BasePython = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
$PilotPython = Join-Path $PilotDir 'venv\Scripts\python.exe'
$Requirements = Join-Path $Episode 'project\local_motion_requirements.txt'
$RequirementsHash = (Get-FileHash -LiteralPath $Requirements -Algorithm SHA256).Hash
$InstalledHash = Join-Path $PilotDir 'requirements.sha256'

if (-not (Test-Path -LiteralPath $BasePython)) { throw 'The project Python environment is missing.' }
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) { throw 'FFmpeg is missing from PATH.' }
$NeedsEnv = -not (Test-Path -LiteralPath $PilotPython -PathType Leaf)
if ($NeedsEnv) {
    & $BasePython -m venv (Join-Path $PilotDir 'venv')
    if ($LASTEXITCODE -ne 0) { throw 'Could not create the isolated local-motion environment.' }
}
if ($NeedsEnv -or -not (Test-Path -LiteralPath $InstalledHash) -or
    (Get-Content -LiteralPath $InstalledHash -Raw).Trim() -ne $RequirementsHash) {
    Write-Host 'Installing the OpenVINO 2026.5 image-to-video runtime. The model cache is kept.'
    & $PilotPython -m pip install --pre --upgrade --only-binary=:all: --retries 1 --timeout 15 -r $Requirements
    if ($LASTEXITCODE -ne 0) { throw 'Could not install the OpenVINO 2026.5 runtime from Intel and PyPI. The downloaded model is preserved.' }
    & $PilotPython (Join-Path $Episode 'project\local_motion_pilot.py') --check-runtime
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    Set-Content -LiteralPath $InstalledHash -Value $RequirementsHash -Encoding ASCII
}

& $PilotPython (Join-Path $Episode 'project\local_motion_pilot.py') --device $Device
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
