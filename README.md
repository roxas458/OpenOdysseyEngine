# OpenOdysseyEngine

**Independent open-source Odyssey engine integration for Star Wars: Knights of the Old Republic I & II.**

[![Native integration](https://github.com/roxas458/OpenOdysseyEngine/actions/workflows/native-baseline.yml/badge.svg)](https://github.com/roxas458/OpenOdysseyEngine/actions/workflows/native-baseline.yml)

## 0.4.2 — Windows Runtime Validation & First Campaign Boot (development)

The CMake superbuild compiles the pinned native reone runtime and independent xoreos-tools projects. A C++ resource adapter is linked to reone's actual resource library and exposes KEY, BIF, RIM, ERF, GFF and TLK inspection. Synthetic fixture tests exercise the readers, and a cross-tool test compares TLK text with xoreos-tools. The previous 0.2.0 hotfix passed Linux CI. Version 0.3.0 adds native KEY/BIF mounting, Override lookup, selected RIM/MOD module inspection, explicit resource extraction, synthetic cross-tool RIM tests, a Windows build workflow and a PowerShell runtime bootstrap. Linux CI for 0.3.0 passed, including cross-tool RIM extraction. Windows source staging failed because a reference project contains Windows-invalid paths. Version 0.4.0 restricts Windows staging to reone, adds TSL/MOD synthetic coverage, xoreos ERF extraction comparison, preview staging and session diagnostics. Linux 0.4.0 CI passed, including TSL/MOD and xoreos comparisons. Windows 0.4.0 failed at CMake configuration: Visual Studio changed VCPKG_ROOT after dependency installation. Version 0.4.1 uses an explicit independent dependency root, verifies Boost, adds a local Windows build script, a hashed runtime manifest and staged launcher tests for both games. Windows 0.4.1 successfully compiled and passed all three CTest tests, staged the native executables and passed synthetic installation/resource tests. Only the final launcher test failed due to a case-sensitive environment dictionary. Version 0.4.2 fixes that test, adds a native executable argument-rejection smoke test, incomplete-installation diagnostics and verified local ZIP packaging. New CI results are pending. A public binary ZIP is not yet offered: dependency redistribution and corresponding-source review remains open. Retail menu and campaign compatibility are not validated. Upstream code is staged locally at pinned revisions, not copied into the Git history.

### Build on Linux

Install the dependencies listed in the [CI workflow](.github/workflows/native-baseline.yml), then:

```sh
python3 tools/fetch_upstreams.py
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel 2
ctest --test-dir build/reone --output-on-failure
python3 tests/resource_fixtures.py --probe build/reone/bin/odyssey-resource --tlk2xml build/xoreos-tools/bin/tlk2xml
```

The resource inspector is intended for trusted local game data, not adversarial files. It reports entry counts and selected text, rather than a complete archive extraction or editing API.

### Upstream roles

| Upstream | Role |
| --- | --- |
| reone | Native C++ engine and linked resource readers |
| xoreos-tools | Separately built resource tools and TLK cross-check |
| xoreos | Reference for future resource and scripting integration |
| KotOR.js | Gameplay and UI reference |
| Northern Lights | Separate reference pending license review |

See [roadmap](docs/ROADMAP.md), [integration notes](docs/INTEGRATION.md), and [third-party notices](THIRD_PARTY_NOTICES.md).

New project code is GPL-3.0. Upstream code retains its licenses and original authorship. No original game data is distributed. A lawful game installation is required for gameplay validation. This is an unofficial project.

### Installation diagnostics

`odyssey-mount probe GAME_DIR` checks the native KEY/BIF index, dialog table and module discovery. `odyssey-mount extract GAME_DIR MODULE_OR_DASH RESREF EXT OUTPUT` extracts one resource without intentionally overwriting a file. The diagnostic lookup is a subset of the full reone runtime policy; no save-state mounting is implemented here.

Windows local preview build instructions: [docs/WINDOWS.md](docs/WINDOWS.md). No retail assets are required in CI or included in artifacts. See [retail validation](docs/RETAIL_VALIDATION.md) for the manual test checklist.
