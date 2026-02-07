#!/usr/bin/env python3
"""Audit Flutter code for Material/Cupertino usage.

CLI contract:
  --target-root <path>
  --scope lib            (default)
  --json-out <path>

Output schema (JSON array):
  - file: string
  - line: integer
  - kind: "import" | "widget_symbol"
  - symbol: string
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

MATERIAL_IMPORT_RE = re.compile(r"^\s*import\s+['\"]package:flutter/material\.dart['\"]\s*;")
CUPERTINO_IMPORT_RE = re.compile(r"^\s*import\s+['\"]package:flutter/cupertino\.dart['\"]\s*;")
SHADCN_IMPORT_ALIAS_RE = re.compile(
    r"^\s*import\s+['\"]package:shadcn_flutter/shadcn_flutter\.dart['\"]\s+as\s+([A-Za-z_][A-Za-z0-9_]*)\s*;"
)

MATERIAL_SYMBOLS = [
    "MaterialApp",
    "Scaffold",
    "AppBar",
    "SnackBar",
    "ScaffoldMessenger",
    "FloatingActionButton",
    "TextButton",
    "ElevatedButton",
    "FilledButton",
    "OutlinedButton",
    "SegmentedButton",
    "IconButton",
    "Drawer",
    "NavigationDrawer",
    "BottomAppBar",
    "BottomSheet",
    "BottomNavigationBar",
    "NavigationRail",
    "TabBar",
    "TabBarView",
    "AlertDialog",
    "SimpleDialog",
    "Dialog",
    "showDialog",
    "showModalBottomSheet",
    "PopupMenuButton",
    "DropdownButton",
    "DropdownMenuItem",
    "Checkbox",
    "Badge",
    "Radio",
    "Switch",
    "Slider",
    "SearchBar",
    "SearchAnchor",
    "CircularProgressIndicator",
    "LinearProgressIndicator",
    "Card",
    "Chip",
    "ChoiceChip",
    "FilterChip",
    "ActionChip",
    "InputChip",
    "TextField",
    "TextFormField",
    "Form",
    "ListTile",
    "ExpansionTile",
    "DataTable",
    "PaginatedDataTable",
    "Stepper",
    "Tooltip",
    "Divider",
    "MaterialBanner",
    "ThemeData",
    "ColorScheme",
    "InkWell",
    "Icons",
    "MaterialPageRoute",
    "showDatePicker",
    "showTimePicker",
]

CUPERTINO_SYMBOLS = [
    "CupertinoApp",
    "CupertinoPageScaffold",
    "CupertinoNavigationBar",
    "CupertinoButton",
    "CupertinoSwitch",
    "CupertinoTextField",
    "CupertinoAlertDialog",
    "CupertinoDialogAction",
    "CupertinoPicker",
    "CupertinoScrollbar",
    "CupertinoTabScaffold",
    "CupertinoTabBar",
    "CupertinoTabView",
    "CupertinoPageRoute",
    "showCupertinoDialog",
    "showCupertinoModalPopup",
]


def has_symbol(line: str, symbol: str, shadcn_aliases: set[str] | None = None) -> bool:
    if shadcn_aliases is None:
        shadcn_aliases = set()
    pattern = re.compile(rf"\b{re.escape(symbol)}\b")
    for match in pattern.finditer(line):
        # Skip symbols explicitly qualified with a shadcn import alias, e.g. shadcnui.TextField
        prefix = line[: match.start()].rstrip()
        if prefix.endswith("."):
            qualifier = re.search(r"([A-Za-z_][A-Za-z0-9_]*)\.\s*$", prefix)
            if qualifier and qualifier.group(1) in shadcn_aliases:
                continue
        return True
    return False


def audit_file(target_root: Path, file_path: Path) -> list[dict]:
    findings: list[dict] = []
    rel = file_path.relative_to(target_root).as_posix()

    lines = file_path.read_text(encoding="utf-8").splitlines()
    has_material_import = False
    has_cupertino_import = False
    shadcn_aliases: set[str] = set()

    for idx, line in enumerate(lines, start=1):
        if MATERIAL_IMPORT_RE.search(line):
            findings.append(
                {"file": rel, "line": idx, "kind": "import", "symbol": "material.dart"}
            )
            has_material_import = True
        if CUPERTINO_IMPORT_RE.search(line):
            findings.append(
                {"file": rel, "line": idx, "kind": "import", "symbol": "cupertino.dart"}
            )
            has_cupertino_import = True
        shadcn_alias = SHADCN_IMPORT_ALIAS_RE.search(line)
        if shadcn_alias:
            shadcn_aliases.add(shadcn_alias.group(1))

    # Only scan ambiguous symbol names when import confirms framework usage.
    if not has_material_import and not has_cupertino_import:
        return findings

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("import ") or stripped.startswith("export "):
            continue

        if has_material_import:
            for symbol in MATERIAL_SYMBOLS:
                if has_symbol(line, symbol, shadcn_aliases):
                    findings.append(
                        {
                            "file": rel,
                            "line": idx,
                            "kind": "widget_symbol",
                            "symbol": symbol,
                        }
                    )

        if has_cupertino_import:
            for symbol in CUPERTINO_SYMBOLS:
                if has_symbol(line, symbol, shadcn_aliases):
                    findings.append(
                        {
                            "file": rel,
                            "line": idx,
                            "kind": "widget_symbol",
                            "symbol": symbol,
                        }
                    )

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Material/Cupertino usage")
    parser.add_argument("--target-root", required=True, help="Project root to audit")
    parser.add_argument("--scope", default="lib", help="Scope folder relative to target root")
    parser.add_argument("--json-out", help="Optional output path for JSON report")
    args = parser.parse_args()

    target_root = Path(args.target_root).resolve()
    scope_dir = (target_root / args.scope).resolve()

    if not target_root.exists() or not target_root.is_dir():
        raise SystemExit(f"target root does not exist or is not a directory: {target_root}")
    if not scope_dir.exists() or not scope_dir.is_dir():
        raise SystemExit(f"scope does not exist or is not a directory: {scope_dir}")

    findings: list[dict] = []
    for file_path in sorted(scope_dir.rglob("*.dart")):
        findings.extend(audit_file(target_root, file_path))

    findings.sort(key=lambda row: (row["file"], row["line"], row["kind"], row["symbol"]))

    if args.json_out:
        json_out = Path(args.json_out).resolve()
        json_out.parent.mkdir(parents=True, exist_ok=True)
        json_out.write_text(json.dumps(findings, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote JSON report: {json_out}")

    import_count = sum(1 for f in findings if f["kind"] == "import")
    symbol_count = sum(1 for f in findings if f["kind"] == "widget_symbol")
    print(f"Audit complete. findings={len(findings)} imports={import_count} symbols={symbol_count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
