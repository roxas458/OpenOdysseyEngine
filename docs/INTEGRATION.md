# Native integration

The top-level CMake project uses ExternalProject to preserve upstream build systems and avoid mixing incompatible global CMake variables. The reone project hook attaches the new resource library to the upstream native build after its targets are defined. No upstream files are rewritten. The independent xoreos-tools build supplies an external comparison implementation; it is not linked into the game runtime.

The new adapter calls the pinned reone KeyReader, BifReader, RimReader, ErfReader, GffReader and TlkReader. It exposes counts and selected text through a C++ interface and the odyssey-resource CLI. KEY/BIF mounting, resource extraction, archive priority, full GFF trees and script execution are outside this version's adapter interface.

Synthetic fixtures contain one entry per archive, one GFF string and one TLK string. The cross-tool test compares the TLK text using the separate xoreos-tools tlk2xml executable. These tests are not a substitute for testing original game resources or malformed-input hardening.

The pinned source revisions and original credit are in upstreams.lock.json and THIRD_PARTY_NOTICES.md. xoreos runtime, KotOR.js and Northern Lights remain references, not integrated components. Do not copy proprietary game assets. Build and test outcomes are reported by CI, not assumed.
