# OpenOdysseyEngine

**Independent open-source Odyssey engine integration for Star Wars: Knights of the Old Republic I & II.**

[![Native integration](https://github.com/roxas458/OpenOdysseyEngine/actions/workflows/native-baseline.yml/badge.svg)](https://github.com/roxas458/OpenOdysseyEngine/actions/workflows/native-baseline.yml)

## 0.2.0 — Unified Native Runtime & Resource Integration (development)

The CMake superbuild compiles the pinned native reone runtime and independent xoreos-tools projects. A C++ resource adapter is linked to reone's actual resource library and exposes KEY, BIF, RIM, ERF, GFF and TLK inspection. Synthetic fixture tests exercise the readers, and a cross-tool test compares TLK text with xoreos-tools. Retail campaign compatibility is not validated. Upstream code is staged locally at pinned revisions, not copied into the Git history.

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
