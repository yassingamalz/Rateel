import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/core/review.dart';
import 'package:rateel/courses/course_data.dart';
import 'package:rateel/lessons/lesson_data.dart';
import 'package:rateel/lessons/reading_data.dart';
import 'package:rateel/lessons/question_bank.dart';
import 'package:rateel/lessons/test_data.dart';
import 'package:rateel/units/unit_data.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  // Owner 2026-12-02: the bank questions are connected in every build for
  // now (drafts included), the «مسودة» mark only in review builds.
  test('assessment units get a bank test lesson in every build', () {
    reviewBuild = false;
    final l = lessonsOf('noon-meem-assessment');
    expect(l.single.id, '${bankLessonPrefix}1');
    expect(l.single.type, LessonType.test);
    expect(
      lessonsOf(introUnit).any((e) => e.id.startsWith(bankLessonPrefix)),
      isFalse,
    );
  });

  test('a bank test: 10 drafts, new ones on the next attempt', () async {
    reviewBuild = true;
    resetBankHistory();
    final a = (await TestContent.load('${bankLessonPrefix}3'))!;
    expect(a.questions.length, 10);
    expect(a.drafts.length, 10);
    expect(a.passingScore, 70);
    final b = (await TestContent.load('${bankLessonPrefix}3'))!;
    expect(
      a.questions
          .map((q) => q.id)
          .toSet()
          .intersection(b.questions.map((q) => q.id).toSet()),
      isEmpty,
    );
    reviewBuild = false;
    final c = (await TestContent.load('${bankLessonPrefix}3'))!;
    expect(c.questions.length, 10);
    expect(c.drafts, isEmpty);
  });

  test('book units: every course with book topics, two lessons each', () async {
    reviewBuild = false;
    final ids = {
      for (var c = 0; c < courses.length; c++)
        for (final u in unitsOf(c))
          if (u.id.startsWith('book-U')) u.id,
    };
    expect(ids.length, 66);
    final l = lessonsOf('book-U5.L7');
    expect(l.map((e) => e.type), [LessonType.read, LessonType.test]);
    final r = (await ReadingContent.load(l.first.id))!;
    expect(r.verses.length, greaterThan(9));
    resetBankHistory();
    final t = (await TestContent.load(l.last.id))!;
    // The script's 2 questions, then 7 of the bank's 41 for U5.L7.
    expect(t.questions.length, 9);
    // A course that had no units gets the book units and a test unit last.
    final makharij = courseAt(2);
    expect(unitsOf(makharij).last.type, UnitType.test);
    expect(
      lessonsOf(unitsOf(makharij).last.id).single.id,
      '${bankLessonPrefix}2',
    );
  });
}
