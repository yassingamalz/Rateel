import 'dart:convert';
import 'dart:ui';

import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/core/app_settings.dart';
import 'package:rateel/core/progress_store.dart';
import 'package:rateel/courses/course_data.dart';
import 'package:rateel/courses/course_map.dart';
import 'package:rateel/lessons/lesson_data.dart';
import 'package:rateel/lessons/test_data.dart';
import 'package:rateel/units/unit_data.dart';

/// The map of two paths (owner, 2026-12-26).
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  int at(int key) => courseAt(key);
  void done(List<int> keys) {
    for (final k in keys) {
      coursesProgress.complete(at(k));
    }
  }

  setUp(() {
    AppSettings.resetProgress();
    courseCompleted.value = null;
    shortPathReady = () => true;
  });
  tearDown(() => shortPathReady = () => false);

  test('the complete path has the 66 lessons in the order of the book', () {
    final topics = [
      for (final c in courses)
        if (c.lane != CourseLane.short) ...c.topics,
    ];
    expect(topics.length, 66);
    (int, int) key(String t) {
      final m = RegExp(r'U(\d+)\.L(\d+)').firstMatch(t)!;
      return (int.parse(m[1]!), int.parse(m[2]!));
    }

    for (var i = 1; i < topics.length; i++) {
      final (u0, l0) = key(topics[i - 1]);
      final (u1, l1) = key(topics[i]);
      expect(u1 > u0 || (u1 == u0 && l1 == l0 + 1), isTrue, reason: topics[i]);
    }
    for (final c in courses) {
      expect(c.topics.length, inInclusiveRange(1, 6), reason: c.title);
    }
    // The levels only go up along the map.
    for (var i = 1; i < courses.length; i++) {
      expect(courses[i].level.index >= courses[i - 1].level.index, isTrue);
    }
  });

  test('the basics open both paths, one of them opens the meeting point', () {
    expect(coursesProgress.current, 0);
    expect(coursesProgress.isOpen(at(15)), isFalse);
    done([0]);
    expect(coursesProgress.isOpen(at(15)), isTrue);
    expect(coursesProgress.isOpen(at(1)), isTrue);
    expect(coursesProgress.isOpen(meetingCourse), isFalse);
    // Without a choice the complete path goes on.
    expect(coursesProgress.current, at(15));
    done([1]);
    expect(coursesProgress.isOpen(meetingCourse), isTrue);
    expect(coursesProgress.current, meetingCourse);
  });

  test('the short path stays closed until its videos are there', () {
    shortPathReady = shortPathHasVideos;
    done([0]);
    expect(coursesProgress.isOpen(at(1)), isFalse);
    expect(coursesProgress.isOpen(at(15)), isTrue);
  });

  test('the lessons passed over come back after the tajweed', () {
    done([0, 1, 3, 4, 5, 6, 7, 18, 19, 20]);
    expect(coursesProgress.current, lastTajweedCourse);
    done([21]);
    // The writing of the mushaf waits for the skipped courses.
    expect(coursesProgress.isOpen(at(13)), isFalse);
    expect(coursesProgress.skipped, [at(15), at(2), at(16), at(17)]);
    expect(coursesProgress.current, at(15));
    done([15]);
    expect(coursesProgress.current, at(2));
    done([2, 16, 17]);
    expect(coursesProgress.isOpen(at(13)), isTrue);
    expect(coursesProgress.current, at(13));
    done([13, 14]);
    expect(coursesProgress.current, courses.length - 1);
  });

  test('on the complete path the short course is never asked for', () {
    done([0, 15, 2, 16, 17]);
    expect(coursesProgress.current, meetingCourse);
    done([3, 4, 5, 6, 7, 18, 19, 20, 21]);
    expect(coursesProgress.skipped, isEmpty);
    expect(coursesProgress.current, at(13));
  });

  test('a higher level at the start: the earlier courses come back too', () {
    coursesProgress.suggested = suggestedCourseFor(1);
    expect(coursesProgress.current, meetingCourse);
    done([3]);
    expect(coursesProgress.suggested, isNull);
    expect(coursesProgress.current, at(4));
    done([4, 5, 6, 7, 18, 19, 20, 21]);
    expect(coursesProgress.current, 0);
  });

  test('the map survives a save and a restore', () {
    done([0, 1]);
    coursesProgress.last = 3;
    coursesProgress.bars[meetingCourse] = 0.4;
    final raw = jsonEncode(ProgressStore.snapshot());
    AppSettings.resetProgress();
    ProgressStore.restore(jsonDecode(raw) as Map<String, dynamic>);
    expect(coursesProgress.done, {0, 1});
    expect(coursesProgress.current, meetingCourse);
    expect(coursesProgress.bars[meetingCourse], 0.4);
  });

  test('old makharij progress goes to the courses it was split into', () {
    final ids = [
      'pronunciation-practice',
      for (final k in [15, 2]) ...[
        for (final t in courses[at(k)].topics) 'book-$t',
      ],
    ];
    ProgressStore.restore({
      'order': 2,
      'course': 3,
      'units': {
        '3': {'current': 6, 'progress': <double>[], 'ids': ids},
      },
    });
    expect(coursesProgress.isDone(0), isTrue);
    // Letters: three lessons done, the test left.
    expect(unitsProgressOf(at(15)).current, 3);
    expect(unitsProgressOf(at(2)).current, 2);
    // The learner goes on where they were: the test of the letters.
    expect(coursesProgress.current, at(15));
  });

  test('every course has its units and a test from the bank', () async {
    for (var i = 0; i < courses.length; i++) {
      final units = unitsOf(i);
      expect(units.last.type, UnitType.test, reason: courses[i].title);
      expect(
        units.map((u) => u.id),
        containsAll(courses[i].topics.map((t) => 'book-$t')),
      );
      final t = await TestContent.loadBank(courses[i].data);
      expect(t?.questions.length, 10, reason: courses[i].title);
    }
  });

  test('the cards of the map do not touch each other', () {
    for (var a = 0; a < courses.length; a++) {
      for (var b = a + 1; b < courses.length; b++) {
        final dx = (CourseMap.xOf(a) - CourseMap.xOf(b)).abs();
        final dy = (CourseMap.yOf(a) - CourseMap.yOf(b)).abs();
        expect(
          dx >= CourseMap.cardW + 8 || dy >= CourseMap.cardH + 8,
          isTrue,
          reason: '${courses[a].title} / ${courses[b].title}',
        );
      }
      expect(CourseMap.xOf(a) + CourseMap.cardW / 2 < CourseMap.width, isTrue);
    }
  });

  test('the decorations touch no card and no name', () {
    for (final t in CourseMap.titles) {
      expect(t.bottom < CourseMap.sceneryTop, isTrue);
    }
    for (final r in CourseMap.crescents) {
      for (var i = 0; i < courses.length; i++) {
        final card = Rect.fromCenter(
          center: Offset(CourseMap.xOf(i), CourseMap.yOf(i)),
          width: CourseMap.cardW,
          height: CourseMap.cardH,
        );
        expect(r.overlaps(card), isFalse, reason: '$r ${courses[i].title}');
      }
      for (final t in CourseMap.titles) {
        expect(r.overlaps(t), isFalse, reason: '$r');
      }
      // The gates and the flags are written above the way.
      for (final x in [
        CourseMap.gateIntermediate,
        CourseMap.gateAdvanced,
        CourseMap.shortEnd,
        CourseMap.tajweedEnd,
      ]) {
        final sign = Rect.fromLTRB(x - 16, 31, x + 16, 60);
        expect(r.overlaps(sign), isFalse, reason: '$r');
      }
    }
  });
}
