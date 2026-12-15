# Experimental Windows build

The Windows native preview workflow compiles the pinned reone engine and OpenOdysseyEngine adapters with MSVC, vcpkg and Ninja. It runs synthetic tests and verifies the expected EXE and shaderpack outputs. The 0.3.0 Windows run failed during Northern Lights checkout, before compilation. Version 0.4.0 stages only reone on Windows and attempts to prepare a local preview with runtime files, source archives and license/provenance records. Linux 0.4.0 passed; Windows failed because Visual Studio selected a different vcpkg root after dependency installation. Version 0.4.1 explicitly selects one dependency root and adds staged launcher tests. Windows 0.4.1 compiled and passed CTest (3/3), and its preview was staged successfully. The final launcher test failed due to Python environment key casing. Version 0.4.2 fixes that issue, tests native executable argument handling and missing game data, and creates a verified local ZIP. Public binary distribution remains blocked pending dependency redistribution and corresponding-source review.

To build locally, use a Visual Studio 2022 x64 developer prompt with Python, Git, CMake, Ninja and vcpkg installed. Follow the dependency and configure commands in .github/workflows/windows-preview.yml, using your own vcpkg and workspace paths. Stage only reone using `python tools/fetch_upstreams.py --source reone`. Run the build and CTest commands there. Alternatively, run `./tools/Build-WindowsPreview.ps1 -VcpkgRoot C:/vcpkg` from the repository root in an x64 Developer PowerShell. It stages reone, installs dependencies, builds, tests and prepares a local preview and out/OpenOdysseyEngine-0.4.2-windows-x64.zip. This ZIP is for local testing, not approved for redistribution. After a successful manual build, run `./tools/Prepare-WindowsPreview.ps1 -Bin build/reone/bin -VcpkgRoot C:/vcpkg` to prepare a local preview under out/windows-preview.

From PowerShell in the repository root, using an owned game installation:

```powershell
.\tools\Start-Odyssey.ps1 -GamePath "C:\Games\KOTOR" -Bin ".\build\reone\bin" -ProbeOnly
.\tools\Start-Odyssey.ps1 -GamePath "C:\Games\KOTOR" -Bin ".\build\reone\bin"
```

The first command checks resources without launching graphics. The second runs the existing native reone engine with the original game data and generated shaderpack. It does not establish that menu or gameplay works until tested locally. The launcher stores per-session diagnostics. See [retail validation](RETAIL_VALIDATION.md). Keep game data and logs out of the public repository.
