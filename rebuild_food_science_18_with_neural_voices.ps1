$ErrorActionPreference='Stop'
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
$python=(Get-Command python -ErrorAction Stop).Source
& $python -c 'import numpy'
if ($LASTEXITCODE -ne 0) { throw 'Selected Python requires NumPy. Use the existing project interpreter.' }
& $python (Join-Path $root 'Food_Science_Explained\Season_02\Episode_18_Canned_Foods\render.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 18 rendering failed. Completed files and successful speech caches are preserved.' }
& $python (Join-Path $root 'Food_Science_Explained\Season_02\Episode_18_Canned_Foods\validate.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 18 validation failed. See export_validation.json.' }
