param(
    [Parameter(Mandatory=$true)][string]$GamePath,
    [string]$Bin = (Join-Path $PSScriptRoot "bin"),
    [switch]$ProbeOnly
)
$ErrorActionPreference = "Stop"
$GamePath = (Resolve-Path -LiteralPath $GamePath).Path
$Bin = (Resolve-Path -LiteralPath $Bin).Path
Push-Location -LiteralPath $Bin
try {
    & (Join-Path $Bin "odyssey-mount.exe") probe $GamePath
    if ($LASTEXITCODE -ne 0) { throw "Game resource preflight failed ($LASTEXITCODE)" }
    if (-not $ProbeOnly) {
        if (-not (Test-Path -LiteralPath "shaderpack.erf")) { throw "Missing shaderpack.erf" }
        & (Join-Path $Bin "engine.exe") --game $GamePath --fullscreen false
        if ($LASTEXITCODE -ne 0) { throw "Native runtime failed ($LASTEXITCODE)" }
    }
} finally { Pop-Location }
