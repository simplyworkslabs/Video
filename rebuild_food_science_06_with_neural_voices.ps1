$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$python = 'python'

function Invoke-CheckedPython {
    param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Arguments)
    & $python @Arguments
    if ($LASTEXITCODE -ne 0) { throw "Python command failed with exit code $LASTEXITCODE" }
}

$env:VIDEO_USE_CACHE = '1'
Invoke-CheckedPython (Join-Path $root 'Food_Science_Explained\Episode_06_Garlic\render_episode_06.py')
Invoke-CheckedPython (Join-Path $root 'Food_Science_Explained\Episode_06_Garlic\validate_episode_06.py')
