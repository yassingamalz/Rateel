import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/core/progress_store.dart';
import 'package:rateel/courses/course_data.dart';

void main() {
  test('level of 30 → suggested course, open beside the path, saved', () {
    expect(suggestedCourseFor(0), isNull);
    final nunSakina = courseAt(3);
    expect(courses[nunSakina].title, 'النون الساكنة والتنوين');
    expect(suggestedCourseFor(1), nunSakina);
    expect(suggestedCourseFor(2), advancedCourse);
    expect(courses[advancedCourse].title, 'الحركات والساكنان');
    resetCoursesProgress();
    coursesProgress.suggested = nunSakina;
    expect(coursesProgress.isOpen(0), isTrue);
    expect(coursesProgress.isOpen(1), isFalse);
    expect(coursesProgress.isOpen(nunSakina), isTrue);
    final saved = ProgressStore.snapshot();
    resetCoursesProgress();
    ProgressStore.restore(Map<String, dynamic>.from(saved));
    expect(coursesProgress.suggested, nunSakina);
    resetCoursesProgress();
    expect(coursesProgress.suggested, isNull);
  });
}
