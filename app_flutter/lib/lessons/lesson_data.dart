import '../courses/course_data.dart';
import '../units/unit_data.dart';

part 'lesson_data_book.dart';
part 'lesson_data_gen.dart';

/// Lesson types in the data (`src/assets/data/lessons/*/*.json`);
/// `assessment` is read as [test].
enum LessonType { video, read, practice, listen, test }

class Lesson {
  const Lesson({
    required this.id,
    required this.title,
    required this.description,
    required this.type,
    required this.minutes,
    this.videoUrl,
    this.sections,
  });

  final String id;
  final String title;
  final String description;
  final LessonType type;

  /// Duration in minutes (0 when the data has none).
  final int minutes;

  /// YouTube link of a video lesson (null for the other types).
  final String? videoUrl;

  /// Start of every section of a video lesson in seconds (07), from the
  /// lesson data `sections: [{start, end}]`; null: [videoSectionCount] equal
  /// parts (MOCK until the real videos have their section times).
  final List<double>? sections;
}

/// Lessons of the unit with id [unitId]. Empty for units that have no lessons
/// in the data yet: screen 06 shows «قريبًا».
List<Lesson> lessonsOf(String unitId) {
  final base =
      _lessonsByUnit[unitId] ??
      _mockLessons[unitId] ??
      _bookLessonsByUnit[unitId] ??
      const [];
  final bank = bankTestLesson(unitId);
  return bank == null ? base : [...base, bank];
}

/// Whether the unit [unitId] has lessons of its own in the data (the bank
/// test aside): the Angular units without them are left out of the courses
/// that have book lessons (`unitsOf`).
bool hasOwnLessons(String unitId) =>
    (_lessonsByUnit[unitId] ?? _mockLessons[unitId] ?? const []).isNotEmpty;

/// Id of the unit that holds the lesson [lessonId] (null when none does).
String? unitOfLesson(String lessonId) {
  for (final m in [_lessonsByUnit, _mockLessons, _bookLessonsByUnit]) {
    for (final e in m.entries) {
      if (e.value.any((l) => l.id == lessonId)) return e.key;
    }
  }
  return null;
}

/// Prefix of the bank-backed test lessons (`TestContent.load`).
const bankLessonPrefix = 'bank-test-';

/// Prefix of the question lessons of the book units (`TestContent.loadBook`).
const bookQuizPrefix = 'book-quiz-';

/// Owner r4: every assessment unit (type test) gets one test lesson that
/// draws 10 questions from its course's bank. None is approved yet; the
/// owner wants them in every build for now (2026-12-02: «le domande sono da
/// approvare, ma per il momento collegale»), the «مسودة» mark only in review
/// builds.
Lesson? bankTestLesson(String unitId) {
  for (var c = 0; c < courses.length; c++) {
    for (final u in unitsOf(c)) {
      if (u.id == unitId && u.type == UnitType.test) {
        return Lesson(
          id: '$bankLessonPrefix${courses[c].data}',
          title: 'اختبار ${courses[c].title}',
          description: 'عشرة أسئلة من بنك الأسئلة، تتغير في كل محاولة',
          type: LessonType.test,
          minutes: 10,
        );
      }
    }
  }
  return null;
}

/// Mock lessons until the data has them (`SCREENS.md`, «mock data»): the
/// listening lessons of screen 22 in the unit «النون المشددة» (course 02, unit
/// 2), which has no lessons in the data.
const _mockLessons = <String, List<Lesson>>{
  'noon-mushaddad-theory': [
    // Rule lesson (owner, 2026-11-26): the ayat of سورة الناس with the
    // ghunna coloured, then 3 questions.
    Lesson(
      id: 'listen-ghunna',
      title: 'الاستماع: الغنة',
      description: 'استمع إلى الغنة في آيات سورة الناس',
      type: LessonType.listen,
      minutes: 5,
    ),
    // The first version of screen 22, kept (owner: «mi piace un sacco»): a
    // listening quiz, later a question type of the tests (BACKLOG).
    Lesson(
      id: 'listen-kawthar-ghunna',
      title: 'اختبار الاستماع',
      description: 'استمع إلى سورة الكوثر وأجب عن الأسئلة',
      type: LessonType.listen,
      minutes: 5,
    ),
  ],
};

/// Lessons completed in each unit, kept for the session (the real storage
/// comes with the backend). One progress for the whole app (owner,
/// 2026-11-22): the unit ring is done / lessons, the course bar follows the
/// units (`courseProgressFromUnits`).
final _doneByUnit = <String, int>{};

int lessonsDone(String unitId) => _doneByUnit[unitId] ?? 0;

void setLessonsDone(String unitId, int done) => _doneByUnit[unitId] = done;

/// Settings «إعادة ضبط التقدم».
void resetLessonsDone() => _doneByUnit.clear();

/// Saved form (`ProgressStore`): unit id → lessons done.
Map<String, int> lessonsDoneToJson() => Map.of(_doneByUnit);

/// Restores [lessonsDoneToJson], fitted to the lessons in the data today.
void lessonsDoneFromJson(Map<String, dynamic> json) {
  _doneByUnit.clear();
  json.forEach((unitId, value) {
    if (value is! num) return;
    final n = lessonsOf(unitId).length;
    if (n == 0) return;
    _doneByUnit[unitId] = value.toInt().clamp(0, n);
  });
}

/// Share of the unit done by its lessons (0 when it has none).
double unitShareFromLessons(String unitId) {
  final n = lessonsOf(unitId).length;
  return n == 0 ? 0 : lessonsDone(unitId).clamp(0, n) / n;
}

/// Review aid: `?completeLesson=<k>` plays the completion of lesson k when
/// the lessons screen opens.
int? startCompleteLesson;

/// Review aid (screen 07): `?openLesson=0` opens lesson 0 of `?lessons=` on
/// start.
int? startOpenLesson;

/// Scale of the lesson cards and title: ×1.4 (owner, 2026-11-22); review:
/// `?origScale=1.35`.
double origScale = 1.4;

/// Padlock of a locked lesson: `icon` (on the lesson-type icon, as screen 05)
/// or `card` (card centre, on a dark glass disc). Review: `?lessonLock=card`.
String lessonLockPos = 'card';

/// Padlock colour under review: `green` (screen 05) or `gold` (owner's trial,
/// 2026-11-23). Review: `?lessonLockColor=gold`.
String lessonLockColor = 'green';
