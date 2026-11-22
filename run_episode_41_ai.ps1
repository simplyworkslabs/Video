param([switch]$CheckOnly)
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
$python=(Get-Command python -ErrorAction Stop).Source
& $python -c 'import numpy'
if ($LASTEXITCODE -ne 0) { throw 'Use a Python interpreter with NumPy installed.' }
$argsList=@((Join-Path $root 'Season_05_Wonders_of_the_World\Episode_41_Great_Wall_of_China\project\render_ai.py'))
if ($CheckOnly) { $argsList += '--check-only' }
& $python @argsList
if ($LASTEXITCODE -ne 0) { throw 'AI-only render incomplete. Check the image manifest and script error; stock fallback is disabled.' }
