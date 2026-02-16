---
title: "Example: components/navigation_bar/navigation_bar_example_1.dart"
description: "Component example"
---

Source preview
```dart
import 'package:shadcn_flutter/shadcn_flutter.dart';

class NavigationBarExample1 extends StatefulWidget {
  const NavigationBarExample1({super.key});

  @override
  State<NavigationBarExample1> createState() => _NavigationBarExample1State();
}

class _NavigationBarExample1State extends State<NavigationBarExample1> {
  Key? selectedKey = const ValueKey('home');

  NavigationBarAlignment alignment = NavigationBarAlignment.spaceAround;
  NavigationLabelType labelType = NavigationLabelType.none;
  bool customButtonStyle = true;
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
    return OutlinedContainer(
      width: 500,
      height: 400,
      child: Scaffold(
        footers: [
          const Divider(),
          NavigationBar(
            alignment: alignment,
            labelType: labelType,
            expanded: expanded,
            onSelected: (key) {
              setState(() {
                selectedKey = key;
              });
            },
            selectedKey: selectedKey,
            children: [
              buildButton('home', 'Home', BootstrapIcons.house),
              buildButton('explore', 'Explore', BootstrapIcons.compass),
              buildButton('library', 'Library', BootstrapIcons.musicNoteList),
              buildButton('profile', 'Profile', BootstrapIcons.person),
              buildButton('app', 'App', BootstrapIcons.appIndicator),
            ],
          ),
        ],
        child: Container(
```
