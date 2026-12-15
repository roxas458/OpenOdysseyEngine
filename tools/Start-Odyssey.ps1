param(
    [Parameter(Mandatory=$true)][string]$GamePath,
    [string]$Bin = (Join-Path $PSScriptRoot "bin"),
    [string]$LogRoot = (Join-Path $PSScriptRoot "logs"),
    [switch]$ProbeOnly
)
$ErrorActionPreference = "Stop"
$GamePath = (Resolve-Path -LiteralPath $GamePath).Path
$Bin = (Resolve-Path -LiteralPath $Bin).Path
$session = Join-Path $LogRoot ("session-" + [DateTime]::UtcNow.ToString("yyyyMMdd-HHmmss") + "-" + [Guid]::NewGuid().ToString("N").Substring(0,8))
New-Item -ItemType Directory -Path $session -Force | Out-Null
$session = (Resolve-Path -LiteralPath $session).Path
$report = [ordered]@{ startedUtc = [DateTime]::UtcNow.ToString("o"); mode = $(if ($ProbeOnly) {"probe"} else {"launch"}); probeExit = $null; runtimeExit = $null; menu = "not_verified"; graphics = "not_verified"; audio = "not_verified"; firstArea = "not_verified"; modelsTexturesAnimations = "not_verified" }
$start = [DateTime]::UtcNow
Push-Location -LiteralPath $Bin
try {
    $probe = Start-Process -FilePath (Join-Path $Bin "odyssey-mount.exe") -ArgumentList @("probe", ('"' + $GamePath + '"')) -WorkingDirectory $Bin -RedirectStandardOutput (Join-Path $session "probe.stdout.log") -RedirectStandardError (Join-Path $session "probe.stderr.log") -NoNewWindow -Wait -PassThru
    $report.probeExit = $probe.ExitCode
    Get-Content -LiteralPath (Join-Path $session "probe.stdout.log")
    if ($probe.ExitCode -ne 0) { throw "Game resource preflight failed ($($probe.ExitCode))" }
    if (-not $ProbeOnly) {
        if (-not (Test-Path -LiteralPath "shaderpack.erf")) { throw "Missing shaderpack.erf" }
        $engine = Start-Process -FilePath (Join-Path $Bin "engine.exe") -ArgumentList @("--game", ('"' + $GamePath + '"'), "--fullscreen", "false") -WorkingDirectory $Bin -RedirectStandardOutput (Join-Path $session "runtime.stdout.log") -RedirectStandardError (Join-Path $session "runtime.stderr.log") -NoNewWindow -Wait -PassThru
        $report.runtimeExit = $engine.ExitCode
        if ($engine.ExitCode -ne 0) { throw "Native runtime failed ($($engine.ExitCode))" }
    }
} finally {
    if (-not $ProbeOnly -and (Test-Path -LiteralPath "engine.log")) {
        $log = Get-Item -LiteralPath "engine.log"
        if ($log.LastWriteTimeUtc -ge $start) { Copy-Item -LiteralPath $log.FullName -Destination (Join-Path $session "engine.log") }
    }
    $report.finishedUtc = [DateTime]::UtcNow.ToString("o")
    $report | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $session "report.json") -Encoding UTF8
    Pop-Location
    Write-Host "Diagnostics: $session"
}
