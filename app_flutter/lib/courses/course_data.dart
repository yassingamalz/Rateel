import 'package:flutter/foundation.dart';

/// Set by the lesson flow when the last lesson of a course is finished (the
/// lesson, unit and course screens then close back to the courses screen,
/// which plays the completion sequence). Index into [courses].
final courseCompleted = ValueNotifier<int?>(null);

/// Course card style (owner, 2026-11-21): illustrated card with the `emblem`
/// art as a translucent background (default). Review aid: `?cards=gold|green|
/// abstract|emblem`, `?cards=classic` = the reference-03 card.
String? cardArtSet = 'emblem';

/// Levels of the path (owner, 2026-12-26): the map shows where each begins.
enum CourseLevel {
  beginner('مبتدئ'),
  intermediate('متوسط'),
  advanced('متقدم');

  const CourseLevel(this.label);
  final String label;
}

/// The two ways of the beginner level, after the common basics (owner,
/// 2026-12-26): the complete path (letters, articulation, qualities) and the
/// short one (straight to the rules). They meet at the noon sakinah.
enum CourseLane { common, complete, short }

/// The courses of the map, in the order of the book (owner, 2026-12-26:
/// lessons 1–66, as on YouTube, in short courses of 1–6 lessons).
class Course {
  const Course({
    required this.data,
    required this.title,
    required this.description,
    required this.topics,
    this.level = CourseLevel.beginner,
    this.lane = CourseLane.common,
    this.lessons = '',
    this.icon,
    int? art,
    this.locked = true,
    this.progress = 0,
  }) : art = art ?? data + 1;

  /// Stable key of the course in the saved progress, the certificates and the
  /// ids of its test: the order on screen can change without moving it.
  final int data;

  final String title;
  final String description;

  /// Topics of the book taught here (`book-<topic>` units), in order.
  final List<String> topics;
  final CourseLevel level;
  final CourseLane lane;

  /// «الدروس 6–8»: the lesson numbers of the book and of YouTube.
  final String lessons;

  /// Course icon from the shared library (`assets/ui/courses/`, ASSETS.md).
  final String? icon;

  /// Number of the card art (`course_art/<set>/course_<art>.webp`).
  final int art;
  final bool locked;
  final double progress;
}

const courses = <Course>[
  Course(
    data: 0,
    icon: 'assets/ui/courses/course_01.webp',
    title: 'أساسيات التجويد',
    description: 'المبادئ الأساسية للتجويد وقواعد التلاوة الصحيحة للمبتدئين',
    lessons: 'الدروس 1–5',
    topics: ['U0.L1', 'U0.L2', 'U0.L3', 'U0.L4', 'U0.L5'],
    locked: false,
  ),
  Course(
    data: 15,
    art: 14,
    title: 'الحروف والصوت',
    description: 'الحروف العربية وأعضاء النطق وكيف يحدث الصوت',
    lessons: 'الدروس 6–8',
    lane: CourseLane.complete,
    topics: ['U1.L1', 'U1.L2', 'U1.L3'],
  ),
  Course(
    data: 2,
    icon: 'assets/ui/courses/course_03.svg',
    title: 'مخارج الحروف',
    description: 'من أين يخرج كل حرف من الحروف العربية',
    lessons: 'الدروس 9–14',
    lane: CourseLane.complete,
    topics: ['U2.L1', 'U2.L2', 'U2.L3', 'U2.L4', 'U2.L5', 'U2.L6'],
  ),
  Course(
    data: 16,
    art: 11,
    title: 'الصفات ذات الضد',
    description: 'الهمس والجهر والشدة والرخاوة وما يقابلها',
    lessons: 'الدروس 15–20',
    lane: CourseLane.complete,
    topics: ['U3.L1', 'U3.L2', 'U3.L3', 'U3.L4', 'U3.L5', 'U3.L6'],
  ),
  Course(
    data: 17,
    art: 13,
    title: 'بقية الصفات والغنة',
    description: 'القلقلة والتكرير والغنة، والأخطاء الشائعة في النطق',
    lessons: 'الدروس 21–26',
    lane: CourseLane.complete,
    topics: ['U3.L7', 'U3.L8', 'U3.L9', 'U3.L10', 'U4.L1', 'U5.L1'],
  ),
  Course(
    data: 1,
    icon: 'assets/ui/courses/course_02.svg',
    title: 'النون والميم المشددتان',
    description:
        'دراسة متعمقة لأحكام النون والميم المشددتين في التلاوة القرآنية',
    lessons: 'الدرسان 24 و26',
    lane: CourseLane.short,
    topics: ['U3.L10', 'U5.L1'],
  ),
  Course(
    data: 3,
    icon: 'assets/ui/courses/course_04.svg',
    title: 'النون الساكنة والتنوين',
    description: 'دراسة شاملة لأحكام النون الساكنة والتنوين',
    lessons: 'الدروس 27–32',
    level: CourseLevel.intermediate,
    topics: ['U5.L2', 'U5.L3', 'U5.L4', 'U5.L5', 'U5.L6', 'U5.L7'],
  ),
  Course(
    data: 4,
    icon: 'assets/ui/courses/course_05.svg',
    title: 'الميم الساكنة',
    description: 'تعمق في أحكام الميم الساكنة وتطبيقاتها',
    lessons: 'الدروس 33–37',
    level: CourseLevel.intermediate,
    topics: ['U5.L8', 'U5.L9', 'U5.L10', 'U5.L11', 'U5.L12'],
  ),
  Course(
    data: 5,
    icon: 'assets/ui/courses/course_06.svg',
    title: 'المد الطبيعي',
    description: 'أساسيات المد الطبيعي وقواعده الأساسية',
    lessons: 'الدرس 38',
    level: CourseLevel.intermediate,
    topics: ['U6.L1'],
  ),
  Course(
    data: 6,
    icon: 'assets/ui/courses/course_07.svg',
    title: 'المد الفرعي',
    description: 'المد المتصل والمنفصل والعارض للسكون واللازم',
    lessons: 'الدروس 39–42',
    level: CourseLevel.intermediate,
    topics: ['U6.L2', 'U6.L3', 'U6.L4', 'U6.L5'],
  ),
  Course(
    data: 7,
    icon: 'assets/ui/courses/course_08.svg',
    title: 'مدود أخرى',
    description: 'مد البدل واللين والصلة والعوض',
    lessons: 'الدروس 43–46',
    level: CourseLevel.intermediate,
    topics: ['U6.L6', 'U6.L7', 'U6.L8', 'U6.L9'],
  ),
  Course(
    data: 18,
    art: 9,
    title: 'الحركات والساكنان',
    description: 'إتمام الحركات والتقاء الساكنين في كلمة وفي كلمتين',
    lessons: 'الدروس 47–49',
    level: CourseLevel.advanced,
    topics: ['U7.L1', 'U7.L2', 'U7.L3'],
  ),
  Course(
    data: 19,
    art: 12,
    title: 'أحكام خاصة برواية حفص',
    description: 'التسهيل والإمالة والنبر وكلمات لها وضع خاص',
    lessons: 'الدروس 50–53',
    level: CourseLevel.advanced,
    topics: ['U8.L1', 'U8.L2', 'U8.L3', 'U8.L4'],
  ),
  Course(
    data: 20,
    art: 10,
    title: 'الوقف والابتداء',
    description: 'أنواع الوقف وعلاماته، والابتداء، والروم والإشمام',
    lessons: 'الدروس 54–57',
    level: CourseLevel.advanced,
    topics: ['U9.L1', 'U9.L2', 'U9.L3', 'U9.L4'],
  ),
  Course(
    data: 21,
    art: 14,
    title: 'الألفات والهمزات',
    description: 'الألفات السبعة وهمزة الوصل وهمزة القطع',
    lessons: 'الدروس 58–60',
    level: CourseLevel.advanced,
    topics: ['U10.L1', 'U10.L2', 'U10.L3'],
  ),
  Course(
    data: 13,
    title: 'رسم المصحف',
    description: 'تطور كتابة المصحف والفرق بين الرسم العثماني والإملائي',
    lessons: 'الدرسان 61–62',
    level: CourseLevel.advanced,
    topics: ['U11.L1', 'U11.L2'],
  ),
  Course(
    data: 14,
    title: 'حفظ القرآن الكريم',
    description: 'أدوات الحفظ وأركانه والأمور المعينة عليه',
    lessons: 'الدروس 63–66',
    level: CourseLevel.advanced,
    topics: ['U12.L1', 'U12.L2', 'U12.L3', 'U12.L4'],
  ),
];

/// Position on screen of the course with key [data] (−1: no longer there).
int courseAt(int data) => courses.indexWhere((c) => c.data == data);

/// Form of the saved progress: 1 = by position, before «لام التعريف» moved
/// second (key order), 2 = by position with «لام التعريف» second, 3 = by key,
/// the map of two paths (2026-12-26).
const courseOrderVersion = 3;

/// Keys of the courses by position in the order 2.
const _order2 = [0, 12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14];

/// Key of the course saved at position [i] in the old order [version] (1, 2).
int? oldCourseKey(int i, int version) => i < 0 || i >= _order2.length
    ? null
    : version == 1
    ? i
    : _order2[i];

/// Courses of today that hold the topics of the old course [key] (the long
/// ones were split).
List<int> coursesOfOldKey(int key) => switch (key) {
  2 => const [15, 2, 16, 17],
  11 => const [18, 19, 20, 21],
  8 || 9 || 10 || 12 => const [],
  _ => [key],
};

/// Where the short path rejoins the complete one.
final meetingCourse = courseAt(3);

/// Last course about the tajweed itself: the lessons skipped on the way come
/// back after it, before the writing of the mushaf and the memorisation
/// (owner, 2026-12-26).
final lastTajweedCourse = courseAt(21);

/// First course of the advanced level, suggested for the advanced learner.
final advancedCourse = courses.indexWhere(
  (c) => c.level == CourseLevel.advanced,
);

/// Whether the short path is open: only when all its lessons have their video
/// (owner, 2026-12-26). Set by the lesson data; a review build can force it.
bool Function() shortPathReady = () => false;

/// Progress of the map (saved on the device, `ProgressStore`): the courses
/// done, the bar of each one as last shown, the course the learner follows.
class CoursesProgress {
  CoursesProgress() : bars = [for (final c in courses) c.progress];

  final List<double> bars;

  /// Keys (`Course.data`) of the completed courses.
  final done = <int>{};

  /// Key of the course opened last: the map starts from it.
  int? last;

  /// Course open beside the path, suggested by the level of the first start
  /// (screen 30; owner, decision page r3); the path goes on from it. Null:
  /// none, or done.
  int? suggested;

  bool isDone(int i) => done.contains(courses[i].data);

  /// Tajweed courses passed over (short path, or a higher level at the
  /// start). The course of the short path is not one: the complete path has
  /// its lessons, and the other way round.
  List<int> get skipped => [
    for (var i = 0; i < lastTajweedCourse; i++)
      if (courses[i].lane != CourseLane.short && !isDone(i)) i,
  ];

  /// Courses to finish before course [i]; for the meeting point one of the
  /// two paths is enough.
  bool _reached(int i) {
    final c = courses[i];
    if (i == 0) return true;
    if (c.lane == CourseLane.short) return isDone(0) && shortPathReady();
    if (i == meetingCourse) {
      return isDone(courseAt(17)) || isDone(courseAt(1));
    }
    if (i == lastTajweedCourse + 1) {
      return isDone(lastTajweedCourse) && skipped.isEmpty;
    }
    return isDone(i - 1);
  }

  bool isOpen(int i) => i == suggested || isDone(i) || _reached(i);

  /// The course to go on with: the one opened last while it is not done,
  /// otherwise the furthest one the learner can start on the way, then the
  /// ones passed over.
  int get current {
    final l = last == null ? -1 : courseAt(last!);
    if (l >= 0 && !isDone(l) && isOpen(l)) return l;
    if (suggested case final s? when !isDone(s)) return s;
    // After the last one done: the next open course on the way.
    var from = 0;
    for (var i = 0; i < courses.length; i++) {
      if (isDone(i)) from = i;
    }
    for (var i = from; i < courses.length; i++) {
      if (!isDone(i) && isOpen(i) && courses[i].lane != CourseLane.short) {
        return i;
      }
    }
    for (var i = 0; i < courses.length; i++) {
      if (!isDone(i) && isOpen(i) && courses[i].lane != CourseLane.short) {
        return i;
      }
    }
    return courses.length - 1;
  }

  /// Course [i] is finished (its bar is played by the map).
  void complete(int i) {
    done.add(courses[i].data);
    if (suggested == i) suggested = null;
    if (last == courses[i].data) last = null;
  }
}

/// Course suggested for a level of the first start (0 beginner, 1
/// intermediate, 2 advanced): the first of that level.
int? suggestedCourseFor(int level) => switch (level) {
  1 => meetingCourse,
  2 => advancedCourse,
  _ => null,
};

CoursesProgress coursesProgress = CoursesProgress();

/// Settings «إعادة ضبط التقدم»: back to the first course at 0.
void resetCoursesProgress() => coursesProgress = CoursesProgress();
