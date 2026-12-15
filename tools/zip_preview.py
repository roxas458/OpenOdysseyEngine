"""Create and verify a local Windows preview ZIP. No automatic redistribution."""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile
import zipfile

REQUIRED = {"bin/engine.exe", "bin/odyssey-mount.exe", "bin/odyssey-resource.exe",
            "bin/shaderpack.erf", "Start-Odyssey.ps1", "LICENSE",
            "THIRD_PARTY_NOTICES.md", "licenses/reone-COPYING",
            "sources/OpenOdysseyEngine.zip", "sources/reone.zip",
            "sources/runtime-manifest.json", "sources/vcpkg-packages.txt",
            "sources/vcpkg-revision.txt"}
ALLOWED_ROOT = {"Start-Odyssey.ps1", "README.md", "LICENSE",
                "THIRD_PARTY_NOTICES.md", "upstreams.lock.json",
                "RETAIL_VALIDATION.md"}
def package(preview, destination):
    root = preview.resolve()
    target = destination.resolve()
    if not root.is_dir() or target.exists() or root in target.parents:
        raise ValueError("Invalid source or destination; refusing overwrite or nested archive")
    selected = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError("Symlink in preview: " + str(path))
        if not path.is_file():
            continue
        name = path.relative_to(root).as_posix()
        if name in ALLOWED_ROOT or name.startswith(("licenses/", "sources/")) or (
            path.parent == root / "bin" and path.suffix.lower() in {".exe", ".dll", ".erf"}):
            selected[name] = path
    if REQUIRED - selected.keys():
        raise ValueError("Missing preview files: " + ", ".join(sorted(REQUIRED - selected.keys())))
    manifest = json.loads(selected["sources/runtime-manifest.json"].read_text(encoding="utf-8-sig"))
    binaries = {"bin/" + entry["name"]: entry for entry in manifest}
    if set(binaries) != {name for name in selected if name.startswith("bin/")}:
        raise ValueError("Runtime manifest does not match packaged binaries")
    for name, entry in binaries.items():
        path = selected[name]
        if path.stat().st_size != entry["bytes"] or hashlib.sha256(path.read_bytes()).hexdigest().lower() != entry["sha256"].lower():
            raise ValueError("Runtime integrity mismatch: " + name)
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        staging = Path(temp) / "preview.zip"
        with zipfile.ZipFile(staging, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
            for name, path in selected.items():
                archive.write(path, name)
        with zipfile.ZipFile(staging) as archive:
            if archive.testzip() is not None or set(archive.namelist()) != set(selected):
                raise RuntimeError("ZIP verification failed")
        # Use exclusive creation so an existing archive is never overwritten.
        with target.open("xb") as output, staging.open("rb") as source:
            import shutil
            shutil.copyfileobj(source, output)
    return target

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(package(args.preview, args.output))

if __name__ == "__main__":
    main()
