$ErrorActionPreference='Stop'
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
$python=(Get-Command python -ErrorAction Stop).Source
& $python -c 'import numpy'
if ($LASTEXITCODE -ne 0) { throw 'Selected Python requires NumPy. Use the existing project interpreter with NumPy installed.' }
& $python (Join-Path $root 'Food_Science_Explained\Season_02\Episode_11_Eggs\render.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 11 rendering failed. Existing successful audio cache files are preserved.' }
& $python (Join-Path $root 'Food_Science_Explained\Season_02\Episode_11_Eggs\validate.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 11 validation failed. See export_validation.json in the episode directory.' }
