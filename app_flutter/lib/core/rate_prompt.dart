import 'package:shared_preferences/shared_preferences.dart';

/// «Rate the app» (owner 2026-12-02, missing screens): asked once, on the end
/// card (24) of the third finished lesson, never during a lesson. Saved on
/// the device; nothing is asked until [load] ran (widget tests).
///
/// PLACEHOLDER (owner: «mettili per ora come placeholder», BACKLOG): the
/// button «قيّم التطبيق» opens nothing until the store page exists.
class RatePrompt {
  RatePrompt._();

  static const _endsKey = 'rate.ends.v1';
  static const _askedKey = 'rate.asked.v1';

  /// End cards shown before asking.
  static const askAt = 3;

  static SharedPreferences? _prefs;
  static bool _loaded = false;
  static int _ends = 0;
  static bool _asked = false;

  /// Review aid `?rate=1`: asked on every end card, nothing saved.
  static bool force = false;

  static Future<void> load() async {
    try {
      final p = _prefs = await SharedPreferences.getInstance().timeout(
        const Duration(seconds: 2),
      );
      _ends = p.getInt(_endsKey) ?? 0;
      _asked = p.getBool(_askedKey) ?? false;
      _loaded = true;
    } catch (_) {}
  }

  /// Called when an end card opens; true when this one should ask.
  static bool countEnd() {
    if (force) return true;
    if (!_loaded || _asked) return false;
    _ends++;
    _prefs?.setInt(_endsKey, _ends);
    return _ends >= askAt;
  }

  /// The question was shown (either answer): never again.
  static void markAsked() {
    if (force) return;
    _asked = true;
    _prefs?.setBool(_askedKey, true);
  }
}
