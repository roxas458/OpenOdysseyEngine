"""Synthetic fixtures, no retail game data. Cross-check TLK with xoreos-tools."""
import argparse
from pathlib import Path
import struct
import subprocess
import tempfile
import xml.etree.ElementTree as ET

def u32(*args):
    return struct.pack("<" + "I" * len(args), *args)

def fixtures():
    label = b"Name".ljust(16, b"\0")
    text = b"Odyssey fixture"
    string = u32(len(text)) + text
    gff = (b"GFF V3.2" + u32(56,1,68,1,80,1,96,len(string),96+len(string),0,96+len(string),0)
           + u32(0,0,1) + u32(10,0,0) + label + string)
    tlk = b"TLK V3.0" + u32(0,1,60) + u32(1) + bytes(16) + u32(0,0,0,len(text),0) + text
    key = b"KEY V1  " + u32(0,0,64,64) + bytes(40)
    bif = b"BIFFV1  " + u32(0,0,20)
    rim = b"RIM V1.0" + u32(0,0,120) + bytes(100)
    erf = b"ERF V1.0" + u32(0,0,0,160,160,160) + bytes(128)
    return {"key": (key, "0 0"), "bif": (bif, "0 0"), "rim": (rim, "0 0"),
            "erf": (erf, "0 0"), "gff": (gff, "1 0\nOdyssey fixture"),
            "tlk": (tlk, "1 0\nOdyssey fixture")}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--probe", required=True, type=Path)
    parser.add_argument("--tlk2xml", type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        for fmt, (data, expected) in fixtures().items():
            path = root / ("fixture." + fmt)
            path.write_bytes(data)
            output = subprocess.check_output([str(args.probe.resolve()), fmt, str(path)], text=True).strip()
            if output != expected:
                raise RuntimeError(f"{fmt}: expected {expected!r}, got {output!r}")
            print(f"{fmt}: PASS")
        invalid = root / "invalid"
        invalid.write_bytes(b"bad")
        if subprocess.run([str(args.probe.resolve()), "key", str(invalid)]).returncode == 0:
            raise RuntimeError("Truncated input accepted")
        if args.tlk2xml:
            output = root / "fixture.xml"
            subprocess.run([str(args.tlk2xml.resolve()), "--cp1252", str(root / "fixture.tlk"), str(output)], check=True)
            tree = ET.parse(output)
            if "Odyssey fixture" not in "".join(tree.getroot().itertext()):
                raise RuntimeError("xoreos-tools TLK text mismatch")
            print("Cross-engine TLK: PASS")

if __name__ == "__main__":
    main()
