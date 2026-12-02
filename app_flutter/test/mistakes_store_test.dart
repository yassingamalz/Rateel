import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/lessons/test_data.dart';
import 'package:rateel/practice/mistakes_store.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// Mistakes review (31, 2026-12-02): wrong answers are kept and saved, a
/// right answer removes them.
void main() {
  const q = TestQuestion(
    id: 'q1',
    text: 'سؤال',
    type: QuestionType.single,
    options: [TestOption('a', 'أ'), TestOption('b', 'ب')],
    correct: ['a'],
    explanation: 'شرح',
  );

  test('wrong keeps, right removes, saved across loads', () async {
    SharedPreferences.setMockInitialValues({});
    await MistakesStore.load();
    MistakesStore.clear();
    MistakesStore.answered(q, false);
    MistakesStore.answered(q, false); // once only
    expect(MistakesStore.count.value, 1);
    expect(MistakesStore.session().single.correct, ['a']);
    MistakesStore.clear();
    MistakesStore.answered(q, false);
    await MistakesStore.load(); // reads the saved list again
    expect(MistakesStore.session().any((e) => e.id == 'q1'), isTrue);
    MistakesStore.answered(q, true);
    expect(MistakesStore.session().any((e) => e.id == 'q1'), isFalse);
  });
}
