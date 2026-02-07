# Implementation Checklist

## Component Selection

1. Chosen components match behavior and data shape.
2. Avoid-patterns from decision matrix are not introduced.
3. Compositions are minimal and reusable.
4. Selected patterns are consistent with linked examples from `skills/shared/shadcn-flutter-knowledge/references/component-index.json` (or deviations are documented).

## Layout and Visual Hierarchy

1. Spacing rhythm is consistent within and across sections.
2. Section structure is clear (header, controls, content, actions).
3. Navigation model matches device/layout constraints.

## Typography and Color

1. Text hierarchy is consistent and readable.
2. Color semantics align with action intent (primary, secondary, destructive, status).
3. Theme tokens are used instead of hard-coded one-off styles where possible.

## Interaction and Accessibility

1. Focus, hover, disabled, and loading states are visible and coherent.
2. Interactive controls have clear labels and affordances.
3. Dialog/sheet/popover usage preserves context and escape paths.

## Quality Gates

1. `flutter analyze` passes (or exceptions are documented and user-approved).
2. Relevant tests pass (or exceptions are documented and user-approved).
3. Changes follow existing app architecture unless task explicitly requests refactor.
