/// Open answers checked against the rule itself, not a fixed list (owner,
/// 2026-12-02: «le risposte aperte non devono essere solo una, ma deve essere
/// la regola in sé»). A text question names its rule with `answerRule` in the
/// data; the listed `correctAnswer` values stay accepted and the first one is
/// still shown as the example after a wrong answer.
library;

/// Harakat, sukun, shadda, tanween, dagger alef, Quranic small marks, tatweel.
final _marks = RegExp('[ؐ-ًؚ-ٰٟۖ-ۭـ]');

const _tanween = {'ً', 'ٌ', 'ٍ'};
const _vowelsOnNoon = {'َ', 'ُ', 'ِ', 'ّ'};

/// The letters of idgham, «يرملون».
const _idghamLetters = {'ي', 'ر', 'م', 'ل', 'و', 'ن'};

String _bare(String s) => s
    .replaceAll(_marks, '')
    .replaceAll(RegExp('[أإآٱ]'), 'ا')
    .replaceAll('ى', 'ي')
    .trim();

/// Whether [answer] fits [rule]; null when the rule is unknown.
bool? fitsAnswerRule(String rule, String answer) => switch (rule) {
  'idgham' => isIdghamExample(answer),
  _ => null,
};

/// An example of idgham: a word ending in a noon sakinah (written bare, or
/// with a sukun, never with a vowel or a shadda) or in a tanween, followed by
/// a word that starts with one of «يرملون» («من واق», «من يعمل», «هدىً
/// للمتقين»). Inside one word noon + ya / waw is izhar (دنيا، صنوان), so two
/// words are needed. The question asks «حرف»: one letter of «يرملون», or the
/// word «يرملون» itself, is accepted too.
bool isIdghamExample(String answer) {
  final raw = answer.trim().replaceAll(RegExp(r'[\s،,.:؛]+'), ' ');
  final bare = _bare(raw);
  if (bare == 'يرملون') return true;
  if (bare.length == 1 && _idghamLetters.contains(bare)) return true;
  final words = raw.split(' ').where((w) => w.isNotEmpty).toList();
  for (var i = 0; i + 1 < words.length; i++) {
    final next = _bare(words[i + 1]);
    if (next.isEmpty || !_idghamLetters.contains(next[0])) continue;
    if (_endsInNoonSakinah(words[i]) || _endsInTanween(words[i])) return true;
  }
  return false;
}

bool _endsInNoonSakinah(String word) {
  final w = word.replaceAll('ـ', '');
  final i = w.lastIndexOf('ن');
  if (i < 0) return false;
  final after = w.substring(i + 1);
  // Only marks may follow the noon, and none of them a vowel or a shadda.
  if (after.replaceAll(_marks, '').isNotEmpty) return false;
  return !after.split('').any(_vowelsOnNoon.contains);
}

bool _endsInTanween(String word) {
  // The tanween sits on the last letter, or before a final alef / alef
  // maqsura («عليمًا», «هدىً»).
  final w = word.replaceAll('ـ', '');
  final tail = w.length > 3 ? w.substring(w.length - 3) : w;
  return tail.split('').any(_tanween.contains);
}
