---
name: shadcn-flutter-knowledge
description: Provide canonical shared shadcn_flutter knowledge resources, including component index generation and source-priority rules. Use when other shadcn_flutter skills need a single source of truth for component lookup and documentation precedence.
---

# shadcn_flutter Shared Knowledge

## Overview

Maintain canonical resources shared across shadcn_flutter skills.

This skill is for shared infrastructure and reference consistency, not end-user migration/refactor workflows.

## Canonical Resources

- `references/component-index.json` is the canonical component/example index.
- `references/source-priority.md` is the canonical source precedence policy.
- `scripts/build_component_index.py` is the canonical index generator.

## Regeneration Workflow

1. Run:
```bash
python3 skills/shared/shadcn-flutter-knowledge/scripts/build_component_index.py \
  --repo-root <repo-root> \
  --output skills/shared/shadcn-flutter-knowledge/references/component-index.json
```
2. Validate index is non-empty and schema-stable.
3. Ensure consuming skills point to this shared location.

## Interface Contract

The index JSON schema must remain:
- `component_slug` (string)
- `display_name` (string)
- `example_entries` (`[{title, path, guide_markdown_path}]`)
- `api_docs` (`[string]`)
