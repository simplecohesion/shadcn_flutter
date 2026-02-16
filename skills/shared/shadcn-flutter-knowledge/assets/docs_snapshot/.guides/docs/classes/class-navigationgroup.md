---
title: "Class: NavigationGroup"
description: "Multi-purpose navigation group that organizes children with a label."
---

```dart
/// Multi-purpose navigation group that organizes children with a label.
///
/// Replaces the standalone `NavigationLabel` (v0.0.50+). In sidebars, it organizes
/// items into a scrollable group using `SliverMainAxisGroup`, optionally
/// with a floating or pinned label header.
///
/// Example:
/// ```dart
/// NavigationGroup(
///   label: Text('Settings'),
///   children: [
///     NavigationItem(key: ValueKey('profile'), label: Text('Profile'), child: Icon(Icons.person)),
///     NavigationItem(key: ValueKey('preferences'), label: Text('Preferences'), child: Icon(Icons.tune)),
///   ],
/// )
/// ```
class NavigationGroup extends StatelessWidget {
  /// Label widget to display for the group.
  final Widget label;
  /// The child items within this group.
  final List<Widget> children;
  /// Position of the label relative to the children.
  final NavigationLabelPosition labelPosition;
  /// Alignment of the label content.
  final AlignmentGeometry? labelAlignment;
  /// Padding around the label.
  final EdgeInsetsGeometry? labelPadding;
  /// How to handle label text overflow.
  final NavigationOverflow labelOverflow;
  /// Whether the label floats when scrolling (sidebar only).
  final bool labelFloating;
  /// Whether the label is pinned when scrolling (sidebar only).
  final bool labelPinned;
  /// Creates a new navigation group.
  ///
  /// Parameters:
  /// - [label] (Widget, required): Group label widget
  /// - [children] (List<Widget>, default: const []): Child navigation items
  /// - [labelPosition] (NavigationLabelPosition, default: top): Label position relative to children
  /// - [labelAlignment] (AlignmentGeometry?): Label content alignment
  /// - [labelPadding] (EdgeInsetsGeometry?): Label padding
  /// - [labelOverflow] (NavigationOverflow, default: clip): Label overflow handling
  /// - [labelFloating] (bool, default: false): Whether label floats on scroll (sidebar)
  /// - [labelPinned] (bool, default: true): Whether label is pinned on scroll (sidebar)
  const NavigationGroup({super.key, required this.label, this.children = const [], this.labelPosition = NavigationLabelPosition.top, this.labelAlignment, this.labelPadding, this.labelOverflow = NavigationOverflow.clip, this.labelFloating = false, this.labelPinned = true});
  Widget build(BuildContext context);
}
```
