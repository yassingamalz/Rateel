import 'package:material_ui/material_ui.dart';

import '../core/progress_store.dart';
import '../core/user_profile.dart';
import '../courses/course_data.dart';
import '../lessons/lesson_data.dart';
import '../lessons/practice_part.dart';
import '../lessons/test_data.dart';
import '../lessons/test_lesson_page.dart';

/// Placement test (owner 2026-12-02, missing screens): after the first start,
/// a learner who chose «متوسط» or «متقدم» may answer 10 short questions of the
/// first four courses of the path (3 + 3 + 2 + 2, from the question bank);
/// every course whose questions are all right — in path order, until the
/// first one that is not — opens, so the learner starts where they stand.
/// The level follows the result. Built with the 10 test page (practice mode,
/// no own end card) and the cards of 30.
class Placement {
  Placement._();

  /// Questions per course, path order.
  static const perCourse = [3, 3, 2, 2];

  /// Set when a placement result was applied: the level's suggested course
  /// (main.dart) is then not added.
  static bool applied = false;

  /// Review aid `?placement=intro|result&placementKnown=2`.
  static String? reviewStep;
  static int reviewKnown = 2;
}

/// The outcome: questions right / asked and the courses known in a row.
class PlacementResult {
  const PlacementResult(this.right, this.total, this.known);

  final int right;
  final int total;

  /// Courses known from the start of the path (0–4).
  final int known;

  /// Level that the result means (0 مبتدئ, 1 متوسط, 2 متقدم).
  int get level => known == 0 ? 0 : (known <= 2 ? 1 : 2);
}

/// Runs the test over [context]; null when the learner left it.
Future<PlacementResult?> runPlacement(BuildContext context) async {
  final parts = <(int, List<TestQuestion>)>[];
  for (var i = 0; i < Placement.perCourse.length; i++) {
    final t = await TestContent.loadBank(
      courses[i].data,
      count: Placement.perCourse[i],
    );
    if (t != null && t.questions.isNotEmpty) parts.add((i, t.questions));
  }
  if (parts.isEmpty || !context.mounted) return null;
  final content = TestContent(
    title: 'اختبار تحديد المستوى',
    description: 'أسئلة قصيرة من المسارات الأولى',
    passingScore: 0,
    questions: [for (final (_, qs) in parts) ...qs],
  );
  final part =
      PracticePart(
          offset: 0,
          total: content.questions.length,
          title: 'اختبار تحديد المستوى',
          test: content,
        )
        ..keepMistakes = false
        ..scored = false
        ..reveal = false;
  const lesson = Lesson(
    id: 'placement',
    title: 'اختبار تحديد المستوى',
    description: '',
    type: LessonType.test,
    minutes: 5,
  );
  final ok = await Navigator.of(context).push<bool>(
    PageRouteBuilder<bool>(
      transitionDuration: const Duration(milliseconds: 350),
      reverseTransitionDuration: const Duration(milliseconds: 250),
      pageBuilder: (context, a, b) => Material(
        color: Colors.transparent,
        child: TestLessonPage(
          lesson: lesson,
          index: 1,
          count: 1,
          practice: part,
        ),
      ),
      transitionsBuilder: (context, a, b, child) =>
          FadeTransition(opacity: a, child: child),
    ),
  );
  if (ok != true) return null;
  var known = 0;
  for (final (i, qs) in parts) {
    if (i != known) break;
    if (qs.every((q) => part.results[q.id] == true)) {
      known++;
    } else {
      break;
    }
  }
  return PlacementResult(part.right, part.count, known);
}

/// Opens the known courses (the path continues from the first unknown one)
/// and sets the level.
void applyPlacement(PlacementResult r) {
  Placement.applied = true;
  UserProfile.level.value = r.level;
  UserProfile.save();
  for (var i = 0; i < r.known && i < courses.length; i++) {
    coursesProgress.complete(i);
    coursesProgress.bars[i] = 1;
  }
  coursesProgress.suggested = null;
  ProgressStore.save();
}
