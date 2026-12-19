/// The reciter of the settings (23) for every ayah the app plays (owner's
/// answers: 22 Q1 «stream with the settings' reciter, cached»; BACKLOG
/// «Reciter», «Audio for the release»; 2026-12-19).
///
/// Husary (index 0) is bundled with the app (word times by hand) and needs no
/// network. Any other reciter is fetched from quran.com once per ayah: the
/// audio (verses.quran.com) and its **word times** (`segments`), so the word
/// light and the held-ghunna dots follow the chosen voice. Files are cached in
/// the app's support folder; without network, or if quran.com's words do not
/// match the lesson's, the ayah falls back to the bundled Husary.
/// Web (review builds only): bundled Husary.
library;

import 'dart:convert';

import 'package:audioplayers/audioplayers.dart';
import 'package:flutter/foundation.dart';

import '../lessons/listening_data.dart';
import 'app_settings.dart';
import 'reciter_audio_io.dart'
    if (dart.library.js_interop) 'reciter_audio_web.dart'
    as impl;

/// quran.com recitation ids, same order as [AppSettings.reciters]
/// (null = the bundled Husary).
const reciterRecitationIds = <int?>[null, 9, 2, 7];

/// Short names shown with the ayah (as the data's «الحصري»).
const reciterShortNames = ['الحصري', 'المنشاوي', 'عبد الباسط', 'العفاسي'];

/// Audio source of an ayah: a bundled asset, a cached file or a URL.
Source ayahSource(String audio) {
  if (audio.startsWith('http')) return UrlSource(audio);
  if (audio.startsWith('/')) return DeviceFileSource(audio);
  return AssetSource(audio);
}

/// Swaps the ayat of [c] for the settings' reciter (see the library doc).
Future<ListenContent> applyReciter(ListenContent c) async {
  final idx = AppSettings.reciter.value;
  final rid = idx >= 0 && idx < reciterRecitationIds.length
      ? reciterRecitationIds[idx]
      : null;
  if (rid == null || kIsWeb) return c;
  final ayat = <String, ListenAyah>{
    for (final s in [...c.steps, ...c.finds]) s.ayah.id: s.ayah,
    for (final q in c.questions) q.ayah.id: q.ayah,
  };
  final swapped = <String, ListenAyah>{};
  final times = <String, List<(int, int)>>{};
  for (final a in ayat.values) {
    final got = await _fetch(rid, a);
    if (got == null) return c; // one voice per lesson: all or nothing
    swapped[a.id] = got.$1;
    times[a.id] = got.$2;
  }
  ListenAyah ay(ListenAyah a) => swapped[a.id] ?? a;
  ListenStep step(ListenStep s) => ListenStep(
    ayah: ay(s.ayah),
    note: s.note,
    marks: [
      for (final m in s.marks)
        ListenMark(
          m.word,
          m.from,
          m.to,
          holdStart: m.holdStart == null
              ? null
              : mapTime(s.ayah, times[s.ayah.id]!, m.word, m.holdStart!),
          holdEnd: m.holdEnd == null
              ? null
              : mapTime(s.ayah, times[s.ayah.id]!, m.word, m.holdEnd!),
          harakat: m.harakat,
        ),
    ],
  );
  return ListenContent(
    title: c.title,
    reciter: reciterShortNames[idx],
    points: c.points,
    rule: c.rule,
    narration: c.narration,
    steps: [for (final s in c.steps) step(s)],
    finds: [for (final f in c.finds) step(f)],
    questions: [
      for (final q in c.questions)
        ListenQuestion(
          ayah: ay(q.ayah),
          word: q.word,
          prompt: q.prompt,
          options: q.options,
          correct: q.correct,
          explanation: q.explanation,
        ),
    ],
  );
}

/// A time inside word [word] of the bundled ayah, moved to the same place
/// (proportionally) inside the new reciter's word.
@visibleForTesting
int mapTime(ListenAyah bundled, List<(int, int)> to, int word, int ms) {
  final w = bundled.words[word];
  final (s, e) = to[word];
  final len = w.endMs - w.startMs;
  if (len <= 0) return s;
  final k = ((ms - w.startMs) / len).clamp(0.0, 1.0);
  return (s + k * (e - s)).round();
}

/// Word times (start, end) from quran.com `segments` ([index, wordPos, from,
/// to], word positions from 1), the first time each word is recited. Null when
/// a word of the [words] count is missing.
@visibleForTesting
List<(int, int)>? wordTimes(List segments, int words) {
  final got = <int, (int, int)>{};
  for (final s in segments) {
    if (s is! List || s.length < 4) continue;
    final pos = (s[1] as num).toInt();
    got.putIfAbsent(pos, () => ((s[2] as num).toInt(), (s[3] as num).toInt()));
  }
  final out = <(int, int)>[];
  for (var p = 1; p <= words; p++) {
    final t = got[p];
    if (t == null) return null;
    out.add(t);
  }
  return out;
}

Future<(ListenAyah, List<(int, int)>)?> _fetch(int rid, ListenAyah a) async {
  final key =
      '${int.parse(a.id.substring(0, 3))}:${int.parse(a.id.substring(3))}';
  final meta = await impl.cached(
    'quran/$rid/${a.id}.json',
    'https://api.quran.com/api/v4/recitations/$rid/by_ayah/$key?fields=segments',
  );
  if (meta == null) return null;
  try {
    final f =
        ((jsonDecode(utf8.decode(meta.$2)) as Map)['audio_files'] as List).first
            as Map;
    final t = wordTimes(f['segments'] as List, a.words.length);
    if (t == null) return null;
    final url = f['url'] as String;
    final mp3 = await impl.cached(
      'quran/$rid/${a.id}.mp3',
      url.startsWith('http') ? url : 'https://verses.quran.com/$url',
    );
    if (mp3 == null) return null;
    return (
      ListenAyah(
        id: a.id,
        surah: a.surah,
        ayah: a.ayah,
        audio: mp3.$1,
        durationMs: t.last.$2 + 500,
        words: [
          for (var i = 0; i < a.words.length; i++)
            ListenWord(a.words[i].text, t[i].$1, t[i].$2),
        ],
        peaks: a.peaks,
      ),
      t,
    );
  } catch (_) {
    return null;
  }
}
