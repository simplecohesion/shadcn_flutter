import 'package:shadcn_flutter/shadcn_flutter.dart';

// Demonstrates an "expandable" navigation rail that can collapse/expand labels
// while keeping the same key-based selection model. The left rail hosts sections
// and items; the right side is just an empty content area for demo framing.

class ExpandableSidebarExample1 extends StatefulWidget {
  const ExpandableSidebarExample1({super.key});

  @override
  State<ExpandableSidebarExample1> createState() =>
      _ExpandableSidebarExample1State();
}

class _ExpandableSidebarExample1State extends State<ExpandableSidebarExample1> {
  // When true, the rail expands to show labels; when false, it collapses to
  // an icon-only sidebar.
  bool expanded = false;

  // Currently selected navigation key. This feeds NavigationRail.selectedKey
  // and is set via onSelected below.
  Key? selectedKey = const ValueKey('home');

  NavigationItem buildButton(String key, String text, IconData icon) {
    // Convenience factory for a selectable navigation item with left alignment
    // and a primary icon style when selected.
    return NavigationItem(
      key: ValueKey(key),
      label: Text(text),
      alignment: Alignment.centerLeft,
      selectedStyle: const ButtonStyle.primaryIcon(),
      child: Icon(icon),
    );
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return OutlinedContainer(
      // Frame the example and fix a size so expansion is obvious.
      height: 600,
      width: 800,
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          NavigationRail(
            backgroundColor: theme.colorScheme.card,
            // Expand/collapse behavior is handled by the `expanded` boolean.
            // With labelType.expanded, labels are hidden when collapsed.
            labelType: NavigationLabelType.expanded,
            labelPosition: NavigationLabelPosition.end,
            alignment: NavigationRailAlignment.start,
            expanded: expanded,
            // Bind the selected key to update highlights and semantics.
            selectedKey: selectedKey,
            onSelected: (key) {
              setState(() {
                selectedKey = key;
              });
            },
            children: [
              NavigationButton(
                alignment: Alignment.centerLeft,
                label: const Text('Menu'),
                onPressed: () {
                  setState(() {
                    // Toggle between expanded and collapsed rail.
                    expanded = !expanded;
                  });
                },
                child: const Icon(Icons.menu),
              ),
              const NavigationDivider(),
              NavigationGroup(
                label: Text('You').semiBold().muted(),
                children: [
                  buildButton('home', 'Home', Icons.home_filled),
                  buildButton('trending', 'Trending', Icons.trending_up),
                  buildButton('subscription', 'Subscription', Icons.subscriptions),
                ],
              ),
              const NavigationDivider(),
              NavigationGroup(
                label: Text('History').semiBold().muted(),
                children: [
                  buildButton('history', 'History', Icons.history),
                  buildButton('watch_later', 'Watch Later', Icons.access_time_rounded),
                ],
              ),
              const NavigationDivider(),
              NavigationGroup(
                label: Text('Movie').semiBold().muted(),
                children: [
                  buildButton('movie_action', 'Action', Icons.movie_creation_outlined),
                  buildButton('movie_horror', 'Horror', Icons.movie_creation_outlined),
                  buildButton('movie_thriller', 'Thriller', Icons.movie_creation_outlined),
                ],
              ),
              const NavigationDivider(),
              NavigationGroup(
                label: Text('Short Films').semiBold().muted(),
                children: [
                  buildButton('short_action', 'Action', Icons.movie_creation_outlined),
                  buildButton('short_horror', 'Horror', Icons.movie_creation_outlined),
                ],
              ),
            ],
          ),
          const VerticalDivider(),
          // Placeholder for the main content area.
          const Flexible(child: SizedBox()),
        ],
      ),
    );
  }
}
