---
title: "Class: NavigationWidget"
description: "Custom widget wrapper for navigation items with builder-only API."
---

```dart
/// Custom widget wrapper for navigation items.
///
/// Allows inserting custom widgets into navigation containers with
/// selection tracking via a builder function.
///
/// Changes in v0.0.50-0.0.51:
/// - No longer implements NavigationBarItem (removed class).
/// - Now a builder-only widget: the `child` constructor and `NavigationWidget.builder`
///   named constructor were removed. Use the required `builder` parameter instead.
///
/// Example:
/// ```dart
/// NavigationWidget(
///   key: ValueKey('custom_builder'),
///   builder: (context, selected) => CustomItem(
///     highlighted: selected,
///   ),
/// )
/// ```
class NavigationWidget extends StatelessWidget {
  /// Builder function that receives selection state.
  final NavigationWidgetBuilder builder;
  /// Creates a navigation widget with a selection-aware builder.
  ///
  /// Parameters:
  /// - [builder] (NavigationWidgetBuilder, required): Builder receiving selection state
  const NavigationWidget({super.key, required this.builder});
  Widget build(BuildContext context);
}
```
