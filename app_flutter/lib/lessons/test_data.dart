import 'dart:convert';

import '../core/tashkeel.dart';

import 'dart:math' as math;

import 'package:flutter/services.dart' show rootBundle;

import '../core/review.dart';
import '../courses/course_data.dart';
import '../units/unit_data.dart' show bankFilesOf;
import 'answer_rules.dart';
import 'lesson_data.dart' show bankLessonPrefix, bookQuizPrefix;
import 'question_bank.dart';

/// Question types of the Angular assessment (`assessment-lesson.types.ts`).
enum QuestionType { single, multiple, trueFalse, text }

class TestOption {
  const TestOption(this.id, this.text);

  final String id;
  final String text;
}

class TestQuestion {
  const TestQuestion({
    required this.id,
    required this.text,
    required this.type,
    required this.options,
    required this.correct,
    this.explanation,
    this.hint,
    this.answerRule,
  });

  final String id;
  final String text;
  final QuestionType type;

  /// Options of single / multiple choice; true/false gets «صحيح» / «خطأ».
  final List<TestOption> options;

  /// Correct option ids (single: one; multiple: several; true/false: «true»
  /// or «false»; text: the accepted answers).
  final List<String> correct;
  final String? explanation;
  final String? hint;

  /// Text questions: the rule an open answer is checked against
  /// (`answer_rules.dart`, e.g. «idgham»), besides the listed answers.
  final String? answerRule;
}

/// A test lesson (screen 10), from the Angular data
/// `src/assets/data/content/assessments/<lessonId>.json`, bundled as
/// `assets/data/test/<lessonId>.json`.
class TestContent {
  const TestContent({
    required this.title,
    required this.description,
    required this.passingScore,
    required this.questions,
    this.drafts = const {},
  });

  /// Ids of the bank questions not approved yet: the question shows «مسودة»
  /// (review builds only, owner r3 C2).
  final Set<String> drafts;

  final String title;
  final String description;

  /// Percentage needed to pass (Angular default 70).
  final int passingScore;
  final List<TestQuestion> questions;

  /// Null when the lesson has no test file (Angular: «عذراً، لا يمكن تحميل
  /// محتوى الاختبار»).
  static Future<TestContent?> load(String lessonId) async {
    if (lessonId.startsWith(bookQuizPrefix)) {
      return loadBook(lessonId.substring(bookQuizPrefix.length));
    }
    if (lessonId.startsWith(bankLessonPrefix)) {
      return loadBank(
        int.tryParse(lessonId.substring(bankLessonPrefix.length)) ?? -1,
      );
    }
    try {
      final raw = await rootBundle.loadString(
        'assets/data/test/$lessonId.json',
      );
      return parse(
        jsonDecode(raw) as Map<String, dynamic>,
        shuffle: shuffleTestOptions ? math.Random() : null,
      );
    } catch (_) {
      return null;
    }
  }

  /// A test of course [course] from the content bank (owner r3 C4: 10
  /// questions, 70 %): new questions each attempt (`pickQuestions`), drafts
  /// only in review builds. Null when the bank has nothing to show.
  /// [course] is the key of the course (`Course.data`); its questions are the
  /// ones on its topics, from the bank files of before the map.
  static Future<TestContent?> loadBank(int course, {int count = 10}) async {
    final at = courseAt(course);
    if (at < 0) return null;
    try {
      final topics = courses[at].topics;
      final bank = <BankItem>[];
      for (final file in bankFilesOf(topics)) {
        final raw = await rootBundle.loadString(
          'assets/data/bank/course-$file.json',
        );
        final j = jsonDecode(raw) as Map<String, dynamic>;
        for (final q in (j['questions'] as List? ?? const [])) {
          final id = '${(q as Map<String, dynamic>)['topicId']}';
          // `U3.L4.RA` belongs to `U3.L4`.
          if (topics.any((t) => id == t || id.startsWith('$t.'))) {
            bank.add(BankItem.fromJson(q));
          }
        }
      }
      final picked = pickQuestions(
        bank,
        count: count,
        lastSeen: bankSeen,
        random: math.Random(),
        // Owner 2026-12-02: the drafts are shown in every build for now.
        includeDrafts: true,
      );
      if (picked.isEmpty) return null;
      bankAttempts++;
      for (final q in picked) {
        bankSeen[q.id] = bankAttempts;
      }
      final t = parse({
        'title': 'اختبار ${courses[at].title}',
        'description': 'عشرة أسئلة من بنك الأسئلة',
        'passingScore': 70,
        'questions': [for (final q in picked) q.json],
      }, shuffle: shuffleTestOptions ? math.Random() : null);
      if (t == null) return null;
      return TestContent(
        title: t.title,
        description: t.description,
        passingScore: t.passingScore,
        questions: t.questions,
        drafts: {
          if (reviewBuild)
            for (final q in picked)
              if (!q.approved) q.id,
        },
      );
    } catch (_) {
      return null;
    }
  }

  /// Questions of a book lesson (`book-quiz-<topic>`): the script's own
  /// questions (`assets/data/test/book-<topic>.json`), then up to [fromBank]
  /// questions of the bank for that topic, new each attempt.
  static Future<TestContent?> loadBook(String topic, {int fromBank = 7}) async {
    try {
      final j = jsonDecode(
        await rootBundle.loadString('assets/data/test/book-$topic.json'),
      ) as Map<String, dynamic>;
      var picked = const <BankItem>[];
      final data = (j['courseData'] as num?)?.toInt();
      if (data != null) {
        try {
          final b = jsonDecode(
            await rootBundle.loadString('assets/data/bank/course-$data.json'),
          ) as Map<String, dynamic>;
          final bank = [
            for (final q in (b['questions'] as List? ?? const []))
              if ((q as Map<String, dynamic>)['topicId'] == topic)
                BankItem.fromJson(q),
          ];
          picked = pickQuestions(
            bank,
            count: fromBank,
            lastSeen: bankSeen,
            random: math.Random(),
            includeDrafts: true,
          );
          if (picked.isNotEmpty) bankAttempts++;
          for (final q in picked) {
            bankSeen[q.id] = bankAttempts;
          }
        } catch (_) {}
      }
      final t = parse({
        ...j,
        'questions': [
          ...(j['questions'] as List? ?? const []),
          for (final q in picked) q.json,
        ],
      }, shuffle: shuffleTestOptions ? math.Random() : null);
      if (t == null) return null;
      return TestContent(
        title: t.title,
        description: t.description,
        passingScore: t.passingScore,
        questions: t.questions,
        drafts: {
          if (reviewBuild)
            for (final q in picked)
              if (!q.approved) q.id,
        },
      );
    } catch (_) {
      return null;
    }
  }

  /// [shuffle]: the choices of single / multiple-choice questions come in a
  /// new order (owner, decision page r8: in the bank the right answer was the
  /// first option in 260 of 649 questions). Option ids stay, so marking does
  /// not change. True / false keeps «صحيح» then «خطأ».
  static TestContent? parse(Map<String, dynamic> j, {math.Random? shuffle}) {
    final qs = <TestQuestion>[];
    for (final q in (j['questions'] as List? ?? const [])) {
      final m = q as Map<String, dynamic>;
      final type = switch (m['type']) {
        'singleChoice' => QuestionType.single,
        'multipleChoice' => QuestionType.multiple,
        'trueFalse' => QuestionType.trueFalse,
        'textInput' => QuestionType.text,
        _ => null,
      };
      if (type == null) continue; // matching: not in the data
      final ca = m['correctAnswer'];
      // The book scripts mark the questions on Quranic words (`quran`).
      final quran = m['quran'] == true;
      final question = TestQuestion(
        id: m['id'] as String,
        text: lessonText((m['text'] as String).trim()),
        type: type,
        options: type == QuestionType.trueFalse
            ? const [TestOption('true', 'صحيح'), TestOption('false', 'خطأ')]
            : [
                for (final o in (m['options'] as List? ?? const []))
                  TestOption(
                    (o as Map<String, dynamic>)['id'] as String,
                    lessonText(o['text'] as String, quran: quran),
                  ),
              ],
        correct: ca is List
            ? [for (final c in ca) '$c']
            : [if (ca != null) '$ca'],
        explanation: lessonTextOrNull(m['explanation'] as String?),
        hint: lessonTextOrNull(m['hint'] as String?),
        answerRule: m['answerRule'] as String?,
      );
      if (shuffle != null && type != QuestionType.trueFalse) {
        question.options.shuffle(shuffle);
      }
      qs.add(question);
    }
    if (qs.isEmpty) return null;
    return TestContent(
      title: j['title'] as String? ?? '',
      description: j['description'] as String? ?? '',
      passingScore: (j['passingScore'] as num?)?.toInt() ?? 70,
      questions: qs,
    );
  }
}

/// Off while a review link drives the test (`?testQ`, `?testPick`,
/// `?testState`): captures and goldens pick options by position.
bool shuffleTestOptions = true;

/// State of one run of the test, with the Angular rules
/// (`assessment-service.service.ts`): 10 points per correct answer plus a
/// streak bonus (+2 per answer in the streak from the second, at most +10),
/// score = correct / questions in %, pass at [TestContent.passingScore].
class TestRun {
  TestRun(this.content);

  final TestContent content;

  /// Selected option ids (or the typed text) per question, before and after
  /// the answer is confirmed.
  final selected = <String, List<String>>{};

  /// Confirmed answers: question id → fully correct? A partly correct
  /// answer is `false` here and listed in [partial].
  final results = <String, bool>{};

  /// Multiple-choice answers partly correct (owner, 2026-11-26): some of the
  /// right options chosen, but not exactly the right set. Half the points and
  /// half a question in the score; the streak restarts.
  final partial = <String>{};
  int points = 0;
  int streak = 0;

  /// Points won by each answered question, and the points it was worth
  /// when answered (shown faded after a wrong answer).
  final earned = <String, int>{};
  final stakes = <String, int>{};

  /// Correct answers in a row when each question was answered.
  final streaks = <String, int>{};

  static const pointsPerQuestion = 10;

  int get total => content.questions.length;
  int get answered => results.length;
  int get correctCount => results.values.where((r) => r).length;
  int get partialCount => partial.length;
  int get wrongCount => results.values.where((r) => !r).length - partial.length;
  int get score => total == 0
      ? 0
      : ((correctCount + partialCount / 2) * 100 / total).round();

  bool isPartial(TestQuestion q) => partial.contains(q.id);
  bool get passed => score >= content.passingScore;
  bool get finished => answered == total;

  /// Points the next correct answer gives (shown in the «+n نقطة» pill).
  int get nextPoints =>
      pointsPerQuestion + (streak >= 1 ? ((streak + 1) * 2).clamp(0, 10) : 0);

  bool isAnswered(TestQuestion q) => results.containsKey(q.id);

  /// Angular: a question opens once the previous one is answered.
  bool isUnlocked(int i) =>
      i == 0 ||
      isAnswered(content.questions[i - 1]) ||
      isAnswered(content.questions[i]);

  bool canSubmit(TestQuestion q) {
    final s = selected[q.id] ?? const [];
    if (q.type == QuestionType.text) {
      return s.isNotEmpty && s.first.trim().isNotEmpty;
    }
    return s.isNotEmpty;
  }

  void toggle(TestQuestion q, String optionId) {
    if (isAnswered(q)) return;
    final s = [...?selected[q.id]];
    if (q.type == QuestionType.multiple) {
      s.contains(optionId) ? s.remove(optionId) : s.add(optionId);
    } else {
      s
        ..clear()
        ..add(optionId);
    }
    selected[q.id] = s;
  }

  void setText(TestQuestion q, String text) {
    if (isAnswered(q)) return;
    selected[q.id] = [text];
  }

  static String _norm(String s) => s.trim().toLowerCase();

  bool _isCorrect(TestQuestion q) {
    final s = selected[q.id] ?? const [];
    if (q.type == QuestionType.text) {
      if (s.isEmpty) return false;
      if (q.correct.any((c) => _norm(c) == _norm(s.first))) return true;
      final rule = q.answerRule;
      return rule != null && (fitsAnswerRule(rule, s.first) ?? false);
    }
    if (q.type == QuestionType.multiple) {
      return s.length == q.correct.length && q.correct.every(s.contains);
    }
    return s.length == 1 && q.correct.contains(s.first);
  }

  bool _isPartial(TestQuestion q) {
    if (q.type != QuestionType.multiple) return false;
    final s = selected[q.id] ?? const [];
    return s.any(q.correct.contains);
  }

  /// Confirms the answer; returns whether it is fully correct.
  bool submit(TestQuestion q) {
    final ok = _isCorrect(q);
    results[q.id] = ok;
    stakes[q.id] = nextPoints;
    if (ok) {
      final p = nextPoints;
      streak++;
      points += p;
      earned[q.id] = p;
      streaks[q.id] = streak;
    } else if (_isPartial(q)) {
      partial.add(q.id);
      final p = (pointsPerQuestion / 2).round();
      streak = 0;
      points += p;
      earned[q.id] = p;
    } else {
      streak = 0;
      earned[q.id] = 0;
    }
    return ok;
  }

  void reset() {
    selected.clear();
    results.clear();
    partial.clear();
    earned.clear();
    stakes.clear();
    streaks.clear();
    points = 0;
    streak = 0;
  }

  bool isCorrectOption(TestQuestion q, String id) => q.correct.contains(id);

  /// Text of the correct answer (feedback, details).
  String correctText(TestQuestion q) => q.type == QuestionType.text
      ? q.correct.first
      : [
          for (final o in q.options)
            if (q.correct.contains(o.id)) o.text,
        ].join('، ');

  String userText(TestQuestion q) {
    final s = selected[q.id] ?? const [];
    if (q.type == QuestionType.text) return s.isEmpty ? '' : s.first;
    return [
      for (final o in q.options)
        if (s.contains(o.id)) o.text,
    ].join('، ');
  }

  /// Angular `getRecommendations()`.
  List<String> recommendations() {
    final wrong = [
      for (final q in content.questions)
        if (results[q.id] == false) q,
    ];
    if (wrong.isEmpty) {
      return const ['أحسنت، لقد أجبت على جميع الأسئلة بشكل صحيح.'];
    }
    return [
      'مراجعة المواضيع المتعلقة بالأسئلة التي أخطأت فيها.',
      if (wrong.any((q) => q.type == QuestionType.trueFalse)) 'التركيز على فهم المفاهيم الأساسية لتحسين أدائك في أسئلة الصواب والخطأ.',
      if (wrong.any((q) => q.type == QuestionType.multiple)) 'تدرب على تحليل أسئلة الاختيار من متعدد بتمعن للتمييز بين الإجابات الصحيحة والخاطئة.',
    ];
  }
}
