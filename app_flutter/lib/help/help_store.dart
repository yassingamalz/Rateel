import 'package:shared_preferences/shared_preferences.dart';

/// Screen 28: which lesson types already showed their help overlay (owner,
/// 2026-11-27: shown the first time each lesson type opens, then remembered).
/// Saved on the device; nothing is shown until [load] ran (widget tests).
class HelpStore {
  HelpStore._();

  static const _key = 'help.seen.v1';
  static final _seen = <String>{};
  static SharedPreferences? _prefs;
  static bool _loaded = false;

  /// Review aid `?help=1`: the overlay opens every time and nothing is saved.
  static bool force = false;

  /// Review aid `?helpPage=n`: the overlay opens on page n (0-based).
  static int startPage = 0;

  static Future<void> load() async {
    try {
      final p = _prefs = await SharedPreferences.getInstance().timeout(
        const Duration(seconds: 2),
      );
      _seen.addAll(p.getStringList(_key) ?? const []);
      _loaded = true;
    } catch (_) {}
  }

  /// True when the help of [lessonType] should open by itself.
  static bool shouldShow(String lessonType) =>
      force || (_loaded && !_seen.contains(lessonType));

  static void markSeen(String lessonType) {
    if (force || !_seen.add(lessonType)) return;
    _prefs?.setStringList(_key, _seen.toList());
  }

  /// Reset (settings 23, «reset progress»): every help opens again.
  static Future<void> clear() async {
    _seen.clear();
    try {
      await _prefs?.remove(_key);
    } catch (_) {}
  }
}
