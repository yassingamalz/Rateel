import 'dart:convert';

import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../lessons/test_data.dart';

/// Mistakes review (owner 2026-12-02, missing screens): every test question
/// answered wrong (10, bank tests, the rules part of 31) is kept, oldest
/// first, and comes back in the daily practice (31, part «أخطاء») until it is
/// answered right. Saved on the device as the whole question, so that it
/// comes back also when its lesson is not open. Listening questions (22) are
/// not kept yet (BACKLOG).
class MistakesStore {
  MistakesStore._();

  static const _key = 'mistakes.v1';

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
    } catch (_) {}
    count.value = _list.length;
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
    count.value = _list.length;
    _save();
  }

  /// The questions of today's review (oldest first).
  static List<TestQuestion> session() => _list.take(perSession).toList();

  /// Settings «إعادة ضبط التقدم».
  static void clear() {
    _list.clear();
    count.value = 0;
    _save();
  }

  /// Review aid `?mistakes=3`: that many questions of [from] as mistakes.
  static void debugSeed(List<TestQuestion> from) {
    _list
      ..clear()
      ..addAll(from);
    count.value = _list.length;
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
