/// What a finished lesson gives, apart from the points a lesson page adds
/// itself (test 10 and listening 22 add theirs before the end card, 24).
/// Owner's answers of 2026-11-30 (decision page):
/// - video (07) and reading (08) lessons give [watchPoints] the first time
///   they are finished, with no end card;
/// - any finished lesson, also a repeated one, completes the open «lesson»
///   challenge of the daily path (12);
/// - a finished recitation lesson (09) completes the open «recitation»
///   challenge (E5, 2026-12-02).
library;

import '../challenges/challenge_data.dart';
import '../lessons/lesson_data.dart';
import '../lessons/recitation_data.dart';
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
  if (open >= dailyChallenges.length) return;
  final kind = dailyChallenges[open].kind;
  if (kind == ChallengeKind.lesson ||
      (kind == ChallengeKind.recitation && isRecitationLesson(lesson))) {
    completeOpenChallenge();
  }
}

/// A practice lesson with the recitation page (09).
bool isRecitationLesson(Lesson lesson) =>
    lesson.type == LessonType.practice &&
    RecitationContent.lessons.contains(lesson.id);

/// The recitation lesson opened by the «recitation» challenge of 12 (E5):
/// the first one in the data, with its position in its unit.
({Lesson lesson, int index, int count, bool done})? challengeRecitation() {
  for (final id in RecitationContent.lessons) {
    final unit = unitOfLesson(id);
    if (unit == null) continue;
    final list = lessonsOf(unit);
    final k = list.indexWhere((l) => l.id == id);
    if (k < 0) continue;
    return (
      lesson: list[k],
      index: k + 1,
      count: list.length,
      done: k < lessonsDone(unit),
    );
  }
  return null;
}
