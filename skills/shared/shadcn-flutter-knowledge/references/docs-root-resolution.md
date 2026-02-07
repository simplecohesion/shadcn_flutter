# Bundled Docs Root

Use bundled docs root for all portable skill operations:
- `<BUNDLED_DOCS_ROOT> = shadcn-flutter-knowledge/assets/docs_snapshot`

## Required Directory Shape

A valid bundled docs root contains:
- `docs/lib/pages/docs/components`
- `.guides/docs/classes`
- `.guides/docs/examples`

## Commands

Resolve bundled docs root path:
```bash
python3 scripts/resolve_shadcn_docs_root.py
```

Regenerate component index from bundled docs:
```bash
python3 scripts/build_component_index.py --output references/component-index.json
```

Refresh bundled docs snapshot (maintainers only):
```bash
python3 scripts/sync_docs_snapshot.py --source-docs-root <source-docs-root>
```
