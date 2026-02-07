#!/usr/bin/env python3
"""Build a stable shadcn_flutter component index from bundled docs snapshot.

Interface:
- --output <path>

Output schema (JSON array):
- component_slug: string
- display_name: string
- example_entries: [{title, path, guide_markdown_path}]
- api_docs: [string]
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Iterable

COMPONENT_DOC_ALIASES: dict[str, list[str]] = {
    # docs wrapper is `app`, API class is `ShadcnApp`
    "app": ["shadcnapp"],
    # wrapper/route names can differ from class docs
    "chat": ["chatbubble", "chatgroup"],
    "input": ["textfield"],
    "resizable": ["resizablepanel", "resizablepane"],
    "tree": ["treeview", "treenode", "treeitem"],
}

REQUIRED_MARKERS = [
    "docs/lib/pages/docs/components",
    ".guides/docs/classes",
    ".guides/docs/examples",
]


def is_docs_root(path: Path) -> bool:
    return all((path / marker).exists() for marker in REQUIRED_MARKERS)


def bundled_docs_root() -> Path:
    script_dir = Path(__file__).resolve().parent
    docs_root = script_dir.parent / "assets" / "docs_snapshot"
    if not is_docs_root(docs_root):
        raise SystemExit(
            "Bundled docs snapshot is missing or incomplete at "
            "skills/shared/shadcn-flutter-knowledge/assets/docs_snapshot"
        )
    return docs_root


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-{2,}", "-", value).strip("-")
    return value


def extract_constructor_blocks(text: str, constructor_name: str) -> list[str]:
    """Extract constructor argument blocks, handling nested parentheses."""
    token = f"{constructor_name}("
    blocks: list[str] = []
    cursor = 0

    while True:
        start = text.find(token, cursor)
        if start == -1:
            break

        i = start + len(token)
        depth = 1
        while i < len(text) and depth > 0:
            ch = text[i]
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            i += 1

        if depth == 0:
            blocks.append(text[start + len(token) : i - 1])
            cursor = i
        else:
            break

    return blocks


def extract_field(block: str, field: str) -> str | None:
    match = re.search(rf"\b{re.escape(field)}\s*:\s*'([^']+)'", block)
    return match.group(1) if match else None


def normalize_example_path(path: str) -> str:
    path = path.strip()
    if path.startswith("./"):
        path = path[2:]
    if path.startswith("/"):
        path = path.lstrip("/")
    if path.startswith("docs/"):
        return path
    if path.startswith("lib/"):
        return f"docs/{path}"
    return path


def guide_path_for_example(docs_root: Path, example_path: str) -> str | None:
    examples_root = docs_root / ".guides/docs/examples"

    nested = re.search(r"components/([^/]+)/([^/]+)\.dart$", example_path)
    if nested:
        component_dir = nested.group(1)
        file_base = nested.group(2)
        candidate = examples_root / f"example-{component_dir}-{file_base}.md"
        if candidate.exists():
            return candidate.relative_to(docs_root).as_posix()

    flat = re.search(r"components/([^/]+)\.dart$", example_path)
    if flat:
        file_base = flat.group(1)
        candidate = examples_root / f"example-{file_base}.md"
        if candidate.exists():
            return candidate.relative_to(docs_root).as_posix()

    return None


def candidate_class_doc_slugs(component_slug: str, display_name: str) -> Iterable[str]:
    base = set()

    slug = slugify(component_slug.replace("_", "-"))
    if slug:
        base.add(slug)
        base.add(slug.replace("-", ""))

    display_slug = slugify(display_name)
    if display_slug:
        base.add(display_slug)
        base.add(display_slug.replace("-", ""))

    for piece in re.split(r"[^a-zA-Z0-9]+", display_name):
        piece_slug = slugify(piece)
        if piece_slug:
            base.add(piece_slug)

    return sorted(base)


def api_docs_for_component(docs_root: Path, component_slug: str, display_name: str) -> list[str]:
    classes_root = docs_root / ".guides/docs/classes"
    results: list[str] = []

    for slug in candidate_class_doc_slugs(component_slug, display_name):
        candidate = classes_root / f"class-{slug}.md"
        if candidate.exists():
            results.append(candidate.relative_to(docs_root).as_posix())

    for alias in COMPONENT_DOC_ALIASES.get(component_slug, []):
        candidate = classes_root / f"class-{alias}.md"
        if candidate.exists():
            results.append(candidate.relative_to(docs_root).as_posix())

    return sorted(set(results))


def parse_component_wrapper(docs_root: Path, wrapper_path: Path) -> dict | None:
    text = wrapper_path.read_text(encoding="utf-8")

    if "ComponentPage(" not in text:
        return None

    name_match = re.search(r"\bname\s*:\s*'([^']+)'", text)
    display_match = re.search(r"\bdisplayName\s*:\s*'([^']+)'", text)

    if not name_match:
        return None

    raw_name = name_match.group(1)
    if re.fullmatch(r"[a-z0-9_]+", raw_name):
        component_slug = raw_name
    else:
        component_slug = wrapper_path.stem.removesuffix("_example")
    display_name = display_match.group(1) if display_match else component_slug

    example_entries: list[dict] = []
    for block in extract_constructor_blocks(text, "WidgetUsageExample"):
        title = extract_field(block, "title") or "Untitled Example"
        raw_path = extract_field(block, "path")
        if not raw_path:
            continue
        path = normalize_example_path(raw_path)
        example_entries.append(
            {
                "title": title,
                "path": path,
                "guide_markdown_path": guide_path_for_example(docs_root, path),
            }
        )

    return {
        "component_slug": component_slug,
        "display_name": display_name,
        "example_entries": example_entries,
        "api_docs": api_docs_for_component(docs_root, component_slug, display_name),
    }


def build_index(docs_root: Path) -> list[dict]:
    wrappers_glob = docs_root / "docs/lib/pages/docs/components"
    wrappers = sorted(wrappers_glob.glob("*_example.dart"))

    components: list[dict] = []
    for wrapper in wrappers:
        parsed = parse_component_wrapper(docs_root, wrapper)
        if parsed is None:
            continue
        components.append(parsed)

    components.sort(key=lambda item: item["component_slug"])
    return components


def main() -> int:
    parser = argparse.ArgumentParser(description="Build component index JSON from bundled docs snapshot")
    parser.add_argument("--output", required=True, help="Where to write component-index.json")
    args = parser.parse_args()

    docs_root = bundled_docs_root()
    output_path = Path(args.output).resolve()

    index = build_index(docs_root)
    if not index:
        raise SystemExit("no components were indexed")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")

    print(f"Resolved docs root (bundled_snapshot): {docs_root}")
    print(f"Indexed {len(index)} components")
    print(f"Wrote: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
