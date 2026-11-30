import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/core/progress_store.dart';
import 'package:rateel/courses/course_data.dart';

void main() {
  test('level of 30 → suggested course, open beside the path, saved', () {
    expect(suggestedCourseFor(0), isNull);
    expect(suggestedCourseFor(1), 3);
    expect(suggestedCourseFor(2), advancedCourse);
    expect(courses[advancedCourse].title, 'تجويد متقدم');
    resetCoursesProgress();
    coursesProgress.suggested = 3;
    expect(coursesProgress.isOpen(0), isTrue);
    expect(coursesProgress.isOpen(1), isFalse);
    expect(coursesProgress.isOpen(3), isTrue);
    final saved = ProgressStore.snapshot();
    resetCoursesProgress();
    ProgressStore.restore(Map<String, dynamic>.from(saved));
    expect(coursesProgress.suggested, 3);
    resetCoursesProgress();
    expect(coursesProgress.suggested, isNull);
  });
}
