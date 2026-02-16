# Component Decision Matrix

Use this matrix to choose components quickly and consistently.

## Forms and Input

| Area | Use when | Avoid when | Common composition |
| --- | --- | --- | --- |
| `TextField`, `TextArea` | free-form text entry | selecting from fixed options | `Form` + label text + validation message |
| `Select`, `Multiselect` | bounded option sets | high-frequency free typing | `Form` + `Select` + helper text |
| `Checkbox`, `Switch`, `RadioGroup` | boolean/single-choice controls | long custom prose input | inline row with label + hint |
| `Slider`, `NumberInput` | numeric ranges/step control | exact long-decimal entry | `Form` + value display + helper text |
| `DatePicker`, `TimePicker` | temporal selection | plain static dates | picker + summary label |

Note: component index may use the slug/display term `input` in some entries, but the primary shadcn widget class is `TextField`.

## Navigation

| Area | Use when | Avoid when | Common composition |
| --- | --- | --- | --- |
| `NavigationBar` | primary app sections on compact layouts | dense desktop side navigation | scaffold + navigation + body switch |
| `NavigationRail`, `NavigationSidebar` | medium/large layouts | very small mobile-only UIs | scaffold + rail/sidebar + content area |
| `Tabs`, `TabList`, `TabPane` | peer content groups in one surface | cross-feature app navigation | tab header + pane body |
| `Breadcrumb` | hierarchical drill-down | shallow one-level routes | header row with title + breadcrumbs |

Navigation selection model (v0.0.50+): All navigation containers use key-based selection (`selectedKey: Key?`, `onSelected: ValueChanged<Key?>?`). Give each `NavigationItem` a unique `ValueKey`. Use `NavigationGroup` for section labels (replaces standalone `NavigationLabel`). Children type is `List<Widget>` (not `List<NavigationBarItem>` — that class was removed).

## Feedback and Overlays

| Area | Use when | Avoid when | Common composition |
| --- | --- | --- | --- |
| `Alert`, `Toast` | transient status/feedback | full decision dialogs | action flow + toast on completion |
| `Dialog`, `AlertDialog` | blocking confirmations and focused tasks | non-blocking hints | dialog content + explicit actions |
| `Sheet`, `Drawer`, `Popover`, `Tooltip` | contextual surfaces | large full-screen workflows | trigger + surface + dismiss action |
| `Progress`, `Skeleton`, `CircularProgress` | loading/progress states | final data presentation | placeholder + swap to content |

## Data Display and Utility

| Area | Use when | Avoid when | Common composition |
| --- | --- | --- | --- |
| `Card`, `Badge`, `Avatar` | grouped entities/status labels | long editable forms | card header + body + actions |
| `Table`, `Tracker`, `Timeline` | structured or chronological data | small one-off metrics | filter controls + data surface |
| `Accordion`, `Collapsible` | progressive disclosure | always-visible critical info | section heading + collapsible body |

## Layout Scaffolding

| Area | Use when | Avoid when | Common composition |
| --- | --- | --- | --- |
| `Scaffold`, `AppBar` | top-level page framing | tiny isolated widgets | scaffold headers + page content |
| `Resizable`, `Steps`, `Stepper` | guided or adaptive flows | simple static pages | step state + content pane |
| `Divider`, `Gap`, container primitives | visual rhythm and grouping | replacing semantic hierarchy | spacing token + semantic sectioning |

## Decision Rules

1. Choose the smallest composable set that satisfies behavior.
2. Prefer components already used in the target codebase unless they conflict with requested UX.
3. Use shared examples from `shadcn-flutter-knowledge/references/component-index.json` before inventing custom patterns.
4. If no direct fit exists, compose from primitives and document rationale.
