# Source Priority (Canonical)

Use bundled docs root:
- `<BUNDLED_DOCS_ROOT> = shadcn-flutter-knowledge/assets/docs_snapshot`

## Priority Order

Use sources in this exact order when making shadcn_flutter implementation decisions:
1. `<BUNDLED_DOCS_ROOT>/docs/lib` Dart example sources
2. `<BUNDLED_DOCS_ROOT>/.guides` structured markdown docs
3. `<BUNDLED_DOCS_ROOT>/docs/public/llms-full.txt`

## Why This Order

1. `docs/lib` demonstrates executable and composed usage patterns.
2. `.guides` provides broad API signatures and machine-friendly reference coverage.
3. `llms-full.txt` is useful for wide lookup but can flatten detail.

## Conflict Resolution

If two sources disagree:
1. Prefer `docs/lib` behavior and patterns.
2. Use `.guides` to resolve API intent and signatures.
3. Use `llms-full.txt` only as supporting context.
4. If still ambiguous, prefer decisions that preserve shadcn_flutter-native conventions and consistency.

## Practical Lookup Pattern

1. Start with shared `references/component-index.json`.
2. Open linked example Dart paths relative to `<BUNDLED_DOCS_ROOT>`.
3. Open corresponding `.guides` class/example docs relative to `<BUNDLED_DOCS_ROOT>`.
4. Consult `docs/public/llms-full.txt` for related APIs.

## `llms-full.txt` Usage Guidance

Use `docs/public/llms-full.txt` as targeted fallback context.
Search concrete symbols/components first, then read only relevant sections.
Avoid loading the full file unless absolutely necessary.
