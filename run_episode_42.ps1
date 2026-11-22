param([switch]$VoicesOnly,[switch]$VisualsOnly,[switch]$Offline)
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
$python=Join-Path $root '.venv\Scripts\python.exe'
$project=Join-Path $root 'Season_05_Wonders_of_the_World\Episode_42_Petra\project'
if (-not (Test-Path -LiteralPath $python)) { throw 'Existing project .venv is required (numpy, edge-tts).' }
$arguments=@((Join-Path $project $(if($VoicesOnly){'voices.py'}else{'render.py'})))
if($Offline){$arguments+='--offline'}
if($VisualsOnly -and -not $VoicesOnly){$arguments+='--visuals-only'}
& $python @arguments
if($LASTEXITCODE -ne 0){throw 'Episode 42 incomplete. Completed assets and recordings are cached; see Episode_42_Petra/qa.'}
if(-not $VoicesOnly){
 $checks=@((Join-Path $project 'validate.py'))
 if($VisualsOnly){$checks+='--review'}
 & $python @checks
 if($LASTEXITCODE -ne 0){throw 'Episode 42 validation failed. Do not publish until QA passes.'}
}
