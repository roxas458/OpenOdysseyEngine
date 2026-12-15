import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from zip_preview import REQUIRED, package

class ZipPreviewTest(unittest.TestCase):
    def test_package_and_integrity(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "preview"
            for name in REQUIRED:
                file = root / name
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_bytes(name.encode())
            manifest = []
            for file in sorted((root / "bin").iterdir()):
                manifest.append({"name": file.name, "bytes": file.stat().st_size,
                                 "sha256": hashlib.sha256(file.read_bytes()).hexdigest()})
            (root / "sources/runtime-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            (root / "retail-data.bif").write_bytes(b"not for packaging")
            output = Path(temp) / "preview.zip"
            package(root, output)
            with zipfile.ZipFile(output) as archive:
                self.assertEqual(set(archive.namelist()), REQUIRED)
            with self.assertRaises(ValueError):
                package(root, output)
            (root / "bin/engine.exe").write_bytes(b"corrupted")
            with self.assertRaises(ValueError):
                package(root, Path(temp) / "invalid.zip")

if __name__ == "__main__":
    unittest.main()
