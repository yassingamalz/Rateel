import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/core/app_settings.dart';
import 'package:rateel/core/progress_store.dart';
import 'package:rateel/lessons/lesson_data.dart';
import 'package:rateel/units/unit_data.dart';

List<LessonType> _types(String unit) => [
  for (final l in lessonsOf(unit)) l.type,
];

void main() {
  setUp(() {
    AppSettings.resetProgress();
    contentNow = DateTime.utc(2026, 12, 27);
  });
  tearDown(() => contentNow = DateTime.now());

  const full = [LessonType.video, LessonType.read, LessonType.test];
  const plain = [LessonType.read, LessonType.test];

  test('the first course starts with the introduction and the new lessons', () {
    final ids = [for (final u in unitsOf(0)) u.id];
    expect(ids, [
      introUnit,
      for (var k = 1; k <= 5; k++) 'book-U0.L$k',
      'assessment-fundamentals',
    ]);
    expect(lessonsOf(introUnit).single.sections, [0]);
    for (var k = 1; k <= 5; k++) {
      expect(_types('book-U0.L$k'), full);
      expect(lessonsOf('book-U0.L$k')[1].optional, isTrue);
    }
    expect(unitOfLesson('video-U0.L3'), 'book-U0.L3');
    expect(unitOfLesson('video-U0.L0'), introUnit);
  });

  test('a scheduled video appears by itself after its publication', () {
    expect(_types('book-U1.L2'), plain);
    expect(lessonsOf('book-U1.L2').first.optional, isFalse);
    contentNow = DateTime.utc(2026, 12, 28, 16, 1);
    expect(_types('book-U1.L2'), full);
    expect(_types('book-U1.L3'), plain);
  });

  test('progress follows a video that became public', () {
    setLessonsDone('book-U1.L2', 2); // reading and questions
    setLessonsDone('book-U1.L3', 1); // reading only
    final saved = ProgressStore.snapshot();
    contentNow = DateTime.utc(2027, 1, 1);
    ProgressStore.restore(saved);
    expect(lessonsDone('book-U1.L2'), 3);
    expect(lessonsDone('book-U1.L3'), 0);
  });

  test('progress saved before the units moved follows its units', () {
    // Old order: the 4 Angular units done, U0.L1 in progress.
    ProgressStore.restore({
      'units': {
        '0': {
          'current': 4,
          'progress': [1, 1, 1, 1, 0.5],
        },
      },
      'lessons': {'book-U0.L1': 1, 'intro-tajweed': 3},
    });
    final st = unitsProgressOf(0);
    expect(unitsOf(0)[st.current].id, introUnit);
    // Inside one of the old units taken out: on to the test.
    ProgressStore.restore({
      'units': {
        '0': {
          'current': 7,
          'progress': <double>[],
          'ids': [
            introUnit,
            for (var k = 1; k <= 5; k++) 'book-U0.L$k',
            'quran-recitation-basics',
            'pronunciation-practice',
            'tajweed-rules-overview',
            'assessment-fundamentals',
          ],
        },
      },
    });
    final after = unitsProgressOf(0);
    expect(unitsOf(0)[after.current].id, 'assessment-fundamentals');
    // A course that was complete stays complete.
    ProgressStore.restore({
      'units': {
        '0': {'current': 10, 'progress': List.filled(10, 1)},
      },
    });
    expect(courseProgressFromUnits(0), 1);
  });
}
