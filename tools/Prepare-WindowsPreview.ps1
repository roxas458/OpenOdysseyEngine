param(
    [Parameter(Mandatory=$true)][string]$Bin,
    [string]$Destination = (Join-Path $PSScriptRoot "../out/windows-preview"),
    [Parameter(Mandatory=$true)][string]$VcpkgRoot
)
$ErrorActionPreference = "Stop"
$root = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot "..")).Path
$Bin = (Resolve-Path -LiteralPath $Bin).Path
$VcpkgRoot = (Resolve-Path -LiteralPath $VcpkgRoot).Path
if (Test-Path -LiteralPath $Destination) { throw "Preview destination already exists" }
New-Item -ItemType Directory -Path $Destination | Out-Null
$dest = (Resolve-Path -LiteralPath $Destination).Path
New-Item -ItemType Directory -Path (Join-Path $dest "bin"), (Join-Path $dest "licenses"), (Join-Path $dest "sources") | Out-Null
foreach ($name in @("engine.exe","odyssey-mount.exe","odyssey-resource.exe","shaderpack.erf")) {
    Copy-Item -LiteralPath (Join-Path $Bin $name) -Destination (Join-Path $dest "bin")
}
# vcpkg's MSVC app-local deployment supplies DLLs beside the executable.
Get-ChildItem -LiteralPath $Bin -File -Filter "*.dll" | Copy-Item -Destination (Join-Path $dest "bin")
Copy-Item -LiteralPath (Join-Path $root "tools/Start-Odyssey.ps1"), (Join-Path $root "README.md"), (Join-Path $root "LICENSE"), (Join-Path $root "THIRD_PARTY_NOTICES.md"), (Join-Path $root "upstreams.lock.json"), (Join-Path $root "docs/RETAIL_VALIDATION.md") -Destination $dest
Copy-Item -LiteralPath (Join-Path $root ".upstream/reone/COPYING") -Destination (Join-Path $dest "licenses/reone-COPYING")
$share = Join-Path $VcpkgRoot "installed/x64-windows/share"
if (Test-Path -LiteralPath $share) {
    Get-ChildItem -LiteralPath $share -Directory | ForEach-Object {
        $port = $_
        $license = Join-Path $port.FullName "copyright"
        if (Test-Path -LiteralPath $license) {
            Copy-Item -LiteralPath $license -Destination (Join-Path $dest ("licenses/" + $port.Name + ".txt"))
        }
    }
}
& (Join-Path $VcpkgRoot "vcpkg.exe") list | Set-Content -LiteralPath (Join-Path $dest "sources/vcpkg-packages.txt")
if ($LASTEXITCODE -ne 0) { throw "vcpkg list failed" }
& git -C $VcpkgRoot rev-parse HEAD | Set-Content -LiteralPath (Join-Path $dest "sources/vcpkg-revision.txt")
if ($LASTEXITCODE -ne 0) { throw "vcpkg provenance unavailable" }
& git -C $root archive --format=zip "--output=$(Join-Path $dest 'sources/OpenOdysseyEngine.zip')" HEAD
if ($LASTEXITCODE -ne 0) { throw "Project source archive failed" }
& git -C (Join-Path $root ".upstream/reone") archive --format=zip "--output=$(Join-Path $dest 'sources/reone.zip')" HEAD
if ($LASTEXITCODE -ne 0) { throw "Upstream source archive failed" }
Get-ChildItem -LiteralPath (Join-Path $dest "bin") -File | Sort-Object Name | ForEach-Object {
    [PSCustomObject]@{ name = $_.Name; bytes = $_.Length; sha256 = (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash }
} | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $dest "sources/runtime-manifest.json") -Encoding UTF8
Write-Host "Local preview staged: $dest"
