# Layout, Typography, and Color Guidelines

## Layout

1. Use shadcn layout/scaffold primitives first (`Scaffold`, `AppBar`, navigation components).
2. Establish consistent vertical rhythm with `Gap` spacing and keep spacing scale stable within a screen.
3. Group related controls inside clear containers (`Card`, section wrappers) and separate groups with spacing/dividers.
4. Prefer adaptive navigation strategy:
   - compact: `NavigationBar`
   - medium/large: `NavigationRail` or `NavigationSidebar`
5. Keep page hierarchy explicit: header -> context/filter controls -> primary content -> secondary actions.

## Typography

1. Use semantic text hierarchy (headline, section title, body, muted/supporting text).
2. Keep font sizes and weights consistent by role across screens.
3. Use mono styles only for code/technical content.
4. Avoid mixing too many emphasis styles in one region.
5. Ensure label/help/error text remains visually and semantically distinct.

## Color and Theme

1. Treat the active `ColorScheme` as source of truth; avoid ad-hoc hard-coded colors unless explicitly requested.
2. Use variant semantics consistently:
   - primary: key actions/highest emphasis
   - secondary/outline/ghost: supporting actions
   - destructive: destructive actions only
3. Keep contrast and state visibility clear for hover/focus/disabled/loading states.
4. Use badge/alert color intensity proportionally to urgency.
5. Preserve existing app density/radius/scaling unless task explicitly changes theme settings.

## Practical Defaults

1. Start with existing app theme values and extend rather than replace.
2. Prefer simple composition over custom styling overrides.
3. If visual ambiguity appears, improve hierarchy with structure and spacing before introducing new colors.
