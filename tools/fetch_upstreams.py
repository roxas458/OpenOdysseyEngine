#!/usr/bin/env python3
"""Stage pinned upstream source checkouts for review, without changing project history."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".upstream"
ENV = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1", GIT_TERMINAL_PROMPT="0")

def git(path, *args):
    return subprocess.check_output(["git", "-C", str(path), *args], env=ENV, text=True).strip()

def main():
    manifest = json.loads((ROOT / "upstreams.lock.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", action="append", help="Stage only this named source; repeat as needed")
    args = parser.parse_args()
    known = {source["name"] for source in manifest["sources"]}
    selected = set(args.source or known)
    if selected - known:
        parser.error("Unknown sources: " + ", ".join(sorted(selected - known)))
    CACHE.mkdir(exist_ok=True)
    records = []
    for source in manifest["sources"]:
        if source["name"] not in selected:
            continue
        name, repo, revision = (source[k] for k in ("name", "repo", "revision"))
        if not re.fullmatch(r"[a-z0-9-]+", name) or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo) or not re.fullmatch(r"[0-9a-f]{40}", revision):
            raise ValueError("Invalid locked upstream entry")
        dest = CACHE / name
        url = "https://github.com/" + repo + ".git"
        if not dest.exists():
            dest.mkdir()
            git(dest, "init", "-q")
            git(dest, "remote", "add", "origin", url)
        if not (dest / ".git").is_dir() or git(dest, "remote", "get-url", "origin") != url:
            raise RuntimeError(f"Unexpected checkout: {dest}")
        if git(dest, "status", "--porcelain"):
            raise RuntimeError(f"Local modifications in {dest}; refusing to overwrite")
        git(dest, "fetch", "--depth=1", "--no-tags", "origin", revision)
        git(dest, "checkout", "--detach", revision)
        if git(dest, "rev-parse", "HEAD") != revision:
            raise RuntimeError("Revision mismatch")
        license_path = dest / source["licenseFile"]
        if not license_path.is_file():
            raise RuntimeError(f"Missing upstream license: {license_path}")
        tracked = git(dest, "ls-files", "-s").splitlines()
        records.append(dict(source, trackedFiles=len(tracked),
            gitlinks=sum(line.startswith("160000 ") for line in tracked),
            licenseSha256=hashlib.sha256(license_path.read_bytes()).hexdigest(),
            reviewStatus="Pending file-level license and asset review"))
        print(f"{name}: {revision} ({len(tracked)} tracked entries)", flush=True)
    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    (out / "upstream-inventory.json").write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as error:
        sys.exit(f"Upstream staging failed: {error}")
