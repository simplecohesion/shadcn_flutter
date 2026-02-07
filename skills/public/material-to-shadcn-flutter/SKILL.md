---
name: material-to-shadcn-flutter
description: Migrate existing Flutter apps from Material/Cupertino UI to shadcn_flutter with strict replacement in app runtime code. Use only when requests include converting screens, widgets, themes, or app shells from Material/Cupertino to shadcn_flutter, auditing migration progress, or completing a full UI refactor to shadcn_flutter-only components. Do not use for shadcn-native component choice or design-system tuning requests.
---

# Material to shadcn_flutter

## Overview

Execute agentic, code-editing migration workflows that replace Material/Cupertino UI usage with shadcn_flutter components and theming.

Use shadcn documentation with this source priority:
1. `<BUNDLED_DOCS_ROOT>/docs/lib` example Dart sources
2. `<BUNDLED_DOCS_ROOT>/.guides` API/example markdown
3. `<BUNDLED_DOCS_ROOT>/docs/public/llms-full.txt` for broad lookup/backfill

For shadcn-native implementation requests that are not migration tasks, use `shadcn-flutter-ui-expert`.

## Portability Setup

Default behavior is self-contained: shared bundled snapshot is used automatically.
`<BUNDLED_DOCS_ROOT> = shadcn-flutter-knowledge/assets/docs_snapshot`

## Defaults

Apply these defaults unless the user explicitly overrides them:
- Operating mode: agentic refactor (inspect, edit, analyze, iterate)
- Strictness: strict replacement
- Compliance scope: runtime app code (`lib/**`)
- Migration target: `ShadcnApp` shell + shadcn component/theming stack

## Command Guidance

Prefer your environment's native code-search tools first (for example Grep/Glob in tool-native environments).
If shell search is needed, prefer `rg`.
If `rg` is unavailable, use `grep -R` as fallback.

## Workflow

Follow this loop until done:
1. Audit current usage
2. Convert app shell/theme
3. Convert high-impact widgets/screens first
4. Run analysis/tests
5. Re-audit and repeat

Use `scripts/audit_material_usage.py` for deterministic auditing.
Use shared canonical index resources to resolve component examples quickly.

Detailed procedure is in `references/migration-workflow.md`.

## Strict Replacement Rules

Treat these as migration gaps in target app runtime code unless user exempts them:
- `import 'package:flutter/material.dart';`
- `import 'package:flutter/cupertino.dart';`
- Material/Cupertino widget usage that remains due to incomplete conversion

If there is no exact one-to-one component match:
- Compose the behavior from shadcn_flutter components plus non-Material Flutter primitives
- Record the decision and rationale in the migration notes for traceability

Mapping guidance is in `references/material-to-shadcn-map.md`.

## Required Completion Gates

Declare migration complete only when all are true:
1. No Material/Cupertino import findings in app `lib/**` (unless explicitly exempted)
2. No unresolved migration TODOs for component replacement
3. `flutter analyze` passes for the target app
4. Relevant tests pass (or user approves documented test gaps)
5. Re-audit report is clean or matches explicit exemptions

## Resource Usage

Use these bundled resources directly:
- `references/migration-workflow.md` for phase-by-phase execution
- `references/material-to-shadcn-map.md` for widget replacement decisions
- `references/source-priority.md` for migration-specific source usage rules
- Shared knowledge canonical index for fast lookup (`shadcn-flutter-knowledge/references/component-index.json`)
- Shared knowledge canonical index generator (`shadcn-flutter-knowledge/scripts/build_component_index.py`)
- `scripts/audit_material_usage.py` for strict migration audits
- `agents/openai.yaml` default prompt for OpenAI runtime baseline behavior
