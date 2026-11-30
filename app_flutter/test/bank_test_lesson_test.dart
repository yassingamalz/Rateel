import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/core/review.dart';
import 'package:rateel/lessons/lesson_data.dart';
import 'package:rateel/lessons/question_bank.dart';
import 'package:rateel/lessons/test_data.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  test('assessment units get a bank test lesson only in review builds', () {
    reviewBuild = false;
    expect(lessonsOf('noon-meem-assessment'), isEmpty);
    reviewBuild = true;
    final l = lessonsOf('noon-meem-assessment');
    expect(l.single.id, '${bankLessonPrefix}1');
    expect(l.single.type, LessonType.test);
    expect(lessonsOf('intro-tajweed').any((e) => e.id.startsWith(bankLessonPrefix)), isFalse);
  });

  test('a bank test: 10 drafts, new ones on the next attempt', () async {
    reviewBuild = true;
    resetBankHistory();
    final a = (await TestContent.load('${bankLessonPrefix}3'))!;
    expect(a.questions.length, 10);
    expect(a.drafts.length, 10);
    expect(a.passingScore, 70);
    final b = (await TestContent.load('${bankLessonPrefix}3'))!;
    expect(
      a.questions.map((q) => q.id).toSet().intersection(b.questions.map((q) => q.id).toSet()),
      isEmpty,
    );
    reviewBuild = false;
    expect(await TestContent.load('${bankLessonPrefix}3'), isNull);
  });
}
