import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/lessons/listening_data.dart';
import 'package:rateel/practice/mistakes_store.dart';
import 'package:shared_preferences/shared_preferences.dart';

ListenQuestion _q(String ayah, int word) => ListenQuestion(
  ayah: ListenAyah(
    id: ayah,
    surah: 'الكوثر',
    ayah: 1,
    audio: 'a.mp3',
    durationMs: 1000,
    words: const [ListenWord('إنا', 0, 500)],
    peaks: const [],
  ),
  word: word,
  prompt: 'ماذا سمعت؟',
  options: const ['غنة', 'مد'],
  correct: 'غنة',
  explanation: '',
);

void main() {
  setUp(() async {
    SharedPreferences.setMockInitialValues({});
    await MistakesStore.load();
    MistakesStore.clear();
  });

  test('listening mistakes are kept, replayed and removed when right', () {
    final a = _q('108-1', 0), b = _q('108-3', 1), c = _q('114-1', 2);
    MistakesStore.answeredListen(a, false);
    MistakesStore.answeredListen(b, false);
    MistakesStore.answeredListen(c, false);
    expect(MistakesStore.count.value, 3);
    // Two per session, oldest first, found again by key in the data.
    final pool = [_q('114-1', 2), _q('108-3', 1), _q('108-1', 0)];
    final s = MistakesStore.listenSession(pool);
    expect(s.map(MistakesStore.listenKey), [
      MistakesStore.listenKey(a),
      MistakesStore.listenKey(b),
    ]);
    expect(MistakesStore.sessionCount, 2);
    MistakesStore.answeredListen(a, true);
    expect(MistakesStore.count.value, 2);
    // Right again: nothing changes; a key not in the data is skipped.
    MistakesStore.answeredListen(a, true);
    expect(MistakesStore.listenSession([pool.first]).length, 1);
  });
}
