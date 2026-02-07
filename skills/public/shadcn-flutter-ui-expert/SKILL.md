---
name: shadcn-flutter-ui-expert
description: Build and refine shadcn_flutter-native app UI by selecting appropriate widgets, composing layouts, applying typography and color system guidance, and implementing code changes. Use when requests involve shadcn_flutter component choice, usage patterns, design-system decisions, or shadcn-native UI refactors. Do not use for Material/Cupertino migration requests.
---

# shadcn_flutter UI Expert

## Overview

Implement production-ready UI in apps that already use shadcn_flutter (or start with it).

Default behavior:
- Recommend + implement
- Prescriptive shadcn defaults for layout, typography, color, and component composition
- Local docs-first source priority

## Trigger Boundary

Use this skill when the app is already shadcn-native and the request is about:
- component selection and usage
- screen/layout composition
- typography and color system usage
- consistency and design-system recommendations

Do not use this skill for migrating from Material/Cupertino. For migration intent, use `material-to-shadcn-flutter`.

## Portability Setup

Default behavior is self-contained: shared bundled snapshot is used automatically.
`<BUNDLED_DOCS_ROOT> = shadcn-flutter-knowledge/assets/docs_snapshot`

## Canonical Shared Resources

Use shared canonical resources:
- `shadcn-flutter-knowledge/references/component-index.json`
- `shadcn-flutter-knowledge/references/source-priority.md`
- `shadcn-flutter-knowledge/scripts/build_component_index.py`

## Workflow

1. Interpret UI intent and constraints.
2. Select components using `references/component-decision-matrix.md`.
3. Compose layout using shadcn primitives and spacing conventions.
4. Apply typography and theme/color guidance from `references/layout-typography-color-guidelines.md`.
5. Implement changes and validate with analyze/tests.
6. Run `references/implementation-checklist.md` before completion.

## Command Guidance

Prefer your environment's native code-search tools first (for example Grep/Glob in tool-native environments).
If shell search is needed, prefer `rg`.
If `rg` is unavailable, use `grep -R`.

## Completion Gates

Declare task complete only when all are true:
1. Component choices and composition match requested UX behavior.
2. Layout/type/color choices are consistent with shadcn defaults unless user overrode them.
3. No avoid-patterns from the decision matrix are introduced without rationale.
4. `flutter analyze` passes for the target app (or user accepts documented exception).
5. Relevant tests pass (or user accepts documented exception).

## Resource Usage

- `references/component-decision-matrix.md` for selecting components and composition patterns.
- `references/layout-typography-color-guidelines.md` for style-system decisions.
- `references/screen-recipes.md` for common screen blueprints.
- `references/implementation-checklist.md` for acceptance checks.
