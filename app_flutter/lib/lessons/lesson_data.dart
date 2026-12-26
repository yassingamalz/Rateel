import '../courses/course_data.dart';
import '../units/unit_data.dart';

part 'lesson_data_book.dart';
part 'lesson_data_gen.dart';
part 'lesson_data_video.dart';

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
    this.optional = false,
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

  /// The path goes on without it (owner, 2026-12-26: the reading of a lesson
  /// that has a video): the lesson after it opens together with it.
  final bool optional;
}

/// A lesson video of our YouTube channel.
class LessonVideo {
  const LessonVideo(
    this.id,
    this.seconds,
    this.parts,
    this.publishAt, {
    this.crop = 2.5,
  });

  final String id;
  final int seconds;

  /// Starts of the parts, in seconds (the app stops at the end of each).
  final List<double> parts;

  /// Publication time (UTC) of a scheduled video; null: already public.
  final String? publishAt;

  /// Percent of the height the app may cut above and below to fill a wide
  /// phone without touching a text (`tools/content/video_crop.json`).
  final double crop;
}

/// The video with YouTube id [id] in the book lessons (null: an old one).
LessonVideo? lessonVideoById(String? id) {
  for (final v in _videos.values) {
    if (v.id == id) return v;
  }
  return null;
}

/// The moment the lessons are made for, fixed when the app starts so that the
/// lists do not change under an open screen: a scheduled video appears by
/// itself at the first start after its publication (owner, 2026-12-26).
DateTime contentNow = DateTime.now();

/// Unit and lesson with the introduction of the course (first of course 0).
const introUnit = 'course-intro';

/// Topics of the short path (owner, 2026-12-02; the basics are common).
const shortPathTopics = [
  'U3.L10', 'U5.L1', // the ghunna
  'U5.L2', 'U5.L3', 'U5.L4', 'U5.L5', 'U5.L6', 'U5.L7',
  'U5.L8', 'U5.L9', 'U5.L10', 'U5.L11',
  'U6.L1',
];

/// The short path opens by itself when all its videos are public (owner,
/// 2026-12-26).
bool shortPathHasVideos() =>
    shortPathTopics.every((t) => _videoLesson(t, '', '') != null);

Lesson? _videoLesson(String topic, String title, String description) {
  final v = _videos[topic];
  if (v == null) return null;
  final at = v.publishAt;
  if (at != null && contentNow.isBefore(DateTime.parse(at))) return null;
  return Lesson(
    id: 'video-$topic',
    title: title,
    description: description,
    type: LessonType.video,
    minutes: (v.seconds / 60).ceil(),
    videoUrl: 'https://www.youtube.com/watch?v=${v.id}',
    sections: v.parts,
  );
}

/// Lessons of a book unit: reading and questions; with a public video, video →
/// optional reading → questions (owner, 2026-12-26).
List<Lesson>? _bookLessons(String unitId) {
  final base = _bookLessonsByUnit[unitId];
  if (base == null) return null;
  final read = base.first;
  final video = _videoLesson(
    unitId.substring('book-'.length),
    read.title,
    read.description,
  );
  if (video == null) return base;
  return [
    video,
    Lesson(
      id: read.id,
      title: 'قراءة: ${read.title}',
      description: 'اختيارية، لمن أراد المراجعة',
      type: read.type,
      minutes: read.minutes,
      optional: true,
    ),
    ...base.skip(1),
  ];
}

/// Lessons of the unit with id [unitId]. Empty for units that have no lessons
/// in the data yet: screen 06 shows «قريبًا».
List<Lesson> lessonsOf(String unitId) {
  final base =
      _lessonsByUnit[unitId] ??
      _mockLessons[unitId] ??
      _bookLessons(unitId) ??
      (unitId == introUnit
          ? [
              ?_videoLesson(
                'U0.L0',
                'مقدمة الدورة',
                'ماذا ستتعلم في رتّل، وكيف تسير الدروس',
              ),
            ]
          : const []);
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
  if (lessonId.startsWith('video-U')) {
    final topic = lessonId.substring('video-'.length);
    return topic == 'U0.L0' ? introUnit : 'book-$topic';
  }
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

/// Ids of the lessons of every unit with progress, saved beside the counts: a
/// lesson added later (a video now public) moves the count
/// ([lessonsDoneFromJson]).
Map<String, List<String>> lessonIdsToJson() => {
  for (final unit in _doneByUnit.keys)
    unit: [for (final l in lessonsOf(unit)) l.id],
};

/// Restores [lessonsDoneToJson], fitted to the lessons in the data today.
/// [ids]: the lists of that time ([lessonIdsToJson]); without them, the lists
/// before the videos. A unit that was complete stays complete; otherwise the
/// count goes up to the first lesson not done.
void lessonsDoneFromJson(Map<String, dynamic> json, [Object? ids]) {
  _doneByUnit.clear();
  json.forEach((unitId, value) {
    if (value is! num) return;
    final list = lessonsOf(unitId);
    final n = list.length;
    if (n == 0) return;
    final saved = ids is Map ? ids[unitId] : null;
    final old = saved is List
        ? saved
        : [for (final l in _bookLessonsByUnit[unitId] ?? list) l.id];
    final count = value.toInt().clamp(0, old.length);
    if (count > 0 && count == old.length) {
      _doneByUnit[unitId] = n;
      return;
    }
    final done = old.take(count).toSet();
    final first = list.indexWhere((l) => !done.contains(l.id));
    _doneByUnit[unitId] = first < 0 ? n : first;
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
