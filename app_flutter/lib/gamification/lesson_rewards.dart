/// What a finished lesson gives, apart from the points a lesson page adds
/// itself (test 10 and listening 22 add theirs before the end card, 24).
/// Owner's answers of 2026-11-30 (decision page):
/// - video (07) and reading (08) lessons give [watchPoints] the first time
///   they are finished, with no end card;
/// - any finished lesson, also a repeated one, completes the open «lesson»
///   challenge of the daily path (12).
library;

import '../challenges/challenge_data.dart';
import '../lessons/lesson_data.dart';
import 'points.dart';
import 'progress_rewards.dart';

/// Called by the lessons screen (06) when [lesson] closes finished;
/// [repeated]: the lesson was already done (M10).
void lessonFinished(Lesson lesson, {bool repeated = false}) {
  if (repeated) countRepeatedLesson();
  if (lesson.type == LessonType.video || lesson.type == LessonType.read) {
    final pts = lessonPoints(lesson.id, watchPoints, repeat: 0);
    awardPoints(pts, 'درس: ${lesson.title}');
  }
  syncChallengeDay();
  final open = challengesDone.value;
  if (open < dailyChallenges.length &&
      dailyChallenges[open].kind == ChallengeKind.lesson) {
    completeOpenChallenge();
  }
}
