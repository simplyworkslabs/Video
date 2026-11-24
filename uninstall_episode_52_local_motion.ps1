[CmdletBinding(SupportsShouldProcess = $true, ConfirmImpact = 'Medium')]
param()

$ErrorActionPreference = 'Stop'

function Remove-CacheDirectory([System.IO.DirectoryInfo]$Directory) {
    foreach ($Entry in $Directory.GetFileSystemInfos()) {
        $IsLink = ($Entry.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0
        if ($Entry -is [System.IO.DirectoryInfo]) {
            if ($IsLink) {
                [System.IO.Directory]::Delete($Entry.FullName, $false)
            } else {
                Remove-CacheDirectory $Entry
            }
        } else {
            if (-not $IsLink -and $Entry.IsReadOnly) { $Entry.IsReadOnly = $false }
            [System.IO.File]::Delete($Entry.FullName)
        }
    }
    [System.IO.Directory]::Delete($Directory.FullName, $false)
}

$Root = (Get-Item -LiteralPath $PSScriptRoot -Force).FullName.TrimEnd('\')
$Project = Join-Path $Root 'Season_6_Architectural_Icons\Episode_52_Statue_of_Liberty\project'
if (-not (Test-Path -LiteralPath (Join-Path $Project 'render_liberty.py') -PathType Leaf)) {
    throw 'Run this script from the video project root.'
}
$Cache = [System.IO.Path]::GetFullPath((Join-Path $Project 'cache\local_motion'))
if (-not $Cache.StartsWith($Root + '\', [System.StringComparison]::OrdinalIgnoreCase)) {
    throw "The cache path is outside the workspace: $Cache"
}
if (-not (Test-Path -LiteralPath $Cache)) {
    Write-Output 'The Episode 52 local motion environment and model cache are already absent.'
    return
}

$Directory = Get-Item -LiteralPath $Cache -Force
if ($Directory -isnot [System.IO.DirectoryInfo]) { throw "Expected a local motion cache directory: $Cache" }
for ($Ancestor = $Directory; $null -ne $Ancestor; $Ancestor = $Ancestor.Parent) {
    if (($Ancestor.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0) {
        throw "The cache path passes through a symbolic link or junction: $($Ancestor.FullName)"
    }
}

if ($PSCmdlet.ShouldProcess($Cache, 'Remove the isolated OpenVINO environment and downloaded LTX model cache')) {
    Remove-CacheDirectory $Directory
    Write-Output "Removed the Episode 52 local motion environment and model cache from $Cache."
}
