import 'package:flutter/foundation.dart';

import '../courses/course_data.dart';
import '../lessons/lesson_data.dart'
    show hasOwnLessons, introUnit, lessonsOf, setLessonsDone;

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

/// Units of course [course] (position in `courses`): one per topic of the
/// book, then the Angular units that have lessons, then the course test (the
/// Angular test unit, or a new one). The first course opens with the
/// introduction (owner, 2026-12-26).
List<Unit> unitsOf(int course) {
  if (course < 0 || course >= courses.length) return const [];
  return _unitsCache[courses[course].data] ??= _merge(courses[course]);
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

/// Units of the book by id.
final _bookUnits = {
  for (final list in _bookUnitsByCourse.values)
    for (final u in list) u.id: u,
};

/// Bank files (`assets/data/bank/course-<n>.json`) with the questions of
/// [topics]: the files keep the courses of before the map.
Set<int> bankFilesOf(List<String> topics) => {
  for (final e in _bookUnitsByCourse.entries)
    if (e.value.any((u) => topics.contains(u.id.substring('book-'.length))))
      e.key,
};

/// Angular units with lessons of their own, without the test and the old
/// videos.
List<Unit> _ownUnits(int data) => [
  for (final u in _unitsByCourse[data] ?? const <Unit>[])
    if (u.type != UnitType.test &&
        hasOwnLessons(u.id) &&
        !_removedUnits.contains(u.id))
      u,
];

/// Units not repeated in the map (they were also in the first course).
const _repeatedUnits = {2: 'pronunciation-practice'};

/// Unit ids of the old course [data] in the order before the map, for
/// progress saved without them.
List<String> oldUnitIds(int data) => data == 0
    ? _firstCourseBefore
    : [
        for (final u in _ownUnits(data)) u.id,
        for (final u in _bookUnitsByCourse[data] ?? const <Unit>[]) u.id,
        ..._testIds(data),
      ];

List<String> _testIds(int data) {
  final ids = [
    for (final u in _unitsByCourse[data] ?? const <Unit>[])
      if (u.type == UnitType.test) u.id,
  ];
  return ids.isEmpty ? ['$bookTestUnitPrefix$data'] : ids;
}

List<Unit> _merge(Course course) {
  final data = course.data;
  final tests = [
    for (final u in _unitsByCourse[data] ?? const <Unit>[])
      if (u.type == UnitType.test) u,
  ];
  return List.unmodifiable([
    if (data == 0)
      const Unit(id: introUnit, title: 'مقدمة الدورة', type: UnitType.video),
    for (final t in course.topics) _bookUnits['book-$t']!,
    // The first course has only the introduction, the lessons of the book and
    // the test: its three old Angular units are out (owner, 2026-12-26).
    if (data != 0)
      for (final u in _ownUnits(data))
        if (_repeatedUnits[data] != u.id) u,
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

/// Saved form of the units progress (`ProgressStore`): course key →
/// {current, progress, unit ids}.
Map<String, Object> unitsProgressToJson() => {
  for (final e in _progressByCourse.entries)
    '${courses[e.key].data}': {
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
    final course = courseAt(int.tryParse(key) ?? -1);
    if (course < 0 || value is! Map) return;
    final units = unitsOf(course);
    final n = units.length;
    if (n == 0) return;
    final st = CourseUnitsProgress(n);
    final saved = value['ids'];
    final old = saved is List ? saved : [for (final u in units) u.id];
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

/// Progress of a course saved before the map (its units may now be in several
/// courses): the lessons of the units passed are marked done; the units and
/// the courses follow their lessons. True when the whole course was done.
bool oldUnitsPassed(int key, Map<Object?, Object?> value) {
  final saved = value['ids'];
  final ids = saved is List ? saved : oldUnitIds(key);
  final c = value['current'];
  final passed = c is num ? c.toInt().clamp(0, ids.length) : 0;
  for (final id in ids.take(passed)) {
    if (id is String) setLessonsDone(id, lessonsOf(id).length);
  }
  final all = passed > 0 && passed == ids.length;
  // The introduction came later: a finished course does not ask for it.
  if (all && key == 0) setLessonsDone(introUnit, lessonsOf(introUnit).length);
  return all;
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
