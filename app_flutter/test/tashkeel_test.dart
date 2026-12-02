import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/core/app_settings.dart';
import 'package:rateel/core/tashkeel.dart';

void main() {
  test('prose loses its harakat, the Quranic parts keep them', () {
    AppSettings.tashkeel.value = false;
    expect(
      stripTashkeel('الإِخْفَاءُ لُغَةً: السَّتْرُ.'),
      'الإخفاء لغة: الستر.',
    );
    expect(
      stripTashkeel('بَعْدَ النُّونِ فِي «مَنصُورًا» صَادٌ'),
      'بعد النون في «مَنصُورًا» صاد',
    );
    // Uthmani script: a Quranic word, kept whole.
    expect(stripTashkeel('وَٱلْأُنثَىٰٓ'), 'وَٱلْأُنثَىٰٓ');
    expect(lessonText('فِي أَيِّ كَلِمَةٍ', quran: true), 'فِي أَيِّ كَلِمَةٍ');
    AppSettings.tashkeel.value = true;
    expect(lessonText('السَّتْرُ'), 'السَّتْرُ');
    AppSettings.tashkeel.value = false;
  });
}
