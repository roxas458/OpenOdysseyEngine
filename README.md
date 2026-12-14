# OpenOdysseyEngine

**Independent open-source Odyssey engine integration for Star Wars: Knights of the Old Republic I & II.**

[![Native baseline](https://github.com/roxas458/OpenOdysseyEngine/actions/workflows/native-baseline.yml/badge.svg)](https://github.com/roxas458/OpenOdysseyEngine/actions/workflows/native-baseline.yml)

## Status — 0.1.0 development foundation

The project pins five upstream source trees and provides automated source staging, inventory and native reone build validation. Source trees are fetched into an ignored working directory, not vendored into this repository yet. A unified playable runtime has not been implemented or validated.

| Upstream | Intended role |
| --- | --- |
| reone | Native C++ engine baseline |
| xoreos | Resource formats and scripting reference |
| xoreos-tools | Resource tooling |
| KotOR.js | Gameplay and UI reference |
| Northern Lights | Separate reference pending license review |

## Development

```sh
python3 tools/fetch_upstreams.py
```

This stages exact revisions from [upstreams.lock.json](upstreams.lock.json) and generates a source inventory in `out/`. The GitHub Actions workflow also stages sources and attempts to compile and test the pinned reone baseline on Linux. No upstream Git history is imported.

See [the roadmap](docs/ROADMAP.md) and [third-party notices](THIRD_PARTY_NOTICES.md) for integration scope, source attribution and licensing. Original game data is not provided. A lawful game installation is required for future compatibility testing.

## License

New project code is GPL-3.0. Upstream code retains its applicable licenses and original authorship; individual modules and bundled dependencies require review before incorporation. This project is unofficial and not affiliated with the original game developers or publishers.
