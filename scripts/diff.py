#!/usr/bin/env python3
"""Compare two versions of every taxonomy.csv and print a Markdown report.

Standard library only. Usage:

    python scripts/diff.py                          # git ref HEAD vs the working tree
    python scripts/diff.py --base v1.0.0            # another git ref vs the working tree
    python scripts/diff.py --old-dir A --new-dir B  # two folders on disk
    python scripts/diff.py --max-items 50 --fail-on-change

Every folder holding a taxonomy.csv is found on its own (recursive search,
.git ignored). For each one the report lists added, removed and renamed ids
(a rename is a change in name_en, name_pt_br or name_es) with the row counts.
Exit code is 0, unless --fail-on-change is given and something changed (1).
"""
from __future__ import annotations

import argparse
import csv
import io
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = "taxonomy.csv"
NAMES = ("name_en", "name_pt_br", "name_es")
SKIP_DIRS = {".git", ".cache", "node_modules", "__pycache__"}


def parse(text: str) -> dict[str, dict]:
    """Rows keyed by id. A CSV without an id column yields an empty dict."""
    reader = csv.DictReader(io.StringIO(text.lstrip("\ufeff")))
    if not reader.fieldnames or "id" not in reader.fieldnames:
        return {}
    rows: dict[str, dict] = {}
    for r in reader:
        key = (r.get("id") or "").strip()
        if key:
            rows[key] = r
    return rows


def find_in_dir(base: Path) -> dict[str, str]:
    """Relative folder (posix) -> CSV text, for every taxonomy.csv under base."""
    out: dict[str, str] = {}
    for p in sorted(base.rglob(FILE)):
        rel = p.relative_to(base)
        if any(part in SKIP_DIRS for part in rel.parts[:-1]):
            continue
        out[rel.parent.as_posix()] = p.read_text(encoding="utf-8")
    return out


def git(*args: str) -> str:
    res = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True)
    return res.stdout.decode("utf-8")


def find_in_git(ref: str) -> dict[str, str]:
    out: dict[str, str] = {}
    listing = git("ls-tree", "-r", "--name-only", "-z", ref).split("\0")
    for name in sorted(n for n in listing if n == FILE or n.endswith("/" + FILE)):
        parts = name.split("/")
        if any(part in SKIP_DIRS for part in parts[:-1]):
            continue
        folder = "/".join(parts[:-1]) or "."
        out[folder] = git("show", f"{ref}:{name}")
    return out


def label(row: dict) -> str:
    name = row.get("path_en") or row.get("name_en") or ""
    return name.replace("|", "\\|").replace("\n", " ")


def limited(items: list[str], max_items: int) -> list[str]:
    if max_items <= 0 or len(items) <= max_items:
        return items
    return items[:max_items] + [f"- and {len(items) - max_items} more"]


def compare(old: dict[str, dict], new: dict[str, dict]) -> tuple[list, list, list]:
    added = [k for k in new if k not in old]
    removed = [k for k in old if k not in new]
    renamed = []
    for k in new:
        if k in old:
            changes = [(c, old[k].get(c, ""), new[k].get(c, ""))
                       for c in NAMES if old[k].get(c, "") != new[k].get(c, "")]
            if changes:
                renamed.append((k, changes))
    return added, removed, renamed


def esc(text: str) -> str:
    return text.replace("`", "'").replace("\n", " ")


def report(old_files: dict[str, str], new_files: dict[str, str], max_items: int, title: str) -> tuple[str, bool]:
    lines = [f"# Taxonomy diff ({title})", ""]
    changed = False
    summary = ["| Taxonomy | Old rows | New rows | Added | Removed | Renamed |",
               "|---|---:|---:|---:|---:|---:|"]
    details: list[str] = []
    for folder in sorted(set(old_files) | set(new_files)):
        old = parse(old_files.get(folder, ""))
        new = parse(new_files.get(folder, ""))
        added, removed, renamed = compare(old, new)
        status = ""
        if folder not in old_files:
            status = " (new)"
        elif folder not in new_files:
            status = " (deleted)"
        if not (added or removed or renamed or status):
            continue
        changed = True
        summary.append(f"| `{folder}`{status} | {len(old)} | {len(new)} | {len(added)} | {len(removed)} | {len(renamed)} |")
        details += ["", f"## {folder}{status}", ""]
        if added:
            details += [f"### Added ({len(added)})", ""]
            details += limited([f"- `{esc(k)}` {label(new[k])}" for k in added], max_items) + [""]
        if removed:
            details += [f"### Removed ({len(removed)})", ""]
            details += limited([f"- `{esc(k)}` {label(old[k])}" for k in removed], max_items) + [""]
        if renamed:
            details += [f"### Renamed ({len(renamed)})", ""]
            items = []
            for k, changes in renamed:
                parts = "; ".join(f"{c}: \"{esc(a)}\" to \"{esc(b)}\"" for c, a, b in changes)
                items.append(f"- `{esc(k)}` {parts}")
            details += limited(items, max_items) + [""]
    if not changed:
        lines.append("No changes in any taxonomy.csv.")
        return "\n".join(lines) + "\n", False
    lines += summary + details
    return "\n".join(lines).rstrip() + "\n", True


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default="HEAD", help="git ref for the old version (default: HEAD)")
    ap.add_argument("--old-dir", type=Path, help="folder with the old version (instead of --base)")
    ap.add_argument("--new-dir", type=Path, help="folder with the new version (default: the working tree)")
    ap.add_argument("--max-items", type=int, default=20, help="items shown per list (default: 20, 0 = all)")
    ap.add_argument("--fail-on-change", action="store_true", help="exit with code 1 when something changed")
    args = ap.parse_args()

    if args.old_dir is not None:
        old_files = find_in_dir(args.old_dir)
        old_name = args.old_dir.as_posix()
    else:
        try:
            old_files = find_in_git(args.base)
        except (subprocess.CalledProcessError, FileNotFoundError) as exc:
            print(f"error: cannot read git ref {args.base!r}: {exc}", file=sys.stderr)
            return 2
        old_name = args.base
    new_dir = args.new_dir if args.new_dir is not None else ROOT
    new_files = find_in_dir(new_dir)
    new_name = args.new_dir.as_posix() if args.new_dir is not None else "working tree"

    text, changed = report(old_files, new_files, args.max_items, f"{old_name} vs {new_name}")
    out = getattr(sys.stdout, "buffer", None)
    if out is not None:
        out.write(text.encode("utf-8"))
        out.flush()
    else:
        sys.stdout.write(text)
    return 1 if (changed and args.fail_on_change) else 0


if __name__ == "__main__":
    sys.exit(main())
