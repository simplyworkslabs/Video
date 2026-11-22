param(
    [switch]$Final,
    [switch]$CheckOnly,
    [switch]$Offline,
    [switch]$NoVoice,
    [string]$SourceFile
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$episode = Join-Path $root 'Season_05_Wonders_of_the_World\Episode_41_Great_Wall_of_China'
$python = Join-Path $root '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $python)) {
    $basePython = (Get-Command python -ErrorAction Stop).Source
    & $basePython -m venv (Join-Path $episode '.venv')
    if ($LASTEXITCODE -ne 0) { throw 'Could not create the episode Python environment.' }
    $python = Join-Path $episode '.venv\Scripts\python.exe'
}
foreach ($tool in @('ffmpeg','ffprobe')) {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) { throw "$tool is required on PATH. Install FFmpeg from its official distribution first." }
}
& $python -c 'import importlib.util,sys; sys.exit(0 if all(importlib.util.find_spec(m) for m in (''numpy'',''edge_tts'')) else 1)'
if ($LASTEXITCODE -ne 0) {
    if ($Offline) { throw 'Offline mode requires numpy and edge-tts already installed.' }
    & $python -m pip install -r (Join-Path $episode 'project\requirements.txt')
    if ($LASTEXITCODE -ne 0) { throw 'Python dependency installation failed.' }
}
$arguments = @((Join-Path $episode 'project\produce.py'))
if ($Final) { $arguments += '--final' }
if ($CheckOnly) { $arguments += '--check-only' }
if ($Offline) { $arguments += '--offline' }
if ($NoVoice) { $arguments += '--no-voice' }
if ($SourceFile) { $arguments += @('--source-file', (Resolve-Path -LiteralPath $SourceFile).Path) }
& $python @arguments
if ($LASTEXITCODE -ne 0) { throw 'Episode 41 did not finish. See its qa folder. Completed assets and caches are preserved.' }
