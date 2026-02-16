---
title: "Class: NavigationLabel [REPLACED by NavigationGroup in v0.0.50]"
description: "REPLACED — NavigationLabel has been replaced by NavigationGroup. Use NavigationGroup for section labels in navigation containers."
---

> **REPLACED in v0.0.50**: The standalone `NavigationLabel` class has been replaced by `NavigationGroup`.
> `NavigationLabel` no longer implements `NavigationBarItem` (which was removed).
>
> **Migration**: Use `NavigationGroup` to organize navigation items with a label:
> ```dart
> // Before (v0.0.49 and earlier):
> NavigationLabel(child: Text('Settings')),
> NavigationItem(...),
> NavigationItem(...),
>
> // After (v0.0.50+):
> NavigationGroup(
>   label: Text('Settings'),
>   children: [
>     NavigationItem(key: ValueKey('profile'), ...),
>     NavigationItem(key: ValueKey('preferences'), ...),
>   ],
> )
> ```
>
> `NavigationGroup` provides:
> - Organized children with a label header
> - Sidebar-aware sliver layout (SliverMainAxisGroup)
> - Configurable label position, alignment, padding, and overflow
> - Pinned/floating label headers in sidebar scroll contexts
