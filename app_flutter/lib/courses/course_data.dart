import 'dart:math' as math;

import 'package:flutter/foundation.dart';

/// Set by the lesson flow when the last lesson of a course is finished (the
/// lesson, unit and course screens then close back to the courses screen,
/// which plays the completion sequence). Index into [courses].
final courseCompleted = ValueNotifier<int?>(null);

/// Course card style (owner, 2026-11-21): illustrated card with the `emblem`
/// art as a translucent background (default). Review aid: `?cards=gold|green|
/// abstract|emblem`, `?cards=classic` = the reference-03 card.
String? cardArtSet = 'emblem';

/// The 12 courses, from the Angular app (`src/assets/data/courses.json`).
/// Progress always starts at 0 (owner, 2026-11-20).
class Course {
  const Course({
    required this.data,
    required this.title,
    required this.description,
    this.icon,
    this.locked = true,
    this.progress = 0,
  });

  /// Stable index of the course in the data files (units, bank
  /// `course-<data>.json`, card art `course_<data+1>`): the order on screen
  /// can change without moving them (owner r5: «لام التعريف» second).
  final int data;

  final String title;
  final String description;

  /// Course icon from the shared library (`assets/ui/courses/`, ASSETS.md).
  final String? icon;
  final bool locked;
  final double progress;
}

const courses = <Course>[
  Course(
    data: 0,
    icon: 'assets/ui/courses/course_01.webp',
    title: 'أساسيات التجويد',
    description: 'المبادئ الأساسية للتجويد وقواعد التلاوة الصحيحة للمبتدئين',
    locked: false,
  ),
  // «لام التعريف» right after the basics (owner, decision page r5).
  Course(
    data: 12,
    title: 'لام التعريف',
    description: 'اللام القمرية واللام الشمسية: متى تظهر ومتى تدغم',
  ),
  Course(
    data: 1,
    icon: 'assets/ui/courses/course_02.svg',
    title: 'النون والميم المشددتان',
    description:
        'دراسة متعمقة لأحكام النون والميم المشددتين في التلاوة القرآنية',
  ),
  Course(
    data: 2,
    icon: 'assets/ui/courses/course_03.svg',
    title: 'مخارج الحروف',
    description: 'دورة متخصصة في مخارج الحروف العربية وصفاتها',
  ),
  Course(
    data: 3,
    icon: 'assets/ui/courses/course_04.svg',
    title: 'النون الساكنة والتنوين',
    description: 'دراسة شاملة لأحكام النون الساكنة والتنوين',
  ),
  Course(
    data: 4,
    icon: 'assets/ui/courses/course_05.svg',
    title: 'الميم الساكنة',
    description: 'تعمق في أحكام الميم الساكنة وتطبيقاتها',
  ),
  Course(
    data: 5,
    icon: 'assets/ui/courses/course_06.svg',
    title: 'المد الطبيعي',
    description: 'أساسيات المد الطبيعي وقواعده الأساسية',
  ),
  Course(
    data: 6,
    icon: 'assets/ui/courses/course_07.svg',
    title: 'المد الفرعي',
    description: 'دراسة أنواع المد الفرعي وتطبيقاته',
  ),
  Course(
    data: 7,
    icon: 'assets/ui/courses/course_08.svg',
    title: 'مد البدل',
    description: 'فهم وتطبيق أحكام مد البدل في التلاوة',
  ),
  Course(
    data: 8,
    icon: 'assets/ui/courses/course_09.svg',
    title: 'المد العارض للسكون',
    description: 'دراسة المد العارض للسكون وأحكامه',
  ),
  Course(
    data: 9,
    icon: 'assets/ui/courses/course_10.svg',
    title: 'المد اللازم',
    description: 'تعمق في دراسة أنواع المد اللازم',
  ),
  Course(
    data: 10,
    icon: 'assets/ui/courses/course_11.svg',
    title: 'القلقلة',
    description: 'دراسة أحكام القلقلة وتطبيقاتها في التلاوة',
  ),
  Course(
    data: 11,
    icon: 'assets/ui/courses/course_12.svg',
    title: 'تجويد متقدم',
    description: 'موضوعات متقدمة في علم التجويد والتلاوة المتميزة',
  ),
  // New courses for the bank topics without a course (owner, decision page
  // r4, 2026-11-30; card art from the owner, prompts in
  // `docs/flutter/prompts/03-courses/images-v2-new-courses.txt`).
  Course(
    data: 13,
    title: 'رسم المصحف',
    description: 'تطور كتابة المصحف والفرق بين الرسم العثماني والإملائي',
  ),
  Course(
    data: 14,
    title: 'حفظ القرآن الكريم',
    description: 'أدوات الحفظ وأركانه والأمور المعينة عليه',
  ),
];

/// Position on screen of the course with data index [data].
int courseAt(int data) => courses.indexWhere((c) => c.data == data);

/// Order of the saved progress: 1 = before «لام التعريف» moved second
/// (data order), 2 = today's order ([courses]).
const courseOrderVersion = 2;

/// Position today of the course saved at [i] in the order of [version].
int migrateCourseIndex(int i, int version) =>
    version >= courseOrderVersion || i < 0 || i >= courses.length
    ? i
    : courseAt(i);

/// Index of «تجويد متقدم», the course suggested for the advanced level.
final advancedCourse = courseAt(11);

/// Progress of the courses path (saved on the device, `ProgressStore`): the
/// course in progress ([current]; the ones before it are completed, the ones
/// after it locked) and the bar of each course as last shown.
class CoursesProgress {
  CoursesProgress()
    : current = math.max(0, courses.indexWhere((c) => c.locked) - 1),
      bars = [for (final c in courses) c.progress];

  int current;
  final List<double> bars;

  /// Course open beside the path, suggested by the level of the first start
  /// (screen 30; owner, decision page r3: intermediate → course 4,
  /// advanced → course 12; only that one opens, the ones before it stay on
  /// the normal path). Null: none, or already reached by the path.
  int? suggested;

  bool isOpen(int i) => i <= current || i == suggested;
}

/// Course suggested for a level of the first start (0 beginner, 1
/// intermediate, 2 advanced).
int? suggestedCourseFor(int level) => switch (level) {
  1 => courseAt(3), // «النون الساكنة والتنوين»
  2 => advancedCourse,
  _ => null,
};

CoursesProgress coursesProgress = CoursesProgress();

/// Settings «إعادة ضبط التقدم»: back to the first course at 0.
void resetCoursesProgress() => coursesProgress = CoursesProgress();
