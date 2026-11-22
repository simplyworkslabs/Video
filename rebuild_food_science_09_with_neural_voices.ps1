$ErrorActionPreference='Stop'
$root=Split-Path -Parent $MyInvocation.MyCommand.Path
$python=(Get-Command python -ErrorAction Stop).Source
& $python -c 'import numpy'
if ($LASTEXITCODE -ne 0) { throw 'The selected Python requires NumPy. Install the project requirements in that interpreter.' }
& $python (Join-Path $root 'Food_Science_Explained\Episode_09_Fruit_Juice\render.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 09 rendering failed. Completed files are preserved.' }
& $python (Join-Path $root 'Food_Science_Explained\Episode_09_Fruit_Juice\validate.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 09 export validation failed.' }
