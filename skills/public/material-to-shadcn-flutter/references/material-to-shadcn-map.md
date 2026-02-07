# Material/Cupertino to shadcn_flutter Mapping

Use this as decision support. Confirm exact usage in `references/component-index.json` and underlying docs/examples.

## App Shell and Theme

| Material/Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `MaterialApp`, `CupertinoApp` | `ShadcnApp` |
| `ThemeData`, `ColorScheme` (Material-driven setup) | shadcn theme/color-scheme configuration in app shell |
| Mixed app wrapper with isolated shadcn subtree | promote to shadcn-native top-level app shell |

## Layout and Structure

| Material/Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `Scaffold` | shadcn `Scaffold` component pattern |
| `AppBar` | shadcn `AppBar` |
| `Drawer` | shadcn `Drawer` or `Sheet` depending on interaction pattern |
| `Card` | shadcn `Card` |
| `Divider` | shadcn `Divider` |

## Forms and Inputs

| Material/Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `ElevatedButton`, `TextButton`, `OutlinedButton` | shadcn `Button` variants (`PrimaryButton`, `SecondaryButton`, `OutlineButton`, etc.) |
| `TextField`, `TextFormField` | shadcn `Input` or `TextArea` |
| `DropdownButton` | shadcn `Select` |
| `Checkbox` | shadcn `Checkbox` |
| `Radio` | shadcn `RadioGroup` or `RadioCard` |
| `Switch` | shadcn `Switch` |
| `Slider` | shadcn `Slider` |
| `Form` | shadcn `Form` patterns |

## Navigation

| Material/Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `BottomNavigationBar` | shadcn `NavigationBar` |
| `NavigationRail` | shadcn `NavigationRail` |
| `TabBar` + `TabBarView` | shadcn `Tabs`, `TabList`, `TabPane` |
| `PopupMenuButton` | shadcn `DropdownMenu` or `ContextMenu` |

## Feedback and Overlays

| Material/Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `SnackBar` | shadcn `Toast` |
| `AlertDialog`, `SimpleDialog` | shadcn `AlertDialog` or `Dialog` |
| `showModalBottomSheet` | shadcn `Sheet` |
| `Tooltip` | shadcn `Tooltip` |
| `CircularProgressIndicator`, `LinearProgressIndicator` | shadcn `CircularProgress`, `Progress`, `LinearProgress` |

## Data Display and Utility

| Material/Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `Chip` family | shadcn `Chip` / `ChipInput` |
| `ListTile` patterns | shadcn composition with `Card`, `Button`, `Avatar`, `Badge`, layout primitives |
| `ExpansionTile` | shadcn `Accordion` / `Collapsible` |

## Cupertino-specific

| Cupertino | Preferred shadcn_flutter direction |
| --- | --- |
| `CupertinoPageScaffold` | shadcn layout + app shell |
| `CupertinoNavigationBar` | shadcn `AppBar` or navigation components |
| `CupertinoButton` | shadcn `Button` variants |
| `CupertinoAlertDialog` | shadcn `AlertDialog` |
| `CupertinoSwitch` | shadcn `Switch` |
| `CupertinoTextField` | shadcn `Input` |

## No-Direct-Match Rule

If no exact mapping exists:
1. Compose equivalent behavior with shadcn components and non-Material Flutter primitives.
2. Keep behavior parity (state, focus, keyboard, accessibility, interactions).
3. Record migration rationale for the replacement choice.
