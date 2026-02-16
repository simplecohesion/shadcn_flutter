---
title: "Mixin: NavigationContainerMixin [REMOVED in v0.0.50]"
description: "REMOVED — NavigationContainerMixin was removed in v0.0.50. Navigation containers no longer use this mixin."
---

> **REMOVED in v0.0.50**: The `NavigationContainerMixin` (and its `wrapChildren` method) has been removed.
> Navigation containers (`NavigationBar`, `NavigationRail`, `NavigationSidebar`) no longer use
> index-based child wrapping. Selection is now key-based via `selectedKey` / `onSelected`.
>
> **Migration**: Remove any usage of `NavigationContainerMixin`. Navigation items no longer
> need to be wrapped with control data — they receive selection state through
> `NavigationControlData` via `Data.inherit` in the widget tree.
