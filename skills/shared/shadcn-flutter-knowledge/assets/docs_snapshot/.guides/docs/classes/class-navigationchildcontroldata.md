---
title: "Class: NavigationChildControlData [REMOVED in v0.0.50]"
description: "REMOVED — NavigationChildControlData was removed in v0.0.50. Selection is now key-based via NavigationControlData.selectedKey."
---

> **REMOVED in v0.0.50**: The `NavigationChildControlData` class has been removed.
> Index-based selection tracking (`index`, `actualIndex`) is replaced by key-based selection
> managed through `NavigationControlData.selectedKey` (Key?).
>
> **Migration**: Remove any usage of `NavigationChildControlData`. Selection identity
> is now determined by each widget's `key` property matched against the container's `selectedKey`.
