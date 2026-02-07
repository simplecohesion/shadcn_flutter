# Migration Workflow

## Objective

Replace Material/Cupertino UI implementation in app runtime code with shadcn_flutter components and theming, while preserving behavior.

## Phase 0: Inventory and Baseline

1. Audit imports and framework symbol usage.
2. Capture high-impact files/screens first (entrypoints, shared layout, navigation).
3. Identify expected exemptions, if any.

Example commands:
```bash
python3 scripts/audit_material_usage.py --target-root <app-root> --scope lib --json-out /tmp/material-audit.json
```

Search guidance:
```bash
# Prefer tool-native search (for example Grep/Glob) when available.
# If shell search is needed:
rg "package:flutter/(material|cupertino)\.dart" lib
# fallback if rg is unavailable:
grep -R "package:flutter/material.dart\|package:flutter/cupertino.dart" lib
```

## Phase 1: App Shell and Theme Foundation

1. Convert app shell from `MaterialApp`/`CupertinoApp` to `ShadcnApp`.
2. Move theme configuration to shadcn theme primitives.
3. Preserve routing/state management unless explicitly requested to change.

## Phase 2: High-Impact Screen Conversion

Convert in this order:
1. Global scaffolding/layout and navigation containers
2. Form controls and validation flows
3. Dialogs/overlays/feedback flows
4. List/detail data-display patterns

Rationale: this removes the largest dependency surface first and reduces repeated rewrites.

## Phase 3: Fine-Grained Widget and Style Replacement

1. Replace remaining Material/Cupertino widgets.
2. Normalize spacing/typography/colors to shadcn conventions.
3. Remove dead wrappers and unused imports introduced during migration.

## Phase 4: Verification Loop

Run:
1. audit
2. analyze
3. tests
4. re-audit

If findings remain, return to the earliest relevant phase.

## No 1:1 Match Protocol

When no direct match exists:
1. Compose with shadcn components + non-Material Flutter primitives.
2. Keep interaction and accessibility behavior intact.
3. Record a decision note containing:
   - original widget/pattern
   - chosen replacement composition
   - behavior parity notes

## Hard Done Gates

Do not mark complete until all are true:
1. No `material.dart`/`cupertino.dart` imports in target scope (unless exempted)
2. No unresolved migration TODO markers
3. `flutter analyze` passes
4. Targeted tests pass or are explicitly waived by user
5. Final audit report is clean or exactly matches approved exemptions

After all done gates pass, hand off ongoing shadcn-native feature and UI work to `shadcn-flutter-ui-expert`.
