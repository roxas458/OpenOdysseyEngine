# Integration roadmap

## 0.1.0 — Source foundation
Pinned upstream revisions, reproducible staging, source inventories, root-license review and native baseline CI. Baseline workflow completed successfully.

## 0.2.0 — Resource integration (development)
CMake superbuild for reone and xoreos-tools, linked C++ resource adapter, six synthetic format fixtures and TLK cross-tool test. The 0.2.0 hotfix passed Linux CI.

## 0.3.0 — Resource mounting and gameplay bootstrap
- Resolve KEY/BIF pairs, archive priority and override directories through native resource containers.
- Add extraction and lookup regression tests, compare archive entries with xoreos tooling.
- Validate a lawful KOTOR installation and native menu/module loading.
- Diagnose mismatches before making changes to runtime gameplay.

Linux 0.3.0 integration CI passed; Windows failed at source staging before compilation.

## 0.4.0 — Retail runtime validation (development)
- Validate menu startup, graphical/audio initialization and module entry on a lawful local game installation.
- Windows-only source selection, local preview staging and diagnostic capture; verify Windows CI.
- Synthetic TSL/MOD tests and additional xoreos-tools extraction comparison.
- Full runtime policy and dependency redistribution review remain open.

## 0.4.1 — First playable build (development)
- Linux 0.4.0 passed; Windows 0.4.0 failed before compilation because the dependency root changed.
- Fix the Windows toolchain root and validate packaged diagnostics for both synthetic installations.
- Confirm real retail menu, character creation, first area, controls, animation, graphics and sound before claiming playable status.
- Publish binaries only after successful Windows testing and license/source review.

## 0.4.2 — Windows runtime validation (development)
- Windows 0.4.1 compiled successfully, passed 3/3 CTest tests and staged a preview; final launcher test failed on SystemRoot casing. Linux CI passed.
- Fix launcher test, verify native executable argument handling, reject incomplete installation, generate and verify local Windows ZIP.
- Real menu, character creation, Endar Spire, audio and graphical gameplay remain untested; no retail game data is available in CI.
- Public binary redistribution remains pending dependency license and corresponding-source review.

## Later milestones
Dialogue, scripting, quests, rendering, animation and desktop/mobile validation. Preserve attribution and review individual modules before incorporation. No complete gameplay or mobile support is claimed.
