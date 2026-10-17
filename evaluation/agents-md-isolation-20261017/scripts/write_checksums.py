#!/usr/bin/env python3
"""Write or verify a deterministic SHA-256 manifest for this evidence packet."""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import subprocess


MANIFEST_NAME = "SHA256SUMS.txt"


def manifest_bytes(root: Path) -> bytes:
    rows = []
    for path in sorted(root.rglob("*"), key=lambda item: item.relative_to(root).as_posix()):
        if not path.is_file() or path.name == MANIFEST_NAME:
            continue
        relative = path.relative_to(root).as_posix()
        content = path.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        digest = hashlib.sha256(content).hexdigest()
        rows.append(f"{digest}  {relative}")
    return ("\n".join(rows) + "\n").encode("ascii")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true", help="verify existing manifest")
    parser.add_argument("--verify-index", action="store_true", help="verify staged Git blob bytes")
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()

    manifest = args.root / MANIFEST_NAME
    expected = manifest_bytes(args.root)
    if args.verify:
        if not manifest.exists() or manifest.read_bytes() != expected:
            print("FAIL: checksum manifest missing or mismatched")
            return 1
        print(f"PASS: verified {expected.count(bytes([10]))} evidence-file hashes")
        return 0

    if args.verify_index:
        if not manifest.exists():
            print("FAIL: checksum manifest missing")
            return 1
        rows = manifest.read_text(encoding="ascii").splitlines()
        repo_root = args.root.resolve().parent.parent
        packet_prefix = args.root.resolve().relative_to(repo_root).as_posix()
        for row in rows:
            expected_hash, relative = row.split("  ", 1)
            git_path = f"{packet_prefix}/{relative}"
            blob = subprocess.check_output(
                ["git", "show", f":{git_path}"], cwd=repo_root
            )
            if hashlib.sha256(blob).hexdigest() != expected_hash:
                print(f"FAIL: staged blob mismatch: {relative}")
                return 1
        print(f"PASS: verified {len(rows)} staged Git blob hashes")
        return 0

    manifest.write_bytes(expected)
    print(f"Wrote {manifest} ({expected.count(bytes([10]))} evidence-file hashes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
