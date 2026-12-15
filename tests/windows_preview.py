"""Check a staged Windows preview and its launcher with a synthetic KOTOR layout."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
from resource_fixtures import fixtures

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", type=Path, required=True)
    args = parser.parse_args()
    preview = args.preview.resolve()
    # Do not let the diagnostic pass only because vcpkg DLLs happen to be on PATH.
    env = dict(os.environ)
    windows = Path(env["SystemRoot"])
    env["PATH"] = os.pathsep.join(map(str, (windows / "System32", windows, windows / "System32" / "WindowsPowerShell" / "v1.0")))
    manifest = json.loads((preview / "sources/runtime-manifest.json").read_text(encoding="utf-8-sig"))
    for entry in manifest:
        binary = preview / "bin" / entry["name"]
        if binary.stat().st_size != entry["bytes"] or hashlib.sha256(binary.read_bytes()).hexdigest().lower() != entry["sha256"].lower():
            raise RuntimeError("Manifest mismatch: " + entry["name"])
    data = {key: pair[0] for key, pair in fixtures().items()}
    report = {"manifest": "pass", "games": {}, "retailMenu": "not_tested", "firstArea": "not_tested"}
    with tempfile.TemporaryDirectory(prefix="odyssey test ") as temp:
        temp = Path(temp)
        for game, voice in (("KOTOR", "streamwaves"), ("TSL", "streamvoice")):
            root = temp / (game + " installation")
            root.mkdir()
            for directory in ("data", "modules", voice):
                (root / directory).mkdir()
            (root / "chitin.key").write_bytes(data["key"])
            (root / "data/test.bif").write_bytes(data["bif"])
            (root / "dialog.tlk").write_bytes(data["tlk"])
            (root / "modules/demo.rim").write_bytes(data["rim"])
            logs = temp / (game + " logs")
            command = [str(windows / "System32/WindowsPowerShell/v1.0/powershell.exe"), "-NoProfile", "-File", str(preview / "Start-Odyssey.ps1"), "-GamePath", str(root), "-LogRoot", str(logs), "-ProbeOnly"]
            subprocess.run(command, cwd=preview, env=env, check=True, timeout=120)
            session, = logs.glob("session-*")
            result = json.loads((session / "report.json").read_text(encoding="utf-8-sig"))
            stdout = (session / "probe.stdout.log").read_text(encoding="utf-8-sig")
            if result["probeExit"] != 0 or result["runtimeExit"] is not None or game not in stdout.splitlines() or "module=demo" not in stdout.splitlines():
                raise RuntimeError("Unexpected launcher result for " + game)
            report["games"][game] = "synthetic_probe_pass"
    path = Path("out/windows-preview-validation.json")
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("Staged Windows launcher probes passed; commercial gameplay not tested.")

if __name__ == "__main__":
    main()
