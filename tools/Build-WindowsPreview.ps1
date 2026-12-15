# Run from a Visual Studio 2022 x64 Developer PowerShell.
param(
    [Parameter(Mandatory=$true)][string]$VcpkgRoot,
    [switch]$SkipDependencyInstall
)
$ErrorActionPreference = "Stop"
$root = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot "..")).Path
$VcpkgRoot = (Resolve-Path -LiteralPath $VcpkgRoot).Path
function Invoke-Checked {
    param([string]$Program, [string[]]$Arguments)
    & $Program @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$Program failed ($LASTEXITCODE)" }
}
if (-not (Get-Command cl.exe -ErrorAction SilentlyContinue) -or $env:VSCMD_ARG_TGT_ARCH -ne "x64") {
    throw "Open Visual Studio 2022 x64 Developer PowerShell first"
}
Push-Location -LiteralPath $root
try {
    Invoke-Checked python @("tools/fetch_upstreams.py","--source","reone")
    if (-not $SkipDependencyInstall) {
        Invoke-Checked (Join-Path $VcpkgRoot "vcpkg.exe") @("install","--triplet","x64-windows","boost-algorithm","boost-endian","boost-format","boost-functional","boost-program-options","boost-exception","boost-json","boost-regex","boost-stacktrace","glm","sdl2","sdl3","glew","openal-soft","libmad","ffmpeg","wxwidgets","gtest")
    }
    Invoke-Checked cmake @("-S",".upstream/reone","-B","build/reone","-G","Ninja","-DCMAKE_BUILD_TYPE=Release","-DCMAKE_TOOLCHAIN_FILE=$VcpkgRoot/scripts/buildsystems/vcpkg.cmake","-DVCPKG_INSTALLED_DIR=$VcpkgRoot/installed","-DVCPKG_TARGET_TRIPLET=x64-windows","-DVCPKG_MANIFEST_MODE=OFF","-DCMAKE_POLICY_DEFAULT_CMP0167=NEW","-DCMAKE_PROJECT_reone_INCLUDE=$root/cmake/reone-overlay.cmake","-DODYSSEY_ROOT=$root","-DBUILD_TESTS=ON")
    Invoke-Checked cmake @("--build","build/reone","--parallel","2")
    Invoke-Checked ctest @("--test-dir","build/reone","--output-on-failure","--no-tests=error")
    & (Join-Path $PSScriptRoot "Prepare-WindowsPreview.ps1") -Bin "build/reone/bin" -VcpkgRoot $VcpkgRoot
    Invoke-Checked python @("tests/windows_preview.py","--preview","out/windows-preview")
    Invoke-Checked python @("tests/test_zip_preview.py")
    Invoke-Checked python @("tools/zip_preview.py","--preview","out/windows-preview","--output","out/OpenOdysseyEngine-0.4.2-windows-x64.zip")
} finally { Pop-Location }
