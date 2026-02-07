#!/usr/bin/env python3
"""Sync bundled docs snapshot from a source shadcn_flutter docs root."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

REQUIRED_MARKERS = [
    "docs/lib/pages/docs/components",
    ".guides/docs/classes",
    ".guides/docs/examples",
]


def is_docs_root(path: Path) -> bool:
    return all((path / marker).exists() for marker in REQUIRED_MARKERS)


def copy_tree(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync bundled docs snapshot")
    parser.add_argument("--source-docs-root", required=True, help="Source shadcn docs root")
    args = parser.parse_args()

    source = Path(args.source_docs_root).expanduser().resolve()
    if not source.exists() or not source.is_dir() or not is_docs_root(source):
        raise SystemExit(f"Invalid docs root: {source}")

    skill_root = Path(__file__).resolve().parent.parent
    snapshot_root = skill_root / "assets" / "docs_snapshot"

    snapshot_root.mkdir(parents=True, exist_ok=True)

    copy_tree(source / ".guides", snapshot_root / ".guides")
    copy_tree(source / "docs" / "lib", snapshot_root / "docs" / "lib")

    (snapshot_root / "docs" / "public").mkdir(parents=True, exist_ok=True)
    llms_src = source / "docs" / "public" / "llms-full.txt"
    if not llms_src.exists():
        raise SystemExit(f"Missing llms-full.txt: {llms_src}")
    shutil.copy2(llms_src, snapshot_root / "docs" / "public" / "llms-full.txt")

    print(f"Synced bundled snapshot at: {snapshot_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
