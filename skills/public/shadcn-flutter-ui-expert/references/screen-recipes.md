# Screen Recipes

## Dashboard

1. Top-level `Scaffold` + compact `AppBar` summary/actions.
2. Primary KPI strip with cards/badges.
3. Main content area using cards/table/tracker blocks.
4. Async states with skeleton/progress placeholders.

## Settings Page

1. `Scaffold` + sectioned groups inside cards.
2. Form controls: `Input`, `Select`, `Switch`, `Checkbox` based on setting type.
3. Section-level helper text and inline validation messaging.
4. Save/reset actions in clear priority order.

## List-Detail Workspace

1. Use adaptive split navigation (`NavigationRail`/`NavigationSidebar` for wider layouts).
2. Left pane list with filter/search controls.
3. Right pane detail card with contextual actions.
4. Use dialogs/sheets for edits that should not leave context.

## Form + Confirmation Flow

1. Compose `Form` sections with stable spacing and labels.
2. Use `DatePicker`, `TimePicker`, `Select`, `Input` as needed.
3. Confirm submit with `AlertDialog` for destructive/high-impact actions.
4. Show success/failure feedback via `Toast` and preserve form state appropriately.

## Command/Utility Surface

1. Pair `Command` or searchable selectors with concise keyboard-friendly interactions.
2. Use `Popover`/`Sheet` for contextual utilities.
3. Keep action outcomes observable via toast/inline alerts.
