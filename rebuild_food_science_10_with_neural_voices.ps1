$ErrorActionPreference='Stop'
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
$python=(Get-Command python -ErrorAction Stop).Source
& $python -c 'import numpy'
if ($LASTEXITCODE -ne 0) { throw 'Selected Python requires NumPy. Use the project Python environment with NumPy installed.' }
& $python (Join-Path $root 'Food_Science_Explained\Episode_10_Kidney_Stones\render.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 10 rendering failed. Existing audio cache and outputs are preserved.' }
& $python (Join-Path $root 'Food_Science_Explained\Episode_10_Kidney_Stones\validate.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 10 export validation failed. See export_validation.json.' }
