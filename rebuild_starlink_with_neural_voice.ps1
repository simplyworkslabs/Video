$ErrorActionPreference='Stop'
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
$edge=Join-Path $root '.venv\Scripts\edge-tts.exe'
if(-not(Test-Path -LiteralPath $edge)){throw 'Run install_neural_voice.ps1 first.'}
Push-Location $root
try{$env:VIDEO_USE_CACHE='1';python starlink_orbit/render_starlink.py;python starlink_orbit/validate_starlink.py}finally{Pop-Location}
Write-Host 'Completed Why_Starlink_Satellites_Stay_In_Orbit.mp4 with neural narration.' -ForegroundColor Green
