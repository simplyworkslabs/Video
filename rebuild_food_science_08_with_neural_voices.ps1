$ErrorActionPreference='Stop'
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
& python (Join-Path $root 'Food_Science_Explained\Episode_08_Nuts\render.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 08 render failed; completed work preserved.' }
& python (Join-Path $root 'Food_Science_Explained\Episode_08_Nuts\validate.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 08 validation failed.' }
