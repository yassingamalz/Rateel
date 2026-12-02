import 'app_settings.dart';

/// Tashkeel shown only where it matters (owner, 2026-12-02: «il tashkeel non
/// dappertutto perché è fastidioso … nel Corano è importantissimo, nelle domande
/// che contengono parti del Corano anche lì»). With the setting «التشكيل» off
/// (the default) the lesson and question prose loses its harakat, but these
/// keep them:
///  - a whole text written in the Uthmani script (ٱ or the small Quranic
///    marks): an ayah or a Quranic word given as an option;
///  - the parts between «…» and ﴿…﴾ (the Quranic words quoted in the prose).
/// The ayat drawn in Amiri Quran (22, 25, glossary examples) never pass here.

/// Harakat, shadda, sukun, tanween, dagger alef, tatweel.
final _harakat = RegExp('[ً-ٰٟـ]');

/// The Uthmani script: alef wasla, small high / low marks, small waw / ya.
final _uthmani = RegExp('[ٱۖ-ۭ]');

final _kept = RegExp('«[^»]*»|﴿[^﴾]*﴾');

/// Whether [s] is Quranic text (kept whole).
bool isQuranic(String s) => _uthmani.hasMatch(s);

/// [s] without its harakat, outside the Quranic parts.
String stripTashkeel(String s) {
  if (isQuranic(s)) return s;
  final b = StringBuffer();
  var at = 0;
  for (final m in _kept.allMatches(s)) {
    b
      ..write(s.substring(at, m.start).replaceAll(_harakat, ''))
      ..write(m.group(0));
    at = m.end;
  }
  b.write(s.substring(at).replaceAll(_harakat, ''));
  return b.toString();
}

/// [s] as the setting wants it; [quran]: always kept.
String lessonText(String s, {bool quran = false}) =>
    quran || AppSettings.tashkeel.value ? s : stripTashkeel(s);

/// Nullable form of [lessonText].
String? lessonTextOrNull(String? s, {bool quran = false}) =>
    s == null ? null : lessonText(s, quran: quran);
