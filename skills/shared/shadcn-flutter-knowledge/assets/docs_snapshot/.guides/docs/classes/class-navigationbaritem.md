---
title: "Class: NavigationBarItem [REMOVED in v0.0.50]"
description: "REMOVED — NavigationBarItem abstract class was removed in v0.0.50. Navigation children are now List<Widget>."
---

> **REMOVED in v0.0.50**: The `NavigationBarItem` abstract class has been removed.
> Navigation container `children` parameters now accept `List<Widget>` instead of `List<NavigationBarItem>`.
>
> **Migration**: Remove any `NavigationBarItem` type annotations and use `Widget` instead.
> Classes like `NavigationItem`, `NavigationButton`, `NavigationGap`, `NavigationDivider`,
> `NavigationGroup`, and `NavigationWidget` are all plain `Widget` subclasses now.
