# Experimental Windows build

The Windows native preview workflow compiles the pinned reone engine and OpenOdysseyEngine adapters with MSVC, vcpkg and Ninja. It runs synthetic tests and verifies the expected EXE and shaderpack outputs. The workflow retains diagnostics, not a redistributable game package; redistribution and dependency licensing need review first.

To build locally, use a Visual Studio 2022 x64 developer prompt with Python, Git, CMake, Ninja and vcpkg installed. Follow the dependency and configure commands in .github/workflows/windows-preview.yml, using your own vcpkg and workspace paths. Run the build and CTest commands there.

From PowerShell in the repository root, using an owned game installation:

```powershell
.\tools\Start-Odyssey.ps1 -GamePath "C:\Games\KOTOR" -Bin ".\build\reone\bin" -ProbeOnly
.\tools\Start-Odyssey.ps1 -GamePath "C:\Games\KOTOR" -Bin ".\build\reone\bin"
```

The first command checks resources without launching graphics. The second runs the existing native reone engine with the original game data and generated shaderpack. It does not establish that menu or gameplay works until tested locally. Keep game data and logs out of the public repository.
