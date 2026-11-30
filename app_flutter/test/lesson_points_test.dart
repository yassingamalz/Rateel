import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/challenges/challenge_data.dart';
import 'package:rateel/gamification/lesson_rewards.dart';
import 'package:rateel/gamification/points.dart';
import 'package:rateel/lessons/lesson_data.dart';

void main() {
  tearDown(() {
    resetPoints();
    challengesDone.value = 0;
  });

  test(
    'full points the first time, a review bonus after (owner 2026-11-30)',
    () {
      expect(lessonPoints('t1', 40), 40);
      expect(lessonPoints('t1', 40), reviewPoints);
      expect(lessonPoints('t2', 3), 3);
      expect(lessonPoints('t2', 3), 3); // capped at the lesson's points
      expect(lessonPointsTitle('اختبار', 'س', 5, 40), 'مراجعة: س');
      expect(lessonPointsTitle('اختبار', 'س', 40, 40), 'اختبار: س');
    },
  );

  test('video +5 once and the open lesson challenge completes', () {
    const v = Lesson(
      id: 'v1',
      title: 'فيديو',
      description: '',
      type: LessonType.video,
      minutes: 1,
    );
    expect(dailyChallenges.first.kind, ChallengeKind.lesson);
    lessonFinished(v);
    expect(userPoints.value, watchPoints + dailyChallenges.first.points);
    expect(challengesDone.value, 1);
    final before = userPoints.value;
    lessonFinished(v); // repeat: no points, the open challenge is not a lesson
    expect(userPoints.value, before);
  });
}
