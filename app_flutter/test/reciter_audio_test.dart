import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/core/app_settings.dart';
import 'package:rateel/core/reciter_audio.dart';
import 'package:rateel/lessons/listening_data.dart';

void main() {
  test('word times: first recital of each word, null if one is missing', () {
    final segs = [
      [0, 1, 150, 2120],
      [1, 2, 2130, 4970],
      [2, 2, 5000, 6000], // repeated word: the first one counts
      [3, 3, 6010, 7000],
    ];
    expect(wordTimes(segs, 3), [(150, 2120), (2130, 4970), (6010, 7000)]);
    expect(wordTimes(segs, 4), isNull);
  });

  test('held time moves proportionally into the new word', () {
    const a = ListenAyah(
      id: '108001',
      surah: 'سورة الكوثر',
      ayah: 1,
      audio: 'audio/quran/husary/108001.mp3',
      durationMs: 8933,
      words: [ListenWord('إِنَّآ', 1000, 3000)],
      peaks: [],
    );
    expect(mapTime(a, const [(500, 1500)], 0, 2000), 1000);
    expect(mapTime(a, const [(500, 1500)], 0, 9999), 1500);
  });

  test('sources: asset, cached file, url', () {
    expect(ayahSource('audio/x.mp3').runtimeType.toString(), 'AssetSource');
    expect(
      ayahSource('/data/x.mp3').runtimeType.toString(),
      'DeviceFileSource',
    );
    expect(ayahSource('https://a/x.mp3').runtimeType.toString(), 'UrlSource');
  });

  test('Husary keeps the bundled lesson', () async {
    TestWidgetsFlutterBinding.ensureInitialized();
    AppSettings.reciter.value = 0;
    final c = await ListenContent.load('listen-ghunna');
    expect(c, isNotNull);
    expect(c!.reciter, 'الحصري');
    expect(c.steps.first.ayah.audio, startsWith('audio/quran/husary/'));
  });
}
