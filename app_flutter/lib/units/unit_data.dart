import 'package:flutter/foundation.dart';

import '../courses/course_data.dart';
import '../lessons/lesson_data.dart' show hasOwnLessons;

part 'unit_data_book.dart';
part 'unit_data_gen.dart';

/// Unit types used in the data (`src/assets/data/units/*.json`).
enum UnitType { video, reading, practice, test }

class Unit {
  const Unit({required this.id, required this.title, required this.type});

  final String id;
  final String title;
  final UnitType type;
}

/// Units of course [course] (position in `courses`; the data is keyed by
/// `Course.data`). Empty for courses that have no units file yet: the screen
/// shows «قريبًا».
///
/// The book lessons (owner, 2026-12-02, `docs/content/CURRICULUM-MAP.md`):
/// the Angular units that have lessons come first, then one unit per book
/// topic of the course, then the course test (the Angular test unit, or a new
/// one for courses that had none). Empty Angular units («قريبًا») are dropped.
List<Unit> unitsOf(int course) {
  if (course < 0 || course >= courses.length) return const [];
  final data = courses[course].data;
  return _unitsCache[data] ??= _merge(data);
}

final _unitsCache = <int, List<Unit>>{};

List<Unit> _merge(int data) {
  final angular = _unitsByCourse[data] ?? const <Unit>[];
  final book = _bookUnitsByCourse[data];
  if (book == null) return angular;
  final tests = [
    for (final u in angular)
      if (u.type == UnitType.test) u,
  ];
  return List.unmodifiable([
    for (final u in angular)
      if (u.type != UnitType.test && hasOwnLessons(u.id)) u,
    ...book,
    if (tests.isEmpty)
      Unit(
        id: '$bookTestUnitPrefix$data',
        title: 'اختبار المسار',
        type: UnitType.test,
      )
    else
      ...tests,
  ]);
}

/// Id prefix of the test unit added to a course that had none.
const bookTestUnitPrefix = 'book-test-';

/// Progress of the units of one course, kept for the session (the real
/// storage comes with the lesson flow). The unit at [current] is in progress,
/// the ones before it are completed, the ones after it locked.
/// Progress always starts at 0 (owner, 2026-11-20).
class CourseUnitsProgress {
  CourseUnitsProgress(int count) : progress = List.filled(count, 0.0);

  int current = 0;
  final List<double> progress;
}

final _progressByCourse = <int, CourseUnitsProgress>{};

/// Settings «إعادة ضبط التقدم»: every course back to its first unit at 0.
void resetUnitsProgress() => _progressByCourse.clear();

/// Saved form of the units progress (`ProgressStore`): course index →
/// {current, progress}.
Map<String, Object> unitsProgressToJson() => {
  for (final e in _progressByCourse.entries)
    '${e.key}': {'current': e.value.current, 'progress': e.value.progress},
};

/// Restores [unitsProgressToJson], fitted to the units in the data today.
void unitsProgressFromJson(Map<String, dynamic> json) {
  _progressByCourse.clear();
  json.forEach((key, value) {
    final course = int.tryParse(key);
    if (course == null || value is! Map) return;
    final n = unitsOf(course).length;
    if (n == 0) return;
    final st = CourseUnitsProgress(n);
    final current = value['current'];
    if (current is num) st.current = current.toInt().clamp(0, n);
    final progress = value['progress'];
    if (progress is List) {
      for (var i = 0; i < n && i < progress.length; i++) {
        final v = progress[i];
        if (v is num) st.progress[i] = v.toDouble().clamp(0.0, 1.0);
      }
    }
    _progressByCourse[course] = st;
  });
}

CourseUnitsProgress unitsProgressOf(int course) => _progressByCourse
    .putIfAbsent(course, () => CourseUnitsProgress(unitsOf(course).length));

/// Set by the lesson flow when the last lesson of a unit is finished (the
/// lesson screens then close back to the units screen, which plays the unit
/// completion). Index into [unitsOf] of the open course.
final unitCompleted = ValueNotifier<int?>(null);

/// Progress of course [course] from its units (owner, 2026-11-22: one shared
/// progress): completed units plus the share of the unit in progress.
/// Courses without units keep 0.
double courseProgressFromUnits(int course) {
  final n = unitsOf(course).length;
  if (n == 0) return 0;
  final st = unitsProgressOf(course);
  final done = st.current.clamp(0, n);
  final partial = st.current < n ? st.progress[st.current] : 0.0;
  return (done + partial) / n;
}

/// Padlock size in u on locked units (reference 6.6u; owner: larger).
double lockSize = 9.0;
