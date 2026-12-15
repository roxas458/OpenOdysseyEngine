"""Synthetic installation, archive precedence and independent RIM extraction."""
import argparse
from pathlib import Path
import subprocess
import tempfile
from resource_fixtures import fixtures

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mount", type=Path, required=True)
    parser.add_argument("--unrim", type=Path)
    parser.add_argument("--unerf", type=Path)
    args = parser.parse_args()
    exe = str(args.mount.resolve())
    data = {k: v[0] for k, v in fixtures().items()}
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        for directory in ("data", "modules", "streamwaves", "override"):
            (root / directory).mkdir()
        (root / "chitin.key").write_bytes(data["key"])
        (root / "data/test.bif").write_bytes(data["bif"])
        (root / "dialog.tlk").write_bytes(data["tlk"])
        (root / "modules/demo.rim").write_bytes(data["rim"][:-4] + b"room")
        output = subprocess.check_output([exe, "probe", str(root)], text=True)
        for expected in ("KOTOR", "dialog=ok", "module=demo"):
            if expected not in output.splitlines():
                raise RuntimeError(f"Probe missing {expected!r}: {output}")
        def extract(module, expected, source):
            target = root / "output.txt"
            cmd = [exe, "extract", str(root), module, "sample", "txt", str(target)]
            output = subprocess.check_output(cmd, text=True).strip()
            if target.read_bytes() != expected or output != f"{source} {len(expected)}":
                raise RuntimeError(f"Wrong extraction: {output}")
            if subprocess.run(cmd).returncode == 0:
                raise RuntimeError("Overwrite accepted")
            target.unlink()
        extract("-", b"test", "keybif")
        extract("demo", b"room", "demo.rim")
        (root / "override/sample.txt").write_bytes(b"override")
        extract("demo", b"override", "override")
        if subprocess.run([exe, "extract", str(root), "absent", "sample", "txt", str(root / "bad")]).returncode == 0:
            raise RuntimeError("Missing module accepted")
        if args.unrim:
            compare = root / "compare"
            compare.mkdir()
            subprocess.run([str(args.unrim.resolve()), "e", str(root / "modules/demo.rim")], cwd=compare, check=True)
            if (compare / "sample.txt").read_bytes() != b"room":
                raise RuntimeError("xoreos RIM payload mismatch")
        # Re-probe the same synthetic layout as TSL, and exercise a MOD archive.
        (root / "streamwaves").rmdir()
        (root / "streamvoice").mkdir()
        (root / "override/sample.txt").unlink()
        (root / "modules/second.mod").write_bytes(b"MOD " + data["erf"][4:-4] + b"mod!")
        result = subprocess.check_output([exe, "probe", str(root)], text=True).splitlines()
        if "TSL" not in result or "module=second" not in result:
            raise RuntimeError(f"TSL probe failed: {result}")
        extract("second", b"mod!", "second.mod")
        if args.unerf:
            compare = root / "erf-compare"
            compare.mkdir()
            subprocess.run([str(args.unerf.resolve()), "e", str(root / "modules/second.mod")], cwd=compare, check=True)
            if (compare / "sample.txt").read_bytes() != b"mod!":
                raise RuntimeError("xoreos ERF/MOD payload mismatch")
        print("KOTOR and TSL synthetic probes, mounting, extraction and optional cross-tool checks passed")

if __name__ == "__main__":
    main()
