# Source Priority

## Priority Order

Use sources in this exact order when making migration decisions:
1. `docs/lib` Dart example sources
2. `.guides` structured markdown docs
3. `docs/public/llms-full.txt`

## Why This Order

1. `docs/lib` is executable example source and reflects actual usage patterns.
2. `.guides` provides machine-friendly API/explanation coverage.
3. `llms-full.txt` is broad and fast to search, but can flatten context.

## Conflict Resolution

If sources disagree:
1. Prefer `docs/lib` behavior.
2. Use `.guides` to clarify API intent and signatures.
3. Use `llms-full.txt` only as supporting context.
4. If still ambiguous, choose the approach that keeps strict migration goals intact and document the decision.

## Practical Lookup Pattern

1. Find likely target component in `skills/shared/shadcn-flutter-knowledge/references/component-index.json`.
2. Open cited example Dart paths first.
3. Open corresponding `.guides` class/example docs.
4. Consult `llms-full.txt` for additional related APIs.

## `llms-full.txt` Usage Guidance

Treat `docs/public/llms-full.txt` as targeted fallback context, not a first-pass full-file load.
Use focused searches on likely symbols/components, then open only relevant sections.

## Shared Canonical Source

The canonical source-priority policy and component index live in:
- `skills/shared/shadcn-flutter-knowledge/references/source-priority.md`
- `skills/shared/shadcn-flutter-knowledge/references/component-index.json`
