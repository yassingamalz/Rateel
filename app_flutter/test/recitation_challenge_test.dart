import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/badges/badge_data.dart';
import 'package:rateel/challenges/challenge_data.dart';
import 'package:rateel/gamification/lesson_rewards.dart';
import 'package:rateel/gamification/points.dart';
import 'package:rateel/gamification/progress_rewards.dart';
import 'package:rateel/lessons/lesson_data.dart';

/// E5 and M09 (2026-12-02): the «recitation» challenge of 12 opens the
/// recitation lesson 09 and finishing it completes the challenge; every take
/// saved moves the badge M09.
void main() {
  tearDown(() {
    resetPoints();
    challengesDone.value = 0;
  });

  test('the challenge finds the recitation lesson of 09', () {
    final r = challengeRecitation();
    expect(r, isNotNull);
    expect(r!.lesson.id, 'practical-lesson-1');
    expect(isRecitationLesson(r.lesson), isTrue);
    expect(r.index, greaterThanOrEqualTo(1));
  });

  test(
    'a finished recitation lesson completes the open recitation challenge',
    () {
      final i = dailyChallenges.indexWhere(
        (c) => c.kind == ChallengeKind.recitation,
      );
      challengesDone.value = i;
      challengesDay = null;
      syncChallengeDay();
      challengesDone.value = i;
      lessonFinished(challengeRecitation()!.lesson);
      expect(challengesDone.value, i + 1);
    },
  );

  test('a non-recitation lesson does not complete it', () {
    final i = dailyChallenges.indexWhere(
      (c) => c.kind == ChallengeKind.recitation,
    );
    syncChallengeDay();
    challengesDone.value = i;
    lessonFinished(
      const Lesson(
        id: 'v1',
        title: 'فيديو',
        description: '',
        type: LessonType.video,
        minutes: 1,
      ),
    );
    expect(challengesDone.value, i);
  });

  test('each take moves M09', () {
    final before = badgeProgress[9] ?? 0;
    countRecording();
    countRecording();
    expect(badgeProgress[9], before + 2);
  });
}
