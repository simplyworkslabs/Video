$ErrorActionPreference='Stop'
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
$python=(Get-Command python -ErrorAction Stop).Source
& $python -c 'import numpy'
if ($LASTEXITCODE -ne 0) { throw 'Selected Python requires NumPy. Use the existing project interpreter with NumPy installed.' }
& $python (Join-Path $root 'Food_Science_Explained\Season_02\Episode_14_Sweeteners\render.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 14 rendering failed. Completed files and successful speech cache entries are preserved.' }
& $python (Join-Path $root 'Food_Science_Explained\Season_02\Episode_14_Sweeteners\validate.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 14 validation failed. See export_validation.json in the episode directory.' }
