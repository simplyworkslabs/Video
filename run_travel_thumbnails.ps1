[CmdletBinding()]
param([string]$City)

$ErrorActionPreference = 'Stop'
$Python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $Python)) {
    $Python = (Get-Command python -ErrorAction Stop).Source
}
$Generator = Join-Path $PSScriptRoot 'generate_travel_thumbnails.py'
$GeneratorArguments = @()
if ($City) { $GeneratorArguments += @('--city', $City) }
& $Python -X utf8 $Generator @GeneratorArguments
if ($LASTEXITCODE -ne 0) {
    throw 'Thumbnail generation did not finish. See the message above.'
}
