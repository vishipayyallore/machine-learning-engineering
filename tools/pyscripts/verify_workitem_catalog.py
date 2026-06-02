r"""Audit Work-Item ID consistency across canonical spec, disk WI files, and tracker.

Three sources of truth must agree:

1. **Canonical spec** — ``docs/requirements/04-work-items.md``: every ``### WI-NNN``
   heading is a canonical work-item ID.
2. **Disk WI files** — ``.github/workitems/WI-*.md``: one Markdown file per WI.
3. **Tracker** — ``.github/workitems/work-items-tracker.md``: status grid that
   should reference every WI.

This script compares the three sets and prints any drift. Exit code is 0 when
all three sets agree, 1 otherwise.

Usage:
    .\.venv\Scripts\python.exe tools\pyscripts\verify_workitem_catalog.py

Designed to run from the repository root. Pure stdlib (no extra dependencies).
"""

from __future__ import annotations

import io
import re
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

EXIT_OK = 0
EXIT_FAIL = 1

CANONICAL_PATH = Path("docs/requirements/04-work-items.md")
DISK_DIR = Path(".github/workitems")
TRACKER_PATH = Path(".github/workitems/work-items-tracker.md")

CANONICAL_RE = re.compile(r"^###\s+WI-(\d+[A-Z]?)\b", re.MULTILINE)
DISK_RE = re.compile(r"^WI-(\d+[A-Z]?)-.+\.md$")
TRACKER_RE = re.compile(r"\bWI-(\d+[A-Z]?)\b")


def parse_canonical() -> set[str]:
    if not CANONICAL_PATH.exists():
        print(f"[FAIL] Canonical spec missing: {CANONICAL_PATH}")
        return set()
    text = CANONICAL_PATH.read_text(encoding="utf-8")
    return set(CANONICAL_RE.findall(text))


def parse_disk() -> set[str]:
    if not DISK_DIR.exists():
        print(f"[FAIL] Disk directory missing: {DISK_DIR}")
        return set()
    ids: set[str] = set()
    for p in DISK_DIR.glob("WI-*.md"):
        m = DISK_RE.match(p.name)
        if m:
            ids.add(m.group(1))
    return ids


def parse_tracker() -> set[str]:
    if not TRACKER_PATH.exists():
        print(f"[FAIL] Tracker missing: {TRACKER_PATH}")
        return set()
    text = TRACKER_PATH.read_text(encoding="utf-8")
    return set(TRACKER_RE.findall(text))


def sort_ids(ids: set[str]) -> list[str]:
    def key(wi: str) -> tuple[int, str]:
        m = re.match(r"(\d+)([A-Z]?)", wi)
        return (int(m.group(1)), m.group(2)) if m else (10**9, wi)

    return sorted(ids, key=key)


def print_set(label: str, ids: set[str]) -> None:
    items = sort_ids(ids)
    print(f"  {label}: {len(items)} -> {', '.join(f'WI-{i}' for i in items) if items else '(none)'}")


def main() -> int:
    canonical = parse_canonical()
    disk = parse_disk()
    tracker = parse_tracker()

    print("=== Work-Item catalog audit ===")
    print(f"Canonical spec: {CANONICAL_PATH}  ({len(canonical)} IDs)")
    print(f"Disk WI files:  {DISK_DIR}        ({len(disk)} IDs)")
    print(f"Tracker:        {TRACKER_PATH}    ({len(tracker)} IDs)")
    print()

    print("--- Drift: canonical vs disk ---")
    canonical_only = canonical - disk
    disk_only = disk - canonical
    print_set("canonical-only (missing on disk)", canonical_only)
    print_set("disk-only (missing in spec)", disk_only)

    print("\n--- Drift: canonical vs tracker ---")
    canonical_not_in_tracker = canonical - tracker
    tracker_not_canonical = tracker - canonical
    print_set("canonical-only (missing in tracker)", canonical_not_in_tracker)
    print_set("tracker-only (missing in spec)", tracker_not_canonical)

    print("\n--- Drift: disk vs tracker ---")
    disk_not_in_tracker = disk - tracker
    tracker_not_disk = tracker - disk
    print_set("disk-only (missing in tracker)", disk_not_in_tracker)
    print_set("tracker-only (no disk file)", tracker_not_disk)

    all_drift = (
        canonical_only | disk_only | canonical_not_in_tracker | tracker_not_canonical | disk_not_in_tracker | tracker_not_disk
    )

    print()
    if not all_drift:
        print(f"=== SUMMARY: all three sets agree on {len(canonical)} WI IDs ===")
        return EXIT_OK
    print(f"=== SUMMARY: drift detected ({len(all_drift)} IDs out of sync) ===")
    return EXIT_FAIL


if __name__ == "__main__":
    sys.exit(main())
