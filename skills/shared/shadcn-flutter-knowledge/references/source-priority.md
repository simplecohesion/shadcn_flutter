# Source Priority (Canonical)

## Priority Order

Use sources in this exact order when making shadcn_flutter implementation decisions:
1. `docs/lib` Dart example sources
2. `.guides` structured markdown docs
3. `docs/public/llms-full.txt`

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

1. Start with `skills/shared/shadcn-flutter-knowledge/references/component-index.json`.
2. Open linked example Dart paths.
3. Open corresponding `.guides` class/example docs.
4. Consult `docs/public/llms-full.txt` for related APIs.

## `llms-full.txt` Usage Guidance

Use `docs/public/llms-full.txt` as targeted fallback context.
Search for concrete symbols/components first, then read only relevant sections.
Avoid loading the full file unless absolutely necessary.
