# Read-only checks; never print API values, install tools, or start the application.
[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$script:missing = @()

function Test-Tool([string] $Name, [string[]] $Paths = @()) {
    $cmd = Get-Command $Name -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    $path = if ($cmd -and $cmd.Source -notmatch '[\\/]Microsoft[\\/]WindowsApps[\\/]') {
        $cmd.Source
    } else {
        $Paths | Where-Object { Test-Path -LiteralPath $_ -PathType Leaf } | Select-Object -First 1
    }
    if ($path) {
        Write-Host "${Name}: $path"
    } else {
        Write-Warning "$Name is unavailable in this shell (Windows Store aliases are ignored)."
        $script:missing += $Name
    }
}

if ([Environment]::OSVersion.Platform -ne [PlatformID]::Win32NT) {
    throw 'This preflight must run on Windows.'
}

$version = Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion'
Write-Host "Windows: $($version.ProductName), build $($version.CurrentBuildNumber)"
Write-Host "Workspace: $root"
Test-Tool 'git.exe'
Test-Tool 'cmake.exe' @((Join-Path $env:ProgramFiles 'CMake\bin\cmake.exe'))
Test-Tool 'cl.exe'
Test-Tool 'python.exe' @(
    (Join-Path $env:LOCALAPPDATA 'Programs\Python\Python311\python.exe'),
    (Join-Path $env:LOCALAPPDATA 'Programs\Python\Python312\python.exe')
)
$kits = Join-Path ${env:ProgramFiles(x86)} 'Windows Kits\10\bin'
if (!(Test-Path -LiteralPath $kits -PathType Container)) {
    Write-Warning 'Windows SDK was not found at its standard installation path.'
    $script:missing += 'Windows SDK'
}
foreach ($p in @('cmake\run_cmake.py', 'Telegram\configure.py')) {
    if (!(Test-Path -LiteralPath (Join-Path $root $p) -PathType Leaf)) {
        Write-Warning "Missing repository file: $p"
        $script:missing += $p
    }
}
if ($missing.Count) {
    throw ('Build prerequisites not verified: ' + ($missing -join ', '))
}
Write-Host 'Base tools found. Qt, component libraries, build credentials, and runtime compatibility still require separate verification.'
