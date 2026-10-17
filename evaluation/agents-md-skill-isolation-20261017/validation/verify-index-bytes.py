"""Check evidence SHA-256 values against working files and a Git tree/index."""

from __future__ import annotations

import argparse
import hashlib
import pathlib
import subprocess
import sys


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--revision",
        default="index",
        help="Git content source: staged index (default) or a commit such as HEAD",
    )
    args = parser.parse_args()

    repo = pathlib.Path(__file__).resolve().parents[3]
    evidence = repo / "evaluation" / "agents-md-skill-isolation-20261017"
    manifest = evidence / "SHA256SUMS.txt"
    failures: list[str] = []
    count = 0

    for line in manifest.read_text(encoding="utf-8").splitlines():
        expected, relative = line.split("  ", 1)
        path = (evidence / pathlib.PurePosixPath(relative)).resolve()
        if not path.is_relative_to(evidence.resolve()):
            failures.append(f"path escapes evidence root: {relative}")
            continue
        count += 1
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != expected:
            failures.append(f"working file hash mismatch: {relative}")

        repo_path = path.relative_to(repo).as_posix()
        object_spec = f":{repo_path}" if args.revision == "index" else f"{args.revision}:{repo_path}"
        result = subprocess.run(
            ["git", "cat-file", "blob", object_spec],
            cwd=repo,
            capture_output=True,
            check=False,
        )
        if result.returncode:
            failures.append(f"Git object unavailable: {relative}")
            continue
        git_hash = hashlib.sha256(result.stdout).hexdigest()
        if git_hash != expected:
            failures.append(f"Git byte hash mismatch: {relative}")

    if failures:
        print("FAIL: " + "; ".join(failures))
        return 1
    print(
        f"PASS: {count} SHA-256 entries match working files and Git {args.revision} bytes"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
