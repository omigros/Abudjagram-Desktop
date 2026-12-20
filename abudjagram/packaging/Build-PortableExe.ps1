param(
    [Parameter(Mandatory = $true)] [string] $Archive,
    [Parameter(Mandatory = $true)] [string] $Output
)

$ErrorActionPreference = 'Stop'
$archivePath = (Resolve-Path -LiteralPath $Archive).Path
$outputPath = [IO.Path]::GetFullPath($Output)
$outputDirectory = Split-Path -Parent $outputPath
if (-not (Test-Path -LiteralPath $outputDirectory -PathType Container)) {
    throw "Create the output directory first: $outputDirectory"
}
if (Test-Path -LiteralPath $outputPath) {
    throw "Output already exists: $outputPath"
}

$framework = Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319'
$compiler = Join-Path $framework 'csc.exe'
$source = Join-Path $PSScriptRoot 'PortableLauncher.cs'
$icon = Join-Path $PSScriptRoot '..\branding\app-girl-a.ico'

$previousTemp = $env:TEMP
$previousTmp = $env:TMP
try {
    $env:TEMP = $outputDirectory
    $env:TMP = $outputDirectory
    & $compiler /nologo /target:winexe /platform:x64 /optimize+ /codepage:65001 `
        "/out:$outputPath" "/win32icon:$icon" `
        "/resource:$archivePath,Abudjagram.Bundle.zip" `
        /reference:System.Windows.Forms.dll /reference:System.Drawing.dll `
        /reference:System.IO.Compression.dll /reference:System.IO.Compression.FileSystem.dll `
        $source
    if ($LASTEXITCODE -ne 0) { throw "Portable launcher compilation failed ($LASTEXITCODE)." }
    Get-FileHash -LiteralPath $outputPath -Algorithm SHA256
} finally {
    $env:TEMP = $previousTemp
    $env:TMP = $previousTmp
}
