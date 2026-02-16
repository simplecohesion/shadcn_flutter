import 'package:shadcn_flutter/shadcn_flutter.dart';

// Demonstrates a vertical NavigationSidebar with groups, dividers, and gaps.
// Selection is key-based and controlled by local state.

class NavigationSidebarExample1 extends StatefulWidget {
  const NavigationSidebarExample1({super.key});

  @override
  State<NavigationSidebarExample1> createState() =>
      _NavigationSidebarExample1State();
}

class _NavigationSidebarExample1State extends State<NavigationSidebarExample1> {
  // Currently selected item key in the sidebar.
  Key? selectedKey = const ValueKey('listen_now');

  Widget buildButton(String key, String label, IconData icon) {
    // Helper for a standard navigation item with text label and icon.
    return NavigationItem(
      key: ValueKey(key),
      label: Text(label),
      child: Icon(icon),
    );
  }

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      height: 400,
      child: OutlinedContainer(
        child: NavigationSidebar(
          // Wire selection to local state.
          selectedKey: selectedKey,
          onSelected: (key) {
            setState(() {
              selectedKey = key;
            });
          },
          children: [
            // Use NavigationGroup to organize items into labeled sections.
            NavigationGroup(
              label: const Text('Discovery'),
              children: [
                buildButton('listen_now', 'Listen Now', BootstrapIcons.playCircle),
                buildButton('browse', 'Browse', BootstrapIcons.grid),
                buildButton('radio', 'Radio', BootstrapIcons.broadcast),
              ],
            ),
            const NavigationGap(24),
            const NavigationDivider(),
            NavigationGroup(
              label: const Text('Library'),
              children: [
                buildButton('playlist', 'Playlist', BootstrapIcons.musicNoteList),
                buildButton('songs', 'Songs', BootstrapIcons.musicNote),
                buildButton('for_you', 'For You', BootstrapIcons.person),
                buildButton('artists', 'Artists', BootstrapIcons.mic),
                buildButton('albums', 'Albums', BootstrapIcons.record2),
              ],
            ),
            const NavigationGap(24),
            const NavigationDivider(),
            NavigationGroup(
              label: const Text('Playlists'),
              children: [
                buildButton('recently_added', 'Recently Added', BootstrapIcons.musicNoteList),
                buildButton('recently_played', 'Recently Played', BootstrapIcons.musicNoteList),
                buildButton('top_songs', 'Top Songs', BootstrapIcons.musicNoteList),
                buildButton('top_albums', 'Top Albums', BootstrapIcons.musicNoteList),
                buildButton('top_artists', 'Top Artists', BootstrapIcons.musicNoteList),
                buildButton('logic_discography', 'Logic Discography With Some Spice',
                    BootstrapIcons.musicNoteList),
                buildButton('bedtime_beats', 'Bedtime Beats', BootstrapIcons.musicNoteList),
                buildButton('feeling_happy', 'Feeling Happy', BootstrapIcons.musicNoteList),
                buildButton('i_miss_y2k', 'I miss Y2K Pop', BootstrapIcons.musicNoteList),
                buildButton('runtober', 'Runtober', BootstrapIcons.musicNoteList),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
