# Source Priority (Migration Wrapper)

Use shared canonical policy as the primary source:
- `skills/shared/shadcn-flutter-knowledge/references/source-priority.md`

Use shared canonical component index:
- `skills/shared/shadcn-flutter-knowledge/references/component-index.json`

## Migration-Specific Additions

1. When sources conflict, choose the option that removes Material/Cupertino dependencies while preserving behavior.
2. Prioritize references/examples that demonstrate full app-shell migration (`ShadcnApp`, scaffold/nav/theme conversion) before isolated widget samples.
3. Treat `docs/public/llms-full.txt` as targeted fallback only; do not load full file unless necessary.
