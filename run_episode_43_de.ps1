param([switch]$VoicesOnly,[switch]$VisualsOnly,[switch]$Offline)
$ErrorActionPreference='Stop'
$env:PYTHONUTF8='1'
if($VoicesOnly -and $VisualsOnly){throw 'Choose -VoicesOnly or -VisualsOnly, not both.'}
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
$python=Join-Path $root '.venv\Scripts\python.exe'
$project=Join-Path $root 'Season_05_Wonders_of_the_World\Episode_43_Machu_Picchu\project'
if(-not (Test-Path -LiteralPath $python)){throw 'Missing project .venv\Scripts\python.exe. Create the Python virtual environment first.'}
foreach($tool in @('ffmpeg','ffprobe')){if(-not (Get-Command $tool -ErrorAction SilentlyContinue)){throw "Missing $tool on PATH."}}
if(-not (Test-Path -LiteralPath 'C:\Windows\Fonts\arial.ttf')){throw 'Missing Arial font. Install a licensed Latin font with German glyphs and configure the renderer.'}
& $python -c "import importlib.util,sys; sys.exit(0 if all(importlib.util.find_spec(n) for n in ['numpy','edge_tts']) else 1)"
if($LASTEXITCODE -ne 0){
 & $python -m pip install -r (Join-Path $project 'requirements.txt')
 if($LASTEXITCODE -ne 0){throw 'Episode 43 dependency installation failed.'}
}
$arguments=@((Join-Path $project 'render_de.py'))
if($Offline){$arguments+='--offline'}
if($VoicesOnly){$arguments+='--voices-only'}
if($VisualsOnly){$arguments+='--visuals-only'}
& $python @arguments
if($LASTEXITCODE -ne 0){throw 'German build incomplete. EN/ZH files and German caches are preserved. See qa/german_build_failure.json.'}
if(-not $VoicesOnly){
 $checks=@((Join-Path $project 'validate.py'),'--language','de')
 if($VisualsOnly){$checks+='--review'}
 & $python @checks
 if($LASTEXITCODE -ne 0){throw 'German QA failed. Do not publish; see qa/german_version_qa.md.'}
}
if($VoicesOnly){Write-Host 'German narration and synchronized SRT recorded. Run this launcher without -VoicesOnly to render the German video.'}
elseif($VisualsOnly){Write-Host 'German review passed technical QA. It has provisional captions and music, without narration.'}
else{Write-Host 'German final MP4 passed technical QA. EN/ZH files were preserved. See qa/german_version_qa.md for listening and rights qualifications.'}
