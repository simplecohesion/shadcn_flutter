---
title: "Example: components/navigation_rail/navigation_rail_example_1.dart"
description: "Component example"
---

Source preview
```dart
import 'package:shadcn_flutter/shadcn_flutter.dart';

class NavigationRailExample1 extends StatefulWidget {
  const NavigationRailExample1({super.key});

  @override
  State<NavigationRailExample1> createState() => _NavigationRailExample1State();
}

class _NavigationRailExample1State extends State<NavigationRailExample1> {
  Key? selectedKey = const ValueKey('home');

  NavigationRailAlignment alignment = NavigationRailAlignment.start;
  NavigationLabelType labelType = NavigationLabelType.none;
  NavigationLabelPosition labelPosition = NavigationLabelPosition.bottom;
  bool customButtonStyle = false;
  bool expanded = true;

  NavigationItem buildButton(String key, String label, IconData icon) {
    return NavigationItem(
      key: ValueKey(key),
      style: customButtonStyle
          ? const ButtonStyle.muted(density: ButtonDensity.icon)
          : null,
      selectedStyle: customButtonStyle
          ? const ButtonStyle.fixed(density: ButtonDensity.icon)
          : null,
      label: Text(label),
      child: Icon(icon),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          NavigationRail(
            alignment: alignment,
            labelType: labelType,
            selectedKey: selectedKey,
            labelPosition: labelPosition,
            expanded: expanded,
            onSelected: (key) {
              setState(() {
                selectedKey = key;
              });
            },
            children: [
              buildButton('home', 'Home', BootstrapIcons.house),
              buildButton('explore', 'Explore', BootstrapIcons.compass),
              buildButton('library', 'Library', BootstrapIcons.musicNoteList),
              const NavigationDivider(),
              NavigationGroup(
                label: const Text('Settings'),
                children: [
                  buildButton('profile', 'Profile', BootstrapIcons.person),
                  buildButton('app', 'App', BootstrapIcons.appIndicator),
                ],
              ),
              const NavigationDivider(),
              const NavigationGap(12),
              NavigationWidget(
                builder: (context, selected) => const FlutterLogo(),
              ),
```
