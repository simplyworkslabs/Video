param([switch]$VoicesOnly,[switch]$VisualsOnly,[switch]$Offline)
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
$python=Join-Path $root '.venv\Scripts\python.exe'
$project=Join-Path $root 'Season_05_Wonders_of_the_World\Episode_43_Machu_Picchu\project'
if(-not (Test-Path -LiteralPath $python)){throw 'Missing .venv\Scripts\python.exe. Create the project virtual environment with Python 3.11 or newer first.'}
foreach($tool in @('ffmpeg','ffprobe')){
 if(-not (Get-Command $tool -ErrorAction SilentlyContinue)){throw "Missing $tool on PATH. Install FFmpeg with FFprobe, then reopen PowerShell."}
}
& $python -c "import importlib.util,sys; sys.exit(0 if all(importlib.util.find_spec(n) for n in ['numpy','edge_tts']) else 1)"
if($LASTEXITCODE -ne 0){
 & $python -m pip install -r (Join-Path $project 'requirements.txt')
 if($LASTEXITCODE -ne 0){throw 'Could not install Episode 43 Python dependencies.'}
}
$arguments=@((Join-Path $project $(if($VoicesOnly){'voices.py'}else{'render.py'})))
if($Offline){$arguments+='--offline'}
if($VisualsOnly -and -not $VoicesOnly){$arguments+='--visuals-only'}
& $python @arguments
if($LASTEXITCODE -ne 0){throw 'Episode 43 incomplete. All completed assets and speech caches are preserved. See Episode_43_Machu_Picchu/qa.'}
if(-not $VoicesOnly){
 $checks=@((Join-Path $project 'validate.py'))
 if($VisualsOnly){$checks+='--review'}
 & $python @checks
 if($LASTEXITCODE -ne 0){throw 'Episode 43 QA failed. Do not publish until corrected.'}
}
if($VoicesOnly){Write-Host 'Both real narration tracks and synchronized SRT files are cached. Run this launcher without -VoicesOnly to render.'}
elseif($VisualsOnly){Write-Host 'Both review cuts passed technical checks. They contain music and provisional captions, without narration.'}
else{Write-Host 'Both narrated MP4 files passed technical checks. See qa/final_review.md for remaining listening, rights and animation qualifications.'}
