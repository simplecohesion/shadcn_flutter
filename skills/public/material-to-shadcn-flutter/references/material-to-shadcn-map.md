# Material/Cupertino to shadcn_flutter Mapping

Use this as migration decision support. Confirm exact usage in shared component index and source examples.

## Critical Note: Same Widget Names (Import-Swap Pattern)

Many shadcn_flutter widgets intentionally share class names with Material widgets (`Scaffold`, `AppBar`, `Card`, `Checkbox`, `Switch`, `Slider`, `Form`, `Tooltip`, `Dialog`, `Stepper`, `Divider`, and `TextField`).

Migration rule for same-name widgets:
1. Replace framework imports first (`material.dart` / `cupertino.dart` -> `package:shadcn_flutter/shadcn_flutter.dart`).
2. Keep widget names where APIs are equivalent or close.
3. Adjust constructor props/callback signatures only where APIs differ.
4. Avoid unnecessary renames when class names are already correct.

## App Shell and Theme

| Material/Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `MaterialApp`, `CupertinoApp` | `ShadcnApp` |
| `ThemeData`, `ColorScheme` (Material-driven setup) | shadcn app-level `ThemeData`/`ColorScheme` setup in `ShadcnApp` |
| Mixed app wrapper with isolated shadcn subtree | promote to shadcn-native top-level app shell |

Theme references:
- `<BUNDLED_DOCS_ROOT>/.guides/docs/classes/class-shadcnapp.md`
- `<BUNDLED_DOCS_ROOT>/.guides/docs/classes/class-themedata.md`
- `<BUNDLED_DOCS_ROOT>/.guides/docs/classes/class-colorscheme.md`
- `<BUNDLED_DOCS_ROOT>/.guides/docs/extensions/extension-colorschemerecolorextension.md`

## Layout and Structure

| Material/Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `Scaffold` | shadcn `Scaffold` (same name; import-swap + API adjustment if needed) |
| `AppBar` | shadcn `AppBar` (same name; import-swap + API adjustment if needed) |
| `Drawer` | shadcn `Drawer` or `Sheet` depending on interaction pattern |
| `Card` | shadcn `Card` (same name; import-swap + API adjustment if needed) |
| `Divider` | shadcn `Divider` (same name; import-swap + API adjustment if needed) |

## Forms and Inputs

| Material/Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `ElevatedButton`, `TextButton`, `OutlinedButton`, `FilledButton` | shadcn button variants (`PrimaryButton`, `SecondaryButton`, `OutlineButton`, etc.) |
| `TextField`, `TextFormField` | shadcn `TextField` (same name; import-swap + API adjustment) or `TextArea` where multi-line is required |
| `DropdownButton`, `DropdownMenuItem` | shadcn `Select` |
| `Checkbox` | shadcn `Checkbox` (same name; import-swap + API adjustment) |
| `Radio` | shadcn `RadioGroup` or `RadioCard` |
| `Switch` | shadcn `Switch` (same name; import-swap + API adjustment) |
| `Slider` | shadcn `Slider` (same name; import-swap + API adjustment) |
| `Form` | shadcn `Form` (same name; import-swap + API adjustment) |
| `SearchBar`, `SearchAnchor` | shadcn `Command` / `Autocomplete` patterns (compose with `Input` + overlay where needed) |
| `showDatePicker` | shadcn `DatePicker` patterns/components |
| `showTimePicker` | shadcn `TimePicker` patterns/components |

## Navigation and Routing

| Material/Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `BottomNavigationBar` | shadcn `NavigationBar` |
| `NavigationRail` | shadcn `NavigationRail` |
| `NavigationDrawer` | shadcn `NavigationSidebar` / `Drawer` patterns |
| `TabBar` + `TabBarView` | shadcn `Tabs`, `TabList`, `TabPane` |
| `PopupMenuButton` | shadcn `DropdownMenu` or `ContextMenu` |
| `MaterialPageRoute` | preserve current routing architecture; for declarative routing prefer `go_router` pattern (see `<BUNDLED_DOCS_ROOT>/docs/lib/pages/docs/components/go_router_app_example.dart`) |

## Feedback and Overlays

| Material/Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `SnackBar`, `MaterialBanner` | shadcn `Toast` or `Alert` based on persistence |
| `AlertDialog`, `SimpleDialog`, `Dialog` | shadcn `AlertDialog` or `Dialog` |
| `showModalBottomSheet`, `BottomSheet` | shadcn `Sheet` |
| `Tooltip` | shadcn `Tooltip` (same name; import-swap + API adjustment if needed) |
| `CircularProgressIndicator`, `LinearProgressIndicator` | shadcn `CircularProgress`, `Progress`, `LinearProgress` |

## Data Display and Utility

| Material/Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `Chip`, `ChoiceChip`, `FilterChip`, `ActionChip`, `InputChip` | shadcn `Chip` / `ChipInput` |
| `Badge` | shadcn `Badge` |
| `ListTile` patterns | shadcn composition with `Card`, `Button`, `Avatar`, `Badge`, layout primitives |
| `ExpansionTile` | shadcn `Accordion` / `Collapsible` |

## Icons Migration

| Material | Preferred shadcn_flutter direction |
| --- | --- |
| `Icons.<name>` | Use shipped icon sets based on UI style and availability: `BootstrapIcons`, `LucideIcons`, `RadixIcons` |

Icon references:
- `<BUNDLED_DOCS_ROOT>/docs/lib/bootstrap_icons.dart`
- `<BUNDLED_DOCS_ROOT>/docs/lib/lucide_icons.dart`
- `<BUNDLED_DOCS_ROOT>/docs/lib/radix_icons.dart`

## Cupertino-specific

| Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `CupertinoPageScaffold` | shadcn layout + app shell |
| `CupertinoNavigationBar` | shadcn `AppBar` or navigation components |
| `CupertinoButton` | shadcn button variants |
| `CupertinoAlertDialog` | shadcn `AlertDialog` |
| `CupertinoSwitch` | shadcn `Switch` |
| `CupertinoTextField` | shadcn `TextField` |

## No-Direct-Match Rule

If no exact mapping exists:
1. Compose equivalent behavior with shadcn components and non-Material Flutter primitives.
2. Keep behavior parity (state, focus, keyboard, accessibility, interactions).
3. Record migration rationale for the replacement choice.
