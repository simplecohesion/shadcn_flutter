#!/usr/bin/env python3
"""Resolve the bundled shadcn_flutter docs root for portable skills."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

REQUIRED_MARKERS = [
    "docs/lib/pages/docs/components",
    ".guides/docs/classes",
    ".guides/docs/examples",
]


def is_docs_root(path: Path) -> bool:
    return all((path / marker).exists() for marker in REQUIRED_MARKERS)


def normalize_candidate(path: Path) -> Path | None:
    path = path.expanduser().resolve()
    if is_docs_root(path):
        return path
    for parent in [path, *path.parents]:
        if is_docs_root(parent):
            return parent
    return None


def bundled_snapshot_root() -> Path | None:
    script_dir = Path(__file__).resolve().parent
    bundled = script_dir.parent / "assets" / "docs_snapshot"
    resolved = normalize_candidate(bundled)
    if resolved:
        return resolved
    return None


def resolve_docs_root() -> tuple[Path | None, str | None]:
    resolved = bundled_snapshot_root()
    if resolved:
        return resolved, "bundled_snapshot"
    return None, None


def main() -> int:
    parser = argparse.ArgumentParser(description="Resolve shadcn_flutter docs root")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    docs_root, source = resolve_docs_root()

    if docs_root is None:
        msg = (
            "Unable to resolve bundled shadcn_flutter docs root at "
            "skills/shared/shadcn-flutter-knowledge/assets/docs_snapshot."
        )
        if args.json:
            print(json.dumps({"docs_root": None, "source": None, "error": msg}))
        else:
            print(msg)
        return 1

    if args.json:
        print(json.dumps({"docs_root": docs_root.as_posix(), "source": source}))
    else:
        print(docs_root.as_posix())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
