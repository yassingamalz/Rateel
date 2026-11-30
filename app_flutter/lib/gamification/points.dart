/// Points and levels (screen 13, achievements). One shared number for the app
/// (owner, 2026-11-27): the achievements page, and later the leaderboard, read
/// [userPoints]. Saved on the device with the progress (E2, owner 2026-11-30:
/// **starts from zero**, so the app shows what the learner really did): the
/// lessons with an end card (+N), the daily challenges (50 / 100) and the
/// badge rewards add to it through [awardPoints], which also writes the
/// ledger of the points tab (26). The old mock (511, the Angular ledger) is the
/// review aid `?demo=1` ([loadPointsDemo]).
///
/// Level maths from the Angular app (`achievement-header.component.ts`):
/// `level = 1 + floor(sqrt(points / 100))`, cap 99. The Angular «next level»
/// number was wrong (it showed 1089 at 511 points while level 4 starts at
/// 900); the owner approved the fix (2026-11-27): level L starts at
/// (L − 1)² · 100 and level L + 1 at L² · 100.
library;

import 'dart:math' as math;

import 'package:flutter/foundation.dart';

import '../practice/practice_store.dart' show PracticeStore;

/// The user's points (0 for a new learner).
final userPoints = ValueNotifier<int>(0);

/// Called after every change of the points (the progress store saves).
VoidCallback? onPointsChanged;

const maxLevel = 99;

/// Level reached with [points].
int levelOf(int points) {
  if (points <= 0) return 1;
  return math.min(1 + math.sqrt(points / 100).floor(), maxLevel);
}

/// Points at which [level] starts.
int levelStart(int level) => (level - 1) * (level - 1) * 100;

/// Points at which the level after [level] starts (null at the cap).
int? levelEnd(int level) => level >= maxLevel ? null : level * level * 100;

/// Points still missing for the next level (0 at the cap).
int pointsToNext(int points) {
  final end = levelEnd(levelOf(points));
  return end == null ? 0 : end - points;
}

/// Share (0–1) of the way through the current level; 1 at the cap.
double levelShare(int points) {
  final l = levelOf(points);
  final end = levelEnd(l);
  if (end == null) return 1;
  final start = levelStart(l);
  return ((points - start) / (end - start)).clamp(0.0, 1.0);
}

enum PointsKind { earned, bonus, spent }

/// Where the points came from: picks the activity icon of the points tab
/// (critic v1 of 13: a passed test is not a lesson).
enum ActivitySource { lesson, test, challenge, course, bonus, spent }

class PointsActivity {
  const PointsActivity(
    this.title,
    this.points,
    this.kind,
    this.day, [
    this.source,
  ]);

  final String title;

  /// Negative for [PointsKind.spent].
  final int points;
  final PointsKind kind;

  /// Day of the activity, `yyyy-mm-dd` ([PracticeStore.key]).
  final String day;
  final ActivitySource? source;

  /// Days between the activity and today (0 = today).
  int get daysAgo {
    final d = DateTime.tryParse(day);
    if (d == null) return 0;
    return math.max(0, PracticeStore.today.difference(d).inDays);
  }

  ActivitySource get from =>
      source ??
      switch (kind) {
        PointsKind.earned => ActivitySource.lesson,
        PointsKind.bonus => ActivitySource.bonus,
        PointsKind.spent => ActivitySource.spent,
      };

  Map<String, Object?> toJson() => {
    't': title,
    'p': points,
    'k': kind.name,
    'd': day,
    if (source != null) 's': source!.name,
  };

  static PointsActivity? fromJson(Object? j) {
    if (j is! Map) return null;
    final t = j['t'], p = j['p'], k = j['k'], d = j['d'], s = j['s'];
    if (t is! String || p is! num || k is! String || d is! String) return null;
    final kind = PointsKind.values.where((e) => e.name == k).firstOrNull;
    if (kind == null || DateTime.tryParse(d) == null) return null;
    return PointsActivity(
      t,
      p.toInt(),
      kind,
      d,
      ActivitySource.values.where((e) => e.name == s).firstOrNull,
    );
  }
}

/// Entries kept in the ledger (newest first).
const ledgerLimit = 100;

/// The points ledger of the points tab (26), newest first.
final pointsLedger = ValueNotifier<List<PointsActivity>>(const []);

List<PointsActivity> get pointsActivities => pointsLedger.value;

int pointsSum(PointsKind kind) => pointsActivities
    .where((a) => a.kind == kind)
    .fold(0, (s, a) => s + a.points.abs());

/// Adds [points] (negative: spent) to [userPoints] and writes the ledger.
void awardPoints(
  int points,
  String title, {
  PointsKind kind = PointsKind.earned,
  ActivitySource? source,
}) {
  if (points == 0) return;
  userPoints.value = math.max(0, userPoints.value + points);
  pointsLedger.value = [
    PointsActivity(
      title,
      points,
      kind,
      PracticeStore.key(PracticeStore.today),
      source,
    ),
    ...pointsLedger.value,
  ].take(ledgerLimit).toList();
  onPointsChanged?.call();
}

/// Lessons whose full points were already given (saved with the progress).
/// Owner 2026-11-30: full points the first time a lesson is finished, then a
/// small review bonus ([reviewPoints]), so a lesson cannot be farmed.
final pointsLessons = <String>{};

/// Points of a lesson finished again (review).
const reviewPoints = 5;

/// Points of video and reading lessons, which have no end card (owner
/// 2026-11-30: a few points, the first time only).
const watchPoints = 5;

/// Points for finishing lesson [id] worth [full]: [full] the first time,
/// then [repeat] (capped at [full]).
int lessonPoints(String id, int full, {int repeat = reviewPoints}) {
  if (full <= 0) return 0;
  if (pointsLessons.add(id)) return full;
  return math.min(repeat, full);
}

/// Ledger title of a finished lesson: «مراجعة» when it was a review.
String lessonPointsTitle(String prefix, String title, int points, int full) =>
    points < full ? 'مراجعة: $title' : '$prefix: $title';

/// Back to a new learner (settings «إعادة ضبط التقدم»).
void resetPoints() {
  userPoints.value = 0;
  pointsLedger.value = const [];
  pointsLessons.clear();
}

/// Review aid `?demo=1`: the old mock (511 points and the Angular ledger, the
/// titles are the Angular ones; days ago).
void loadPointsDemo() {
  String ago(int n) =>
      PracticeStore.key(PracticeStore.today.subtract(Duration(days: n)));
  userPoints.value = 511;
  pointsLedger.value = [
    PointsActivity('إكمال درس النون الساكنة', 40, PointsKind.earned, ago(0)),
    PointsActivity('مكافأة يومية', 25, PointsKind.bonus, ago(1)),
    PointsActivity(
      'إكمال اختبار بنجاح',
      50,
      PointsKind.earned,
      ago(2),
      ActivitySource.test,
    ),
    PointsActivity('إنجاز متتالي', 30, PointsKind.bonus, ago(3)),
    PointsActivity('فتح درس إضافي', -20, PointsKind.spent, ago(4)),
    PointsActivity(
      'إكمال تحدي الإدغام',
      45,
      PointsKind.earned,
      ago(6),
      ActivitySource.challenge,
    ),
    PointsActivity('مكافأة يومية', 25, PointsKind.bonus, ago(8)),
    PointsActivity(
      'إكمال المقرر الأساسي',
      60,
      PointsKind.earned,
      ago(11),
      ActivitySource.course,
    ),
  ];
}

/// Review aid `?points=950`: set the points at start.
void debugSetPoints(int p) => userPoints.value = p;
