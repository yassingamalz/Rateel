import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/badges/badge_data.dart';
import 'package:rateel/gamification/lesson_rewards.dart';
import 'package:rateel/gamification/progress_rewards.dart';
import 'package:rateel/lessons/lesson_data.dart';

void main() {
  setUp(() => badgesFromJson(const {}));

  test('M07 counts right answers about the ghunna', () {
    expect(aboutGhunna('ما حكم النون المشددة؟ الغنة'), isTrue);
    expect(aboutGhunna('ما هو الإظهار؟'), isFalse);
    expect(aboutGhunna(null), isFalse);
    countGhunnaAnswers(3);
    countGhunnaAnswers(0);
    countGhunnaAnswers(2);
    expect(badgeProgress[7], 5);
  });

  test('M10 counts a finished lesson that was already done', () {
    const l = Lesson(
      id: 'm10-test',
      title: 't',
      description: '',
      type: LessonType.practice,
      minutes: 1,
    );
    lessonFinished(l);
    expect(badgeProgress[10] ?? 0, 0);
    lessonFinished(l, repeated: true);
    lessonFinished(l, repeated: true);
    expect(badgeProgress[10], 2);
  });
}
