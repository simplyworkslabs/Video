$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
& python (Join-Path $root 'Food_Science_Explained\Episode_07_Yogurt\render.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 07 rendering failed. Completed assets have been preserved.' }
& python (Join-Path $root 'Food_Science_Explained\Episode_07_Yogurt\validate.py')
if ($LASTEXITCODE -ne 0) { throw 'Episode 07 validation failed.' }
