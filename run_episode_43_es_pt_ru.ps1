param(
    [ValidateSet('all','es','pt','ru')][string]$Language='all',
    [switch]$VoicesOnly,
    [switch]$VisualsOnly,
    [switch]$Offline
)
$ErrorActionPreference='Stop'
$env:PYTHONUTF8='1'
if($VoicesOnly -and $VisualsOnly){throw 'Choose -VoicesOnly or -VisualsOnly, not both.'}
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
$python=Join-Path $root '.venv\Scripts\python.exe'
$project=Join-Path $root 'Season_05_Wonders_of_the_World\Episode_43_Machu_Picchu\project'
if(-not (Test-Path -LiteralPath $python)){throw 'Missing .venv\Scripts\python.exe. Create the Python virtual environment first.'}
foreach($tool in @('ffmpeg','ffprobe')){if(-not (Get-Command $tool -ErrorAction SilentlyContinue)){throw "Missing $tool on PATH."}}
if(-not (Test-Path -LiteralPath 'C:\Windows\Fonts\arial.ttf')){throw 'Arial is required for Spanish, Portuguese and Cyrillic overlays/subtitles.'}
& $python -c "import importlib.util,sys; sys.exit(0 if all(importlib.util.find_spec(n) for n in ['numpy','edge_tts']) else 1)"
if($LASTEXITCODE -ne 0){
    & $python -m pip install -r (Join-Path $project 'requirements.txt')
    if($LASTEXITCODE -ne 0){throw 'Episode 43 language dependencies could not be installed.'}
}
& $python (Join-Path $project 'prepare_multilingual.py')
if($LASTEXITCODE -ne 0){throw 'Language preparation failed. Existing approved language versions were not rebuilt.'}
$languages=if($Language -eq 'all'){@('es','pt','ru')}else{@($Language)}
foreach($code in $languages){
    $arguments=@((Join-Path $project 'render_multilingual.py'),'--language',$code)
    if($Offline){$arguments+='--offline'}
    if($VoicesOnly){$arguments+='--voices-only'}
    if($VisualsOnly){$arguments+='--visuals-only'}
    & $python @arguments
    if($LASTEXITCODE -ne 0){throw "$($code.ToUpper()) build incomplete. Cached voice/audio/assets are preserved. See Episode_43_Machu_Picchu\qa\$($code)_build_failure.json. Rerun this script for -Language $code after editing wording if needed."}
    if(-not $VoicesOnly){
        & $python (Join-Path $project 'validate.py') --language $code
        if($LASTEXITCODE -ne 0){throw "$($code.ToUpper()) QA failed. See Episode_43_Machu_Picchu\qa\$($code)_version_qa.md. Do not publish until corrected."}
    }
    if($VoicesOnly){Write-Host "$($code.ToUpper()) narration and timed SRT recorded. Run again without -VoicesOnly to render."}
    elseif($VisualsOnly){Write-Host "$($code.ToUpper()) unvoiced review render passed visual/technical checks; it is not a final narrated video."}
    else{Write-Host "$($code.ToUpper()) final render and technical QA passed."}
}
