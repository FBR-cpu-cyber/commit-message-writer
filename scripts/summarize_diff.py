#!/usr/bin/env python3
"""Summarize a Git diff into change hints, file statuses, and line stats.

Usage:
    python summarize_diff.py --staged
    python summarize_diff.py --diff path/to/patch.diff
"""

import argparse
import re
import subprocess
import sys
from collections import Counter


def get_diff(staged: bool, path: str | None) -> str:
    if path:
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            return fh.read()
    cmd = ["git", "diff", "--cached"] if staged else ["git", "diff"]
    try:
        return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    except FileNotFoundError:
        sys.exit("git is not available on PATH")
    except subprocess.CalledProcessError as exc:
        sys.exit(f"git diff failed: {exc.stderr.strip()}")


def parse(diff: str) -> dict:
    files = []
    added = deleted = 0
    current = None
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            current = line[6:]
            files.append({"path": current, "status": "modified"})
        elif line.startswith("+++ /dev/null"):
            current = None
        elif line.startswith("--- a/"):
            pass
        elif line.startswith("+") and not line.startswith("+++") and current:
            added += 1
        elif line.startswith("-") and not line.startswith("---") and current:
            deleted += 1
        elif line.startswith("new file mode"):
            if files:
                files[-1]["status"] = "added"
        elif line.startswith("deleted file mode"):
            if files:
                files[-1]["status"] = "deleted"

    # De-duplicate file entries while keeping last status.
    seen = {}
    for f in files:
        seen[f["path"]] = f["status"]
    return {
        "files": seen,
        "added": added,
        "deleted": deleted,
    }


def hints(paths: list[str]) -> list[str]:
    result = []
    joined = " ".join(paths).lower()
    if any(p in joined for p in ("readme", "docs/", "doc/", ".md")):
        result.append("docs")
    if any(p in joined for p in ("test", "spec")):
        result.append("test")
    if any(p in joined for p in ("ci", ".github/workflows", "jenkins", "dockerfile")):
        result.append("ci")
    if any(p in joined for p in ("package.json", "requirements", "pyproject", "go.mod", "cargo.toml")):
        result.append("build / chore(deps)")
    return result or ["(inspect the diff hunks to classify)"]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--staged", action="store_true", help="summarize the staged diff")
    group.add_argument("--diff", metavar="PATH", help="summarize a patch file")
    args = ap.parse_args()

    diff = get_diff(args.staged, args.diff)
    if not diff.strip():
        print("No changes found.")
        return

    data = parse(diff)
    print("=== Change hints ===")
    for h in hints(list(data["files"])):
        print(f"  - {h}")
    print("\n=== Files ===")
    for path, status in data["files"].items():
        print(f"  [{status:8}] {path}")
    print("\n=== Line stats ===")
    print(f"  +{data['added']} added / -{data['deleted']} deleted")


if __name__ == "__main__":
    main()
