---
name: shadcn-flutter-knowledge
description: Provide canonical shared shadcn_flutter knowledge resources, including a bundled docs snapshot, component index generation, and source-priority rules for portable usage across repositories.
---

# shadcn_flutter Shared Knowledge

## Overview

Maintain canonical resources shared across shadcn_flutter skills.

This skill is self-contained: it includes a bundled docs snapshot so public skills can run outside the shadcn_flutter repository.

## Canonical Resources

- `assets/docs_snapshot` contains bundled shadcn docs source (`.guides`, `docs/lib`, `docs/public/llms-full.txt`).
- `references/component-index.json` is the canonical component/example index.
- `references/source-priority.md` is the canonical source precedence policy.
- `references/docs-root-resolution.md` documents bundled docs root location and required shape.
- `scripts/build_component_index.py` is the canonical index generator.
- `scripts/resolve_shadcn_docs_root.py` resolves bundled docs root path.
- `scripts/sync_docs_snapshot.py` refreshes bundled snapshot from a source docs root.

## Portability Model

Use bundled docs root:
- `shadcn-flutter-knowledge/assets/docs_snapshot`

The bundled docs root must contain:
- `docs/lib/pages/docs/components`
- `.guides/docs/classes`
- `.guides/docs/examples`

## Regeneration Workflow

1. Resolve bundled docs root:
```bash
python3 scripts/resolve_shadcn_docs_root.py
```
Optional snapshot refresh:
```bash
python3 scripts/sync_docs_snapshot.py --source-docs-root <source-docs-root>
```
2. Regenerate index:
```bash
python3 scripts/build_component_index.py \
  --output references/component-index.json
```
3. Validate index is non-empty and schema-stable.
4. Ensure consuming skills reference this shared canonical index.

## Interface Contract

The index JSON schema must remain:
- `component_slug` (string)
- `display_name` (string)
- `example_entries` (`[{title, path, guide_markdown_path}]`)
- `api_docs` (`[string]`)
