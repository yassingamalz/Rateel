import 'dart:convert';
import 'dart:math' as math;

import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/core/app_settings.dart';
import 'package:rateel/core/progress_store.dart';
import 'package:rateel/badges/badge_data.dart';
import 'package:rateel/challenges/challenge_data.dart';
import 'package:rateel/courses/course_data.dart';
import 'package:rateel/gamification/points.dart';
import 'package:rateel/gamification/progress_rewards.dart';
import 'package:rateel/practice/practice_store.dart';
import 'package:rateel/lessons/lesson_data.dart';
import 'package:rateel/units/unit_data.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  setUp(() {
    AppSettings.resetProgress();
    courseCompleted.value = null;
  });

  test('progress survives a save and a restore (JSON)', () {
    final unit0 = unitsOf(0)[0].id;
    coursesProgress.current = 1;
    coursesProgress.bars[0] = 1;
    coursesProgress.bars[1] = 0.25;
    unitsProgressOf(2).current = 1;
    unitsProgressOf(2).progress[1] = 0.5;
    setLessonsDone(unit0, 2);

    final raw = jsonEncode(ProgressStore.snapshot());
    AppSettings.resetProgress();
    expect(coursesProgress.current, 0);
    expect(lessonsDone(unit0), 0);

    ProgressStore.restore(jsonDecode(raw) as Map<String, dynamic>);
    expect(coursesProgress.current, 1);
    expect(coursesProgress.bars[0], 1);
    expect(coursesProgress.bars[1], 0.25);
    expect(unitsProgressOf(2).current, 1);
    expect(unitsProgressOf(2).progress[1], 0.5);
    expect(lessonsDone(unit0), 2);
  });

  test(
    'progress saved before «لام التعريف» moved second follows its course',
    () {
      ProgressStore.restore({
        'course': 1, // «النون والميم المشددتان» in the old order
        'suggested': 3,
        'bars': [1, 0.5, 0, 0.25],
        'units': {
          '1': {
            'current': 1,
            'progress': [1, 0.5],
          },
        },
      });
      expect(courses[coursesProgress.current].title, 'النون والميم المشددتان');
      expect(
        courses[coursesProgress.suggested!].title,
        'النون الساكنة والتنوين',
      );
      expect(coursesProgress.bars[0], 1);
      expect(coursesProgress.bars[2], 0.5);
      expect(coursesProgress.bars[4], 0.25);
      expect(unitsProgressOf(2).current, 1);
      expect(unitsProgressOf(2).progress[1], 0.5);
      expect(ProgressStore.snapshot()['order'], courseOrderVersion);
    },
  );

  test('saved values that no longer fit the data are dropped or clamped', () {
    final unit0 = unitsOf(0)[0].id;
    ProgressStore.restore({
      'course': 99,
      'bars': [2, -1, 'x'],
      'units': {
        '0': {
          'current': 99,
          'progress': [0.5],
        },
        'nope': {'current': 1},
      },
      'lessons': {unit0: 99, 'no-such-unit': 3},
    });
    expect(coursesProgress.current, courses.length - 1);
    expect(coursesProgress.bars[0], 1);
    expect(coursesProgress.bars[1], 0);
    expect(unitsProgressOf(0).current, unitsOf(0).length);
    expect(lessonsDone(unit0), lessonsOf(unit0).length);
    expect(lessonsDone('no-such-unit'), 0);
  });

  test('a unit whose lessons are all done counts as completed', () {
    final unit0 = unitsOf(0)[0].id;
    final n = lessonsOf(unit0).length;
    expect(n, greaterThan(0));
    ProgressStore.restore({
      'lessons': {unit0: n},
    });
    expect(unitsProgressOf(0).current, 1);
    expect(unitsProgressOf(0).progress[0], 1);
  });

  test('reset clears the saved progress too', () async {
    SharedPreferences.setMockInitialValues({
      'progress.v1': jsonEncode({'order': courseOrderVersion, 'course': 1}),
    });
    await ProgressStore.load();
    expect(coursesProgress.current, 1);
    AppSettings.resetProgress();
    expect(coursesProgress.current, 0);
    final p = await SharedPreferences.getInstance();
    expect(p.getString('progress.v1'), isNull);
  });

  test('E2: a new learner starts at 0 points, 0 badges, no challenge', () {
    expect(userPoints.value, 0);
    expect(pointsActivities, isEmpty);
    expect(earnedBadgeCount.value, 0);
    expect(challengesDone.value, 0);
  });

  test('E2: points, ledger, badges and challenges survive save + restore', () {
    awardPoints(40, 'درس: تجربة');
    setBadgeProgress(2, 1); // «خاتم الوحدة»: earned, +100
    completeOpenChallenge(); // +50
    expect(userPoints.value, 190);
    expect(earnedBadgeCount.value, 1);
    expect(pointsActivities.length, 3);
    expect(pointsActivities.first.source, ActivitySource.challenge);
    expect(pointsSum(PointsKind.bonus), 100);

    final raw = jsonEncode(ProgressStore.snapshot());
    AppSettings.resetProgress();
    expect(userPoints.value, 0);
    expect(earnedBadgeCount.value, 0);
    expect(challengesDone.value, 0);

    ProgressStore.restore(jsonDecode(raw) as Map<String, dynamic>);
    expect(userPoints.value, 190);
    expect(pointsActivities.length, 3);
    expect(pointsActivities.last.title, 'درس: تجربة');
    expect(pointsActivities.last.daysAgo, 0);
    expect(earnedBadgeCount.value, 1);
    expect(isEarned(badges[1]), isTrue);
    expect(challengesDone.value, 1);
  });

  test('E2: a badge reward is paid once; 5K and 1K became 500', () {
    expect(badges.firstWhere((b) => b.id == 5).rewardPoints, 500);
    expect(badges.firstWhere((b) => b.id == 8).rewardPoints, 500);
    setBadgeProgress(1, 5);
    setBadgeProgress(1, 5);
    expect(userPoints.value, 50);
  });

  test('E2: the challenges of another day start again (midnight)', () {
    final yesterday = PracticeStore.key(
      PracticeStore.today.subtract(const Duration(days: 1)),
    );
    ProgressStore.restore({
      'challenges': {'day': yesterday, 'done': 4},
    });
    expect(challengesDone.value, 0);
    expect(challengesDay, PracticeStore.key(PracticeStore.today));
    ProgressStore.restore({
      'challenges': {'day': PracticeStore.key(PracticeStore.today), 'done': 4},
    });
    expect(challengesDone.value, 4);
    // Still open after midnight: the next check starts a new path.
    challengesDay = yesterday;
    syncChallengeDay();
    expect(challengesDone.value, 0);
  });

  test('badges and achievements follow the real progress (from zero)', () {
    final unit0 = unitsOf(0)[0].id;
    final n = lessonsOf(unit0).length;
    setLessonsDone(unit0, n);
    updateRewardsFromProgress();
    expect(badgeProgress[1], math.min(n, 5));
    expect(badgeProgress[5], n);
    // Celebrated on 27 later; the reward is paid once.
    if (n >= 5) {
      expect(isEarned(badges[0]), isTrue);
      expect(badgeCelebrations.containsKey(1), isTrue);
      final p = userPoints.value;
      updateRewardsFromProgress();
      expect(userPoints.value, p);
    }
    // Restored from the saved JSON with the pending celebration.
    final raw = jsonEncode(ProgressStore.snapshot());
    AppSettings.resetProgress();
    expect(badgeProgress[1], 0);
    expect(badgeCelebrations, isEmpty);
    ProgressStore.restore(jsonDecode(raw) as Map<String, dynamic>);
    expect(badgeProgress[1], math.min(n, 5));
  });

  test('a full-score test counts for M11', () {
    countFullScoreTest();
    countFullScoreTest();
    expect(badgeProgress[11], 2);
  });
}
