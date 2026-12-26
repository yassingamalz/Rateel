import '../lessons/question_bank.dart';

import 'dart:convert';

import 'package:shared_preferences/shared_preferences.dart';

import '../badges/badge_data.dart';
import '../challenges/challenge_data.dart';
import '../courses/course_data.dart';
import '../gamification/points.dart';
import '../lessons/lesson_data.dart';
import '../units/unit_data.dart';
import 'review.dart';
import '../gamification/progress_rewards.dart';
import '../achievements/achievement_data.dart';

/// The learner's progress saved on the device (owner, 2026-11-27): the course
/// in progress and the course bars, the units of every course, the lessons
/// done in every unit. One JSON value in shared_preferences, written after
/// every change ([save]) and read once during startup ([load]), before the
/// courses screen is built. Failures of the storage are ignored: the app keeps
/// working in memory, as before.
///
/// Also saved (E2, owner 2026-11-30): the points and their ledger, the
/// badges' progress, today's daily challenges (with their day: a new path at
/// midnight). The streak is saved by `PracticeStore`. Not saved yet (mock
/// data, `SCREENS.md`): the leaderboard.
class ProgressStore {
  ProgressStore._();

  static const _key = 'progress.v1';
  static SharedPreferences? _prefs;

  /// A review link sets the progress itself (`?units=`, `?lessons=`, …): the
  /// saved progress is then neither read nor overwritten.
  static bool _review = false;

  static const _reviewKeys = {
    'complete',
    'units',
    'unit',
    'completeUnit',
    'lessons',
    'lessonDone',
    'completeLesson',
    'openLesson',
    'points',
    'pointsTo',
    'chalDone',
    'earn',
    'demo',
  };

  static Future<void> load() async {
    onPointsChanged = save;
    onBadgesChanged = save;
    onChallengesChanged = save;
    _review = reviewParams.keys.any(_reviewKeys.contains);
    if (_review) return;
    try {
      final p = _prefs = await SharedPreferences.getInstance().timeout(
        const Duration(seconds: 2),
      );
      final raw = p.getString(_key);
      if (raw == null) return;
      restore(jsonDecode(raw) as Map<String, dynamic>);
    } catch (_) {}
    // Progress made before the badges followed it counts too.
    updateRewardsFromProgress();
  }

  /// The progress as saved (also used by the tests).
  static Map<String, Object> snapshot() => {
    'order': courseOrderVersion,
    'course': coursesProgress.current,
    'suggested': ?coursesProgress.suggested,
    'bars': coursesProgress.bars,
    'units': unitsProgressToJson(),
    'lessons': lessonsDoneToJson(),
    'lessonIds': lessonIdsToJson(),
    'points': userPoints.value,
    'ledger': [for (final a in pointsLedger.value) a.toJson()],
    'pointLessons': pointsLessons.toList(),
    'badges': badgesToJson(),
    'celebrate': celebrationsToJson(),
    'achievements': achievementsToJson(),
    'challenges': challengesToJson(),
    'bank': bankHistoryToJson(),
  };

  /// Applies a [snapshot], fitted to the courses, units and lessons in the
  /// data today; values that do not fit are dropped.
  static void restore(Map<String, dynamic> json) {
    final cp = CoursesProgress();
    // Progress saved before «لام التعريف» moved second (owner r5): course
    // positions are moved to today's order (a course now placed before the
    // saved one counts as passed, as on the path).
    final order = json['order'];
    final version = order is num ? order.toInt() : 1;
    int at(int i) => migrateCourseIndex(i, version);
    final course = json['course'];
    if (course is num) {
      cp.current = at(course.toInt()).clamp(0, courses.length - 1);
    }
    final sg = json['suggested'];
    if (sg is num) {
      final v = at(sg.toInt());
      if (v > cp.current && v < courses.length) cp.suggested = v;
    }
    final bars = json['bars'];
    if (bars is List) {
      for (var i = 0; i < cp.bars.length && i < bars.length; i++) {
        final v = bars[i];
        final j = at(i);
        if (v is num && j >= 0) cp.bars[j] = v.toDouble().clamp(0.0, 1.0);
      }
    }
    coursesProgress = cp;
    // Lessons first: the units mark the lessons of a completed unit done.
    final lessons = json['lessons'];
    lessonsDoneFromJson(
      lessons is Map<String, dynamic> ? lessons : const {},
      json['lessonIds'],
    );
    final units = json['units'];
    unitsProgressFromJson(
      units is Map<String, dynamic>
          ? {
              for (final e in units.entries)
                '${at(int.tryParse(e.key) ?? -1)}': e.value,
            }
          : const {},
    );
    final points = json['points'];
    userPoints.value = points is num ? points.toInt().clamp(0, 1 << 30) : 0;
    final ledger = json['ledger'];
    pointsLedger.value = [
      if (ledger is List)
        for (final e in ledger.take(ledgerLimit)) ?PointsActivity.fromJson(e),
    ];
    // Lessons that already gave their full points; progress saved before
    // this list existed counts every lesson done (no second full award).
    final pl = json['pointLessons'];
    pointsLessons
      ..clear()
      ..addAll(pl is List ? pl.whereType<String>() : _doneLessonIds());
    final b = json['badges'];
    badgesFromJson(b is Map<String, dynamic> ? b : const {});
    final cel = json['celebrate'];
    celebrationsFromJson(cel is Map<String, dynamic> ? cel : const {});
    final ach = json['achievements'];
    achievementsFromJson(ach is Map<String, dynamic> ? ach : const {});
    final bk = json['bank'];
    bankHistoryFromJson(bk is Map<String, dynamic> ? bk : const {});
    final ch = json['challenges'];
    challengesFromJson(ch is Map<String, dynamic> ? ch : const {});
    _finishInterrupted();
  }

  /// Ids of the lessons done in every unit of the data.
  static Iterable<String> _doneLessonIds() sync* {
    for (var c = 0; c < courses.length; c++) {
      for (final u in unitsOf(c)) {
        final list = lessonsOf(u.id);
        final n = lessonsDone(u.id).clamp(0, list.length);
        for (var i = 0; i < n; i++) {
          yield list[i].id;
        }
      }
    }
  }

  /// The app was closed during a completion sequence (the lessons are saved
  /// first, then the unit, then the course): a unit whose lessons are all
  /// done counts as completed; a course whose units are all done plays its
  /// completion on the courses screen at start.
  static void _finishInterrupted() {
    for (var c = 0; c < courses.length; c++) {
      final list = unitsOf(c);
      if (list.isEmpty) continue;
      final st = unitsProgressOf(c);
      while (st.current < list.length) {
        final id = list[st.current].id;
        final n = lessonsOf(id).length;
        if (n == 0 || lessonsDone(id) < n) break;
        st.progress[st.current] = 1;
        st.current++;
      }
    }
    final i = coursesProgress.current;
    if (unitsOf(i).isEmpty || courseProgressFromUnits(i) < 1) return;
    if (coursesProgress.bars[i] < 1) {
      courseCompleted.value = i;
    } else if (i < courses.length - 1) {
      // Closed while the light ran to the next course.
      coursesProgress.current = i + 1;
    }
  }

  static void save() {
    // Badges and achievements follow the progress (they may save again).
    if (!_updating) {
      _updating = true;
      updateRewardsFromProgress();
      _updating = false;
    }
    if (_review) return;
    _prefs?.setString(_key, jsonEncode(snapshot()));
  }

  /// Settings «إعادة ضبط التقدم».
  static bool _updating = false;

  static void clear() {
    if (_review) return;
    _prefs?.remove(_key);
  }
}
