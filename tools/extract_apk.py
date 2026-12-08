#!/usr/bin/env python3
"""Extract all entries from an APK (APK files are ZIP archives)."""
import argparse
import zipfile
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("apk", help="Input APK file")
parser.add_argument("output", help="Output directory")
args = parser.parse_args()

root = Path(args.output).resolve()
root.mkdir(parents=True, exist_ok=True)
count = 0

with zipfile.ZipFile(args.apk) as apk:
    for entry in apk.infolist():
        destination = (root / entry.filename).resolve()
        if destination != root and root not in destination.parents:
            raise SystemExit(f"Refusing unsafe archive path: {entry.filename}")
        if entry.is_dir():
            destination.mkdir(parents=True, exist_ok=True)
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(apk.read(entry))
        count += 1

print(f"Extracted {count} entries to {root}")
