import 'package:material_ui/material_ui.dart';

import 'help_store.dart';
import 'lesson_help.dart';

/// Screen 28 in a lesson page (owner, decision page r5, 2026-12-01: the help
/// of 08 on the other lesson types): opens once the first time a lesson type
/// opens ([scheduleFirstHelp]), again from «؟» of the 02 pause menu
/// ([openHelp]); [withHelp] lays the overlay over the lesson's shell.
mixin LessonHelpHost<T extends StatefulWidget> on State<T> {
  /// Key saved in `HelpStore` (one per lesson type).
  String get helpType;

  /// The lesson pauses while the help is open (video, voice, timers).
  void onHelpChanged(bool open) {}

  bool helpOpen = false;

  /// Opened from the pause menu (0 = only the automatic first open).
  int _helpOpens = 0;

  /// The first time this lesson type opens: the help comes after the entry
  /// animation, unless [blocked] (the lesson ended, left, …).
  void scheduleFirstHelp({
    Duration delay = const Duration(milliseconds: 900),
    bool Function()? blocked,
  }) {
    if (!HelpStore.shouldShow(helpType)) return;
    Future<void>.delayed(delay, () {
      if (!mounted || helpOpen || (blocked?.call() ?? false)) return;
      _setHelp(true);
    });
  }

  void openHelp() {
    _helpOpens++;
    _setHelp(true);
  }

  void closeHelp() {
    HelpStore.markSeen(helpType);
    _setHelp(false);
  }

  void _setHelp(bool open) {
    setState(() => helpOpen = open);
    onHelpChanged(open);
  }

  /// `LessonShell.onSystemBack`: with the help open, Android back closes it.
  bool helpHandlesBack() => helpOpen;

  Widget withHelp(
    Widget shell,
    HelpPages pages,
    double light, {
    double nextTop = HelpMetrics.nextTop,
  }) => Stack(
    fit: StackFit.expand,
    children: [
      shell,
      if (helpOpen)
        Positioned.fill(
          child: LessonHelpOverlay(
            key: ValueKey(_helpOpens),
            pages: pages,
            light: light,
            startPage: _helpOpens > 0 ? 0 : HelpStore.startPage,
            nextTop: nextTop,
            onClose: closeHelp,
          ),
        ),
    ],
  );
}
