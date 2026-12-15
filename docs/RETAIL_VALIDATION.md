# Retail runtime validation — 0.4.2 development

CI uses synthetic assets only. It cannot certify rendering, audio or gameplay from a commercial installation. Use an owned, preferably unmodded installation of KOTOR I or II and test each separately.

1. Run Start-Odyssey.ps1 with -ProbeOnly. Confirm the game identity, dialog table and module list.
2. Run without -ProbeOnly. Record whether the actual menu displays and responds; verify menu music and sound effects.
3. Start a new game through the normal menu and complete character creation. Record whether the transition into the campaign succeeds. For KOTOR I, confirm that the opening sequence reaches Endar Spire (not merely the character creation screen). For KOTOR II, record the initial area separately. Confirm the initial area renders and movement, models, textures, animations, dialogue and audio work.
4. Close the engine normally. Check the per-session report.json, probe logs, runtime stdout/stderr and engine.log, if produced. A zero exit code alone is not evidence that the menu or first area worked.
5. Record each observation as pass, fail or not tested. If an issue occurs, retain the first error and reproduction steps. Review logs for personal paths or other private data before sharing. Do not upload retail game assets.

The launcher does not automatically mark visual or audio checks as passed. The native engine remains the pinned reone runtime. xoreos-tools is a separate comparison implementation, not a second gameplay engine inside reone.
