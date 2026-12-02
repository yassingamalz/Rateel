import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/lessons/answer_rules.dart';

void main() {
  test('idgham: any noon sakinah / tanween before «يرملون» is accepted', () {
    for (final a in [
      'من واق',
      'مَنْ يَعْمَلْ',
      'من ربهم',
      'عن نفس',
      'من لدن',
      'من مال',
      'هُدًى لِلْمُتَّقِينَ',
      'غَفُورٌ رَحِيمٌ',
      'خَيْرًا يَرَهُ',
      'ي',
      'يرملون',
    ]) {
      expect(isIdghamExample(a), isTrue, reason: a);
    }
  });

  test('idgham: not an example', () {
    for (final a in [
      '',
      'دنيا', // noon + ya in one word: izhar
      'صنوان',
      'من آمن', // izhar (hamza)
      'من خوف',
      'مِنَ النَّاسِ', // noon with a vowel
      'إِنَّ الَّذِينَ',
      'ب',
    ]) {
      expect(isIdghamExample(a), isFalse, reason: a);
    }
  });
}
