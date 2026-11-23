param(
    [ValidateSet('all','en','zh','de','es','pt','ru')][string]$Language = 'all',
    [switch]$VoicesOnly,
    [switch]$Offline,
    [switch]$Remaining
)
$ErrorActionPreference = 'Stop'
$Root = $PSScriptRoot
$Episode = Join-Path $Root 'Season_05_Wonders_of_the_World\Episode_44_Taj_Mahal'
$Python = Join-Path $Root '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $Python)) { throw "Python venv not found: $Python. Create it and install the episode requirements first." }
foreach ($Tool in @('ffmpeg','ffprobe')) {
    if (-not (Get-Command $Tool -ErrorAction SilentlyContinue)) { throw "Missing $Tool on PATH. Install FFmpeg with FFprobe, then reopen PowerShell." }
}
$Requirements = Join-Path $Episode 'project\requirements.txt'
& $Python -c "import importlib.util,sys; sys.exit(0 if all(importlib.util.find_spec(n) for n in ['numpy','edge_tts']) else 1)"
if ($LASTEXITCODE -ne 0) {
    & $Python -m pip install -r $Requirements
    if ($LASTEXITCODE -ne 0) { throw 'Could not install Episode 44 Python dependencies.' }
}
if (-not (Test-Path -LiteralPath (Join-Path $Episode 'manifests\ai_generation_manifest.json'))) { throw 'Episode assets are not registered. Restore the supplied Episode 44 project files first.' }
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
$Languages = if ($Language -eq 'all') { @('en','zh','de','es','pt','ru') } else { @($Language) }
$Failures = [System.Collections.Generic.List[string]]::new()
foreach ($Code in $Languages) {
    $UpperCode = $Code.ToUpperInvariant()
    if ($Remaining) {
        $VideoPath = Join-Path $Episode "output\Episode_44_Taj_Mahal_${UpperCode}_Final.mp4"
        $QaPath = Join-Path $Episode "qa\technical_qa_${Code}.json"
        $SubtitlePath = Join-Path $Episode "subtitles\Episode_44_${UpperCode}.srt"
        $VoicePath = Join-Path $Episode "audio\narration_${Code}\narration_${Code}.wav"
        if ((Test-Path -LiteralPath $VideoPath -PathType Leaf) -and
            (Test-Path -LiteralPath $QaPath -PathType Leaf) -and
            (Test-Path -LiteralPath $SubtitlePath -PathType Leaf) -and
            (Test-Path -LiteralPath $VoicePath -PathType Leaf)) {
            try {
                $Report = Get-Content -LiteralPath $QaPath -Raw -Encoding UTF8 | ConvertFrom-Json
                $Video = Get-Item -LiteralPath $VideoPath
                $Qa = Get-Item -LiteralPath $QaPath
                if ($Report.production_complete -eq $true -and $Report.language -eq $Code -and
                    $Report.full_decode -eq 'PASS' -and $Video.Length -gt 0 -and $Qa.LastWriteTimeUtc -ge $Video.LastWriteTimeUtc) {
                    Write-Host "Skipping Episode 44 $UpperCode (final and technical QA already present)." -ForegroundColor Green
                    continue
                }
            } catch {
                Write-Warning "Could not read the previous $UpperCode QA report. This language will be rendered again."
            }
        }
    }
    Write-Host "Starting Episode 44 $UpperCode..." -ForegroundColor Cyan
    $Args = @((Join-Path $Episode 'project\render_taj.py'), '--language', $Code)
    if ($VoicesOnly) { $Args += '--voices-only' }
    if ($Offline) { $Args += '--offline' }
    & $Python @Args
    if ($LASTEXITCODE -ne 0) {
        $Failures.Add("$($Code.ToUpperInvariant()) render failed (exit $LASTEXITCODE). Cached recordings/assets are preserved; see Episode_44_Taj_Mahal\qa.")
        continue
    }
    if (-not $VoicesOnly) {
        & $Python (Join-Path $Episode 'project\validate_taj.py') --language $Code
        if ($LASTEXITCODE -ne 0) { $Failures.Add("$($Code.ToUpperInvariant()) QA failed (exit $LASTEXITCODE). See Episode_44_Taj_Mahal\qa.") }
    }
}
if ($Failures.Count -gt 0) { $Failures | ForEach-Object { Write-Host $_ -ForegroundColor Red }; throw 'Episode 44 is incomplete. Successful language files and all generated caches are preserved.' }
if ($VoicesOnly) { Write-Host 'Voice recordings completed. Run again without -VoicesOnly to render and validate MP4s.' -ForegroundColor Yellow }
else { Write-Host 'All requested Episode 44 videos rendered and passed technical QA.' -ForegroundColor Green }
