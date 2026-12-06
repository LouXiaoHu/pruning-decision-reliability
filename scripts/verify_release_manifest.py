#!/usr/bin/env python3
"""Verify files listed in MANIFEST.csv and SHA256SUMS.txt for this release tree."""
from pathlib import Path
import csv
import hashlib
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "MANIFEST.csv"
SUMS = ROOT / "SHA256SUMS.txt"

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

errors = []
with MANIFEST.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
for row in rows:
    rel = row["relative_path"]
    path = ROOT / rel
    if not path.is_file():
        errors.append(f"Missing: {rel}")
        continue
    if path.stat().st_size != int(row["size_bytes"]):
        errors.append(f"Size mismatch: {rel}")
    if digest(path) != row["sha256"]:
        errors.append(f"SHA-256 mismatch: {rel}")

with SUMS.open(encoding="utf-8") as f:
    for line in f:
        line = line.rstrip("\n")
        if not line:
            continue
        expected, rel = line.split("  ", 1)
        path = ROOT / rel
        if not path.is_file():
            errors.append(f"Missing from SHA256SUMS: {rel}")
        elif digest(path) != expected:
            errors.append(f"SHA-256 mismatch in SHA256SUMS: {rel}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: verified {len(rows)} manifest entries and SHA256SUMS.")
