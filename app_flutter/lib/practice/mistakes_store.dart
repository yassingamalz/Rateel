import 'dart:convert';
import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../lessons/listening_data.dart';
import '../lessons/test_data.dart';

/// Mistakes review (owner 2026-12-02, missing screens): every test question
/// answered wrong (10, bank tests, the rules part of 31) is kept, oldest
/// first, and comes back in the daily practice (31, part «أخطاء») until it is
/// answered right. Saved on the device as the whole question, so that it
/// comes back also when its lesson is not open. Listening questions (22, the
/// listening part of 31) are kept too (2026-12-02), as a key (ayah, asked
/// word, prompt) found again in the listening data; the «find the word»
/// pages of the rule lessons are not kept (BACKLOG).
class MistakesStore {
  MistakesStore._();

  static const _key = 'mistakes.v1';
  static const _listenKey = 'mistakes.listen.v1';

  /// Listening questions of one session.
  static const listenPerSession = 2;

  /// Listening mistakes: `ayahId|word|prompt`, oldest first.
  static final _listen = <String>[];

  static String listenKey(ListenQuestion q) =>
      '${q.ayah.id}|${q.word}|${q.prompt}';

  /// Kept at most (the oldest go first).
  static const max = 40;

  /// Questions of one session.
  static const perSession = 3;

  static SharedPreferences? _prefs;
  static final _list = <TestQuestion>[];

  /// Number of kept mistakes (the 31 tile «أخطاء» shows when > 0).
  static final count = ValueNotifier<int>(0);

  static Future<void> load() async {
    try {
      final p = _prefs = await SharedPreferences.getInstance().timeout(
        const Duration(seconds: 2),
      );
      final raw = p.getString(_key);
      _list.clear();
      if (raw != null) {
        for (final j in jsonDecode(raw) as List) {
          final q = _fromJson(j as Map<String, dynamic>);
          if (q != null) _list.add(q);
        }
      }
      _listen
        ..clear()
        ..addAll(p.getStringList(_listenKey) ?? const []);
    } catch (_) {}
    _count();
  }

  static void _count() => count.value = _list.length + _listen.length;

  /// Questions of today's review (the 31 tile «أخطاء»).
  static int get sessionCount =>
      math.min(_list.length, perSession) +
      math.min(_listen.length, listenPerSession);

  /// A listening question was answered: wrong → kept, right → removed.
  static void answeredListen(ListenQuestion q, bool right) {
    final k = listenKey(q);
    final had = _listen.contains(k);
    if (right == !had) return;
    if (right) {
      _listen.remove(k);
    } else {
      _listen.add(k);
      while (_listen.length > max) {
        _listen.removeAt(0);
      }
    }
    _count();
    try {
      _prefs?.setStringList(_listenKey, List.of(_listen));
    } catch (_) {}
  }

  /// Today's listening review: the kept keys found in [pool] (oldest first).
  static List<ListenQuestion> listenSession(Iterable<ListenQuestion> pool) {
    final byKey = {for (final q in pool) listenKey(q): q};
    return [
      for (final k in _listen)
        if (byKey[k] != null) byKey[k]!,
    ].take(listenPerSession).toList();
  }

  /// Review aid `?mistakes=3`: listening mistakes from [from] as well.
  static void debugSeedListen(List<ListenQuestion> from) {
    _listen
      ..clear()
      ..addAll(from.map(listenKey));
    _count();
  }

  /// A test question was answered: wrong → kept, right → removed.
  static void answered(TestQuestion q, bool right) {
    final i = _list.indexWhere((e) => e.id == q.id && e.text == q.text);
    if (right) {
      if (i < 0) return;
      _list.removeAt(i);
    } else {
      if (i >= 0) return;
      _list.add(q);
      while (_list.length > max) {
        _list.removeAt(0);
      }
    }
    _count();
    _save();
  }

  /// The questions of today's review (oldest first).
  static List<TestQuestion> session() => _list.take(perSession).toList();

  /// Settings «إعادة ضبط التقدم».
  static void clear() {
    _list.clear();
    _listen.clear();
    count.value = 0;
    _save();
    try {
      _prefs?.remove(_listenKey);
    } catch (_) {}
  }

  /// Review aid `?mistakes=3`: that many questions of [from] as mistakes.
  static void debugSeed(List<TestQuestion> from) {
    _list
      ..clear()
      ..addAll(from);
    _count();
  }

  static void _save() {
    try {
      _prefs?.setString(_key, jsonEncode([for (final q in _list) _toJson(q)]));
    } catch (_) {}
  }

  static Map<String, Object?> _toJson(TestQuestion q) => {
    'id': q.id,
    'text': q.text,
    'type': q.type.name,
    'options': [
      for (final o in q.options) [o.id, o.text],
    ],
    'correct': q.correct,
    'explanation': q.explanation,
    'hint': q.hint,
  };

  static TestQuestion? _fromJson(Map<String, dynamic> j) {
    try {
      return TestQuestion(
        id: j['id'] as String,
        text: j['text'] as String,
        type: QuestionType.values.byName(j['type'] as String),
        options: [
          for (final o in j['options'] as List)
            TestOption((o as List)[0] as String, o[1] as String),
        ],
        correct: [for (final c in j['correct'] as List) c as String],
        explanation: j['explanation'] as String?,
        hint: j['hint'] as String?,
      );
    } catch (_) {
      return null;
    }
  }
}
