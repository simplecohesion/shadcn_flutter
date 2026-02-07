# Source Priority (Migration Wrapper)

Use shared canonical policy as the primary source:
- `shadcn-flutter-knowledge/references/source-priority.md`

Use shared canonical component index:
- `shadcn-flutter-knowledge/references/component-index.json`

## Migration-Specific Additions

1. Use bundled docs root: `<BUNDLED_DOCS_ROOT> = shadcn-flutter-knowledge/assets/docs_snapshot`.
2. When sources conflict, choose the option that removes Material/Cupertino dependencies while preserving behavior.
3. Prioritize references/examples that demonstrate full app-shell migration (`ShadcnApp`, scaffold/nav/theme conversion) before isolated widget samples.
4. Treat `<BUNDLED_DOCS_ROOT>/docs/public/llms-full.txt` as targeted fallback only; do not load full file unless necessary.
