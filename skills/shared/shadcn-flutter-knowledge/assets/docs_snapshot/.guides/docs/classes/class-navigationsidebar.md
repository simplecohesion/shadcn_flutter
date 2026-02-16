---
title: "Class: NavigationSidebar"
description: "A full-width navigation sidebar component for comprehensive navigation."
---

```dart
/// A full-width navigation sidebar component for comprehensive navigation.
///
/// Provides an expanded navigation interface designed for sidebar layouts
/// with full-width items and extensive labeling support. Unlike [NavigationRail],
/// the sidebar is optimized for detailed navigation with prominent labels,
/// descriptions, and expanded interactive areas.
///
/// The sidebar always displays labels and typically occupies a dedicated
/// sidebar area in layouts. Items are arranged vertically with generous
/// spacing and padding to create a comfortable navigation experience.
/// Supports badges, icons, and detailed labeling for complex navigation hierarchies.
///
/// Selection model (v0.0.50+):
/// Selection is key-based using [selectedKey] (Key?) instead of index-based.
///
/// Example:
/// ```dart
/// NavigationSidebar(
///   backgroundColor: Colors.grey.shade50,
///   labelType: NavigationLabelType.all,
///   selectedKey: ValueKey('dashboard'),
///   onSelected: (key) => _navigateToPage(key),
///   children: [
///     NavigationItem(
///       key: ValueKey('dashboard'),
///       child: Icon(Icons.dashboard),
///       label: Text('Dashboard'),
///     ),
///     NavigationItem(
///       key: ValueKey('analytics'),
///       child: Icon(Icons.analytics),
///       label: Text('Analytics'),
///     ),
///     NavigationItem(
///       key: ValueKey('settings'),
///       child: Icon(Icons.settings),
///       label: Text('Settings'),
///     ),
///   ],
/// )
/// ```
class NavigationSidebar extends StatefulWidget {
  /// Background color for the navigation sidebar surface.
  final Color? backgroundColor;
  /// List of navigation items to display in the sidebar.
  /// Accepts List<Widget> (not List<NavigationBarItem> — that class was removed in v0.0.50).
  final List<Widget> children;
  /// Optional fixed header items displayed before the scrollable content.
  final List<Widget>? header;
  /// Optional fixed footer items displayed after the scrollable content.
  final List<Widget>? footer;
  /// Spacing between navigation items.
  final double? spacing;
  /// Label display behavior for navigation items.
  final NavigationLabelType labelType;
  /// Position of labels relative to icons within items.
  final NavigationLabelPosition labelPosition;
  /// Size variant for label text and item dimensions.
  final NavigationLabelSize labelSize;
  /// Internal padding applied within the navigation sidebar.
  final EdgeInsetsGeometry? padding;
  /// Size constraints for the navigation sidebar container.
  final BoxConstraints? constraints;
  /// Key of the currently selected navigation item.
  /// Replaces the removed `index` parameter (v0.0.50+).
  final Key? selectedKey;
  /// Callback invoked when a navigation item is selected.
  /// Signature: ValueChanged<Key?>? (replaces ValueChanged<int>?).
  final ValueChanged<Key?>? onSelected;
  /// Opacity level for surface background effects.
  final double? surfaceOpacity;
  /// Blur intensity for surface background effects.
  final double? surfaceBlur;
  /// Whether the sidebar should expand to fill available width.
  final bool expanded;
  /// Whether to maintain intrinsic size along the cross axis.
  final bool keepCrossAxisSize;
  /// Whether to maintain intrinsic size along the main axis.
  final bool keepMainAxisSize;
  /// Creates a [NavigationSidebar].
  ///
  /// Parameters:
  /// - [children] (`List<Widget>`, required): Navigation destinations
  /// - [labelType] (NavigationLabelType, default: expanded): Label display behavior
  /// - [labelPosition] (NavigationLabelPosition, default: end): Label positioning
  /// - [labelSize] (NavigationLabelSize, default: large): Size variant for items
  /// - [selectedKey] (Key?, optional): Currently selected item key
  /// - [onSelected] (`ValueChanged<Key?>?`, optional): Selection change callback
  /// - [expanded] (bool, default: true): Whether to fill available width
  const NavigationSidebar({super.key, this.backgroundColor, this.spacing, this.labelType = NavigationLabelType.expanded, this.labelPosition = NavigationLabelPosition.end, this.labelSize = NavigationLabelSize.large, this.padding, this.constraints, this.selectedKey, this.onSelected, this.surfaceOpacity, this.surfaceBlur, this.expanded = true, this.keepCrossAxisSize = false, this.keepMainAxisSize = false, this.header, this.footer, required this.children});
  State<NavigationSidebar> createState();
}
```
