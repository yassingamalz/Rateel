import 'package:flutter/foundation.dart';

import '../courses/course_data.dart';
import '../lessons/lesson_data.dart' show hasOwnLessons, introUnit, lessonsOf, setLessonsDone;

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
/// one for courses that had none). In the first course the introduction and the
/// book units come first, the Angular ones after them, without the old videos
/// (owner, 2026-12-26). Empty Angular units («قريبًا») are dropped.
List<Unit> unitsOf(int course) {
  if (course < 0 || course >= courses.length) return const [];
  final data = courses[course].data;
  return _unitsCache[data] ??= _merge(data);
}

final _unitsCache = <int, List<Unit>>{};

/// The old videos of the first unit: two no longer exist on YouTube, one is
/// about something else.
const _removedUnits = {'intro-tajweed'};

/// Units of the first course before 2026-12-26, for progress saved without
/// the unit ids.
const _firstCourseBefore = [
  'intro-tajweed',
  'quran-recitation-basics',
  'pronunciation-practice',
  'tajweed-rules-overview',
  'book-U0.L1',
  'book-U0.L2',
  'book-U0.L3',
  'book-U0.L4',
  'book-U0.L5',
  'assessment-fundamentals',
];

List<Unit> _merge(int data) {
  final angular = _unitsByCourse[data] ?? const <Unit>[];
  final book = _bookUnitsByCourse[data];
  if (book == null) return angular;
  final tests = [
    for (final u in angular)
      if (u.type == UnitType.test) u,
  ];
  final own = [
    for (final u in angular)
      if (u.type != UnitType.test &&
          hasOwnLessons(u.id) &&
          !_removedUnits.contains(u.id))
        u,
  ];
  return List.unmodifiable([
    if (data == 0) ...[
      const Unit(id: introUnit, title: 'مقدمة الدورة', type: UnitType.video),
      ...book,
      ...own,
    ] else ...[
      ...own,
      ...book,
    ],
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
    '${e.key}': {
      'current': e.value.current,
      'progress': e.value.progress,
      'ids': [for (final u in unitsOf(e.key)) u.id],
    },
};

/// Restores [unitsProgressToJson], fitted to the units in the data today: the
/// progress follows the units by id; a course that was complete stays complete.
/// Call it after the lessons are restored (the lessons of a completed unit are
/// marked done, so that the path passes it by itself).
void unitsProgressFromJson(Map<String, dynamic> json) {
  _progressByCourse.clear();
  json.forEach((key, value) {
    final course = int.tryParse(key);
    if (course == null || value is! Map) return;
    final units = unitsOf(course);
    final n = units.length;
    if (n == 0) return;
    final st = CourseUnitsProgress(n);
    final saved = value['ids'];
    final old = saved is List
        ? saved
        : courses[course].data == 0
        ? _firstCourseBefore
        : [for (final u in units) u.id];
    final c = value['current'];
    final passed = c is num ? c.toInt().clamp(0, old.length) : 0;
    final progress = value['progress'];
    for (var i = 0; i < n; i++) {
      final j = old.indexOf(units[i].id);
      if (j < 0) continue;
      if (j < passed) {
        setLessonsDone(units[i].id, lessonsOf(units[i].id).length);
      }
      final v = progress is List && j < progress.length ? progress[j] : null;
      if (v is num) st.progress[i] = v.toDouble().clamp(0.0, 1.0);
    }
    if (passed > 0 && passed == old.length) {
      st.current = n;
    } else {
      final done = old.take(passed).toSet();
      final first = units.indexWhere((u) => !done.contains(u.id));
      st.current = first < 0 ? n : first;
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
