/// Badges (27) and achievements (13) follow the learner's real progress
/// (owner 2026-11-30: a new learner starts from zero, so they must be
/// earnable). [updateRewardsFromProgress] reads the saved progress (lessons,
/// units, courses, streak) and moves every requirement it can measure;
/// progress only goes up. Called after every saved change of the progress and
/// after a daily practice.
///
/// Requirements measured today (plan of 27, `badge_data.dart`):
/// M01 lessons done · M02 a unit completed · M03 listening lessons done ·
/// M04 course «مخارج الحروف» (2) completed · M05 lessons done in course 0 ·
/// M06 days in a row (best streak) · M08 course «النون والميم المشددتان» (1)
/// completed (Claude's reading of «أحكام النون والميم», to confirm) · M11 full
/// score in a test (counted by the test page, [countFullScoreTest]) · M12
/// courses completed. Achievements 2 (lessons done) and 3 (lessons of the
/// basic course). M07 right answers about the ghunna ([countGhunnaAnswers],
/// counted by the test and listening pages) and M10 repeated lessons
/// ([countRepeatedLesson], counted when a finished lesson closes) since
/// 2026-12-01. M09 recordings ([countRecording], counted by the recitation
/// lesson 09 for every take saved) since 2026-12-02.
library;

import 'dart:math' as math;

import '../achievements/achievement_data.dart';
import '../badges/badge_data.dart';
import '../certificates/certificate_store.dart';
import '../courses/course_data.dart';
import '../lessons/lesson_data.dart';
import '../practice/practice_store.dart';
import '../units/unit_data.dart';

/// Lessons done in [course]; [type] counts only that kind of lesson.
int lessonsDoneIn(int course, {LessonType? type, Set<String>? seen}) {
  var n = 0;
  for (final u in unitsOf(course)) {
    if (seen != null && !seen.add(u.id)) continue;
    final list = lessonsOf(u.id);
    final done = math.min(lessonsDone(u.id), list.length);
    for (var i = 0; i < done; i++) {
      if (type == null || list[i].type == type) n++;
    }
  }
  return n;
}

/// Lessons done in every course (profile 29).
int allLessonsDone() => _allLessonsDone();

int _allLessonsDone({LessonType? type}) {
  var n = 0;
  // A unit can be in two courses (short and complete path): counted once.
  final seen = <String>{};
  for (var c = 0; c < courses.length; c++) {
    n += lessonsDoneIn(c, type: type, seen: seen);
  }
  return n;
}

bool courseDone(int course) =>
    coursesProgress.isDone(course) ||
    coursesProgress.bars[course] >= 1 ||
    (unitsOf(course).isNotEmpty && courseProgressFromUnits(course) >= 1);

int _unitsDone() {
  final ids = <String>{};
  for (var c = 0; c < courses.length; c++) {
    if (unitsOf(c).isEmpty) continue;
    ids.addAll(unitsOf(c).take(unitsProgressOf(c).current).map((u) => u.id));
  }
  return ids.length;
}

void _up(int id, int value) {
  final now = badgeProgress[id] ?? 0;
  if (value > now) setBadgeProgress(id, value);
}

void _upOwn(int id, int value) {
  if (value > ownAchievementProgress(id)) setAchievementProgress(id, value);
}

void updateRewardsFromProgress() {
  final lessons = _allLessonsDone();
  final coursesDone = [
    for (var c = 0; c < courses.length; c++)
      if (courseDone(c)) c,
  ];
  _up(1, lessons);
  _up(2, _unitsDone());
  _up(3, _allLessonsDone(type: LessonType.listen));
  _up(4, coursesDone.contains(courseAt(2)) ? 1 : 0);
  _up(5, lessonsDoneIn(0));
  _up(6, PracticeStore.streak);
  // On the short path the doubled noon and meem are a course; on the complete
  // one they are two lessons of «بقية الصفات والغنة».
  final ghunna = ['book-U3.L10', 'book-U5.L1'].every(
    (id) => lessonsDone(id) > 0 && lessonsDone(id) >= lessonsOf(id).length,
  );
  _up(8, ghunna || coursesDone.contains(courseAt(1)) ? 1 : 0);
  _up(12, coursesDone.length);
  // Certificates (2026-12-02): the date of each completed course.
  for (final c in coursesDone) {
    CertificateStore.earned(courses[c].data);
  }
  _upOwn(2, lessons);
  _upOwn(3, lessonsDoneIn(0));
}

/// A test finished with every answer right (M11, achievement 4).
void countFullScoreTest() => _up(11, (badgeProgress[11] ?? 0) + 1);

/// Right answers about the ghunna (M07): a test question whose text or
/// explanation speaks of the ghunna («غنة», «الغنة», «بغنة», «غنّة»…), or a
/// question of a listening lesson that teaches the ghunna.
void countGhunnaAnswers(int right) {
  if (right > 0) _up(7, (badgeProgress[7] ?? 0) + right);
}

/// True when [text] speaks of the ghunna (M07).
bool aboutGhunna(String? text) => text != null && text.contains('غن');

/// A recitation take saved in lesson 09 (M09 «سجّل 10 تلاوات»).
void countRecording() => _up(9, (badgeProgress[9] ?? 0) + 1);

/// A lesson already done finished again (M10 «أعد 10 دروس مكتملة»).
void countRepeatedLesson() => _up(10, (badgeProgress[10] ?? 0) + 1);
