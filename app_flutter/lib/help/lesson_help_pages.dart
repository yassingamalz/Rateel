import 'package:material_ui/material_ui.dart';

import '../lessons/lesson_shell.dart';
import '../lessons/lesson_widgets.dart';
import '../lessons/listening_lesson_page.dart';
import '../lessons/test_lesson_page.dart';
import 'lesson_help.dart';

/// Screen 28 on the other lesson types (owner, decision page r5,
/// 2026-12-01: the plan of controls and texts approved as proposed): video
/// 07, test 10, listening 22 and the daily practice 31. Same overlay and
/// distances as the reading help (`reading_help.dart`); every outline sits on
/// the control's own geometry (`LessonBarMetrics`, `SkipMetrics`,
/// `TestMetrics`, `ListenMetrics`).
class _Geo {
  _Geo(Size size, this.u) : w = size.width;

  final double w;
  final double u;
  double get cx => w / 2;

  Rect pad(Rect r, double x, double y) => Rect.fromLTRB(
    r.left - u * x,
    r.top - u * y,
    r.right + u * x,
    r.bottom + u * y,
  );

  /// Card of cw×ch (u) centred on [t], kept 2u inside the screen.
  Rect centred(Rect t, double cw, double ch, {required double top}) {
    final left = (t.center.dx - u * cw / 2).clamp(u * 2, w - u * (cw + 2));
    return Rect.fromLTWH(left, top, u * cw, u * ch);
  }

  // 02: capsule «n/N» and pause, as on 08.
  Rect get capsule {
    const m = LessonBarMetrics.margin;
    const b = LessonBarMetrics.button;
    return pad(
      Rect.fromLTWH(
        u * m,
        u * (m + b / 2 - LessonBarMetrics.capsuleH / 2),
        u * LessonBarMetrics.capsuleW,
        u * LessonBarMetrics.capsuleH,
      ),
      1.9,
      1.9,
    );
  }

  Rect get pause {
    const m = LessonBarMetrics.margin;
    const b = LessonBarMetrics.button;
    return Rect.fromLTWH(w - u * (m + b), u * m, u * b, u * b).inflate(u * 1.4);
  }

  /// Reference tip 1: card right of and under the capsule, elbow arrow.
  HelpTip capsuleTip(String title, String text) {
    final t = capsule;
    final card = Rect.fromLTWH(
      t.left + u * 17.1,
      t.bottom + u * 3.6,
      u * HelpMetrics.cardW,
      u * HelpMetrics.cardH,
    );
    return HelpTip(
      title: title,
      text: text,
      target: t,
      card: card,
      from: Offset(card.left, card.top + u * 4.2),
      to: Offset(t.left + u * 12.1, t.bottom - u * 1.9),
      elbow: true,
    );
  }

  /// The pause button: tip 1 mirrored (card left of it, elbow arrow).
  HelpTip pauseTip(String title, String text) {
    final t = pause;
    final card = Rect.fromLTWH(
      t.center.dx - u * (5.0 + HelpMetrics.cardW),
      t.bottom + u * 3.6,
      u * HelpMetrics.cardW,
      u * HelpMetrics.cardH,
    );
    return HelpTip(
      title: title,
      text: text,
      target: t,
      card: card,
      from: Offset(card.right, card.top + u * 4.2),
      to: Offset(t.center.dx, t.bottom - u * 1.0),
      elbow: true,
      circle: true,
    );
  }

  /// Card under the control, arrow up from the card.
  HelpTip below(String title, String text, Rect t, {bool wide = false}) {
    final card = centred(
      t,
      wide ? HelpMetrics.cardWideW : HelpMetrics.cardW,
      wide ? HelpMetrics.cardWideH : HelpMetrics.cardH,
      top: t.bottom + u * 6.1,
    );
    return HelpTip(
      title: title,
      text: text,
      target: t,
      card: card,
      from: Offset(card.center.dx - u * 1.9, card.top),
      to: Offset(t.center.dx, t.bottom - u * 1.0),
    );
  }

  /// Card over the control, arrow down from the card; [card] overrides the
  /// centred place.
  HelpTip above(
    String title,
    String text,
    Rect t, {
    bool wide = false,
    Rect? card,
    double? toX,
  }) {
    final c =
        card ??
        centred(
          t,
          wide ? HelpMetrics.cardWideW : HelpMetrics.cardW,
          wide ? HelpMetrics.cardWideH : HelpMetrics.cardH,
          top:
              t.top -
              u * (6.1 + (wide ? HelpMetrics.cardWideH : HelpMetrics.cardH)),
        );
    final x = toX ?? t.center.dx;
    return HelpTip(
      title: title,
      text: text,
      target: t,
      card: c,
      from: Offset((c.center.dx + x) / 2 + u * 1.9, c.bottom),
      to: Offset(x, t.top + u * 1.0),
    );
  }

  /// «تخطي» of the lesson screens.
  Rect get skip => pad(
    Rect.fromLTWH(
      u * SkipMetrics.side,
      u * SkipMetrics.top,
      u * SkipMetrics.width,
      u * SkipMetrics.height,
    ),
    1.6,
    1.6,
  );
}

const _pauseTitle = 'إيقاف الدرس';
const _pauseText = 'أوقف الدرس مؤقتاً، ومن القائمة\nتعود إلى هذه الإرشادات.';

/// «التالي» of the help over the test (10): above the card's middle, clear
/// of «تأكيد الإجابة».
const testHelpNextTop = 62.0;

/// «التالي» of the help over listening 22 / practice 31: between the verse
/// and the bottom row.
const listenHelpNextTop = 48.0;

/// Video lesson 07: sections, the gold play at the end of a section, ‹ and
/// «تخطي».
List<List<HelpTip>> videoHelpPages(Size size, double u) {
  final g = _Geo(size, u);
  // ‹ right of «تخطي» (video page: side + width + 3u, a circle of the
  // skip's height).
  final back = g.pad(
    Rect.fromLTWH(
      u * (SkipMetrics.side + SkipMetrics.width + 3),
      u * SkipMetrics.top,
      u * SkipMetrics.height,
      u * SkipMetrics.height,
    ),
    1.4,
    1.4,
  );
  final skip = g.skip;
  // The two cards side by side over the two buttons.
  final top = skip.top - u * (6.1 + HelpMetrics.cardH);
  final skipCard = Rect.fromLTWH(
    u * 2,
    top,
    u * HelpMetrics.cardW,
    u * HelpMetrics.cardH,
  );
  final backCard = Rect.fromLTWH(
    skipCard.right + u * 3,
    top,
    u * HelpMetrics.cardW,
    u * HelpMetrics.cardH,
  );
  return [
    [
      g.capsuleTip(
        'تابع تقدمك',
        'يُقسَّم الفيديو إلى أجزاء قصيرة،\nويعرض العداد الجزء الحالي.',
      ),
      g.pauseTip(
        'الجزء التالي',
        'في نهاية كل جزء يتوقف الفيديو؛\nاضغط زر التشغيل الذهبي للمتابعة.',
      ),
    ],
    [
      g.above('تخطي', 'أنهِ الدرس مباشرة\nإن كنت تعرفه.', skip, card: skipCard),
      g.above(
        'أعد الجزء',
        'يعيد الجزء من بدايته،\nأو يرجع إلى الجزء السابق.',
        back,
        card: backCard,
      ),
    ],
  ];
}

/// Test lesson 10 with [questions] question circles.
HelpPages testHelpPages(int questions) => (Size size, double u) {
  final g = _Geo(size, u);
  const t = TestMetrics.side;
  final n = questions.clamp(1, 30);
  final rowW = (n - 1) * TestMetrics.navStep + TestMetrics.navD;
  final dots = g.pad(
    Rect.fromCenter(
      center: Offset(g.cx, u * TestMetrics.navY),
      width: u * rowW,
      height: u * TestMetrics.navD,
    ),
    1.6,
    1.2,
  );
  final points = g.pad(
    Rect.fromLTWH(
      u * (t + TestMetrics.pillLeft),
      u * (TestMetrics.cardTop + TestMetrics.pillCy - TestMetrics.pillH / 2),
      u * TestMetrics.pillW,
      u * TestMetrics.pillH,
    ),
    1.4,
    1.4,
  );
  final confirm = g.pad(
    Rect.fromCenter(
      center: Offset(g.cx, u * (TestMetrics.btnTop + TestMetrics.btnH / 2)),
      width: u * TestMetrics.btnW,
      height: u * TestMetrics.btnH,
    ),
    1.6,
    1.4,
  );
  final moon = Rect.fromCircle(
    center: Offset(u * TestMetrics.moonCx, u * TestMetrics.moonCy),
    radius: u * (TestMetrics.moonD / 2 + 1.4),
  );
  return [
    [
      g.capsuleTip('تابع تقدمك', 'عدد الأسئلة التي أجبت\nعنها من الاختبار.'),
      g.pauseTip(_pauseTitle, _pauseText),
    ],
    [
      g.below('الأسئلة', 'الأخضر إجابة صحيحة،\nوالذهبي السؤال الحالي.', dots),
      g.below('النقاط', 'ما تربحه بالإجابة\nالصحيحة.', points),
    ],
    [
      g.below('المظهر', 'بدّل بين الداكن\nوالفاتح.', moon),
      g.above(
        'أكّد إجابتك',
        'اختر الإجابة ثم أكّدها\nلترى النتيجة.',
        confirm,
        // Beside the button, clear of «التالي» of the help.
        card: Rect.fromLTWH(
          confirm.right + u * 6,
          confirm.top - u * (HelpMetrics.cardH + 3),
          u * HelpMetrics.cardW,
          u * HelpMetrics.cardH,
        ),
        toX: confirm.right - u * 6,
      ),
    ],
  ];
};

/// Listening lesson 22 ([rule]: a rule lesson, which starts with the ayat;
/// otherwise a quiz, which starts with a question) and the daily practice
/// 31 ([practice]).
HelpPages listenHelpPages({bool rule = false, bool practice = false}) =>
    (Size size, double u) {
      final g = _Geo(size, u);
      const m = ListenMetrics.waveHalf;
      final waveCy = ListenMetrics.cardTop + ListenMetrics.waveCy;
      // Play button left of the waveform, then the waveform.
      final listen = g.pad(
        Rect.fromLTRB(
          g.cx - u * (m + 14.5),
          u * (waveCy - ListenMetrics.barMax / 2 - 1.5),
          g.cx + u * m,
          u * (waveCy + ListenMetrics.barMax / 2 + 1.5),
        ),
        1.0,
        1.0,
      );
      const rowCy = ListenMetrics.rowCy;
      final right = g.w - u * 4.5;
      // Rule lesson: the rule pill and its note; quiz: the question and its
      // answer pills.
      final row = Rect.fromLTRB(
        rule
            ? g.w - u * 106
            : g.w -
                  u *
                      (ListenMetrics.pillsRight +
                          3 * ListenMetrics.pillW +
                          2 * ListenMetrics.pillGap +
                          2),
        u * (rowCy - ListenMetrics.pillH / 2 - 1.8),
        right,
        u * (rowCy + ListenMetrics.pillH / 2 + 1.8),
      );
      final button = g.pad(
        Rect.fromLTWH(
          u * ListenMetrics.confirmLeft,
          u * (ListenMetrics.confirmCy - ListenMetrics.confirmH / 2),
          u * ListenMetrics.confirmW,
          u * ListenMetrics.confirmH,
        ),
        1.4,
        1.4,
      );
      // Right-aligned over the row, clear of the help's step dots.
      final rowCard = Rect.fromLTWH(
        row.right - u * (HelpMetrics.cardWideW + 2),
        row.top - u * (6.1 + HelpMetrics.cardWideH),
        u * HelpMetrics.cardWideW,
        u * HelpMetrics.cardWideH,
      );
      return [
        [
          g.capsuleTip(
            'تابع تقدمك',
            practice
                ? 'تمارين اليوم: استماع،\nأحكام، ثم قراءة.'
                : 'الآيات والأسئلة\nالمنجزة من الدرس.',
          ),
          g.above(
            'استمع',
            practice
                ? 'شغّل الآية وأعدها\nمتى شئت.'
                : 'شغّل الآية؛ تضيء كل\nكلمة عند تلاوتها.',
            listen,
            wide: true,
            // Right of the centre, clear of «التالي» of the help.
            card: Rect.fromLTWH(
              g.cx + u * 21,
              listen.top - u * (6.1 + HelpMetrics.cardWideH),
              u * HelpMetrics.cardWideW,
              u * HelpMetrics.cardWideH,
            ),
            toX: listen.right - u * 24,
          ),
        ],
        [
          if (rule)
            g.above(
              'الحكم',
              'الحكم الذي تسمعه\nوشرحه في هذه الكلمة.',
              row,
              wide: true,
              card: rowCard,
              toX: rowCard.center.dx,
            )
          else
            g.above(
              'أجب',
              'اختر ما سمعته\nفي الكلمة.',
              row,
              wide: true,
              card: rowCard,
              toX: rowCard.center.dx,
            ),
          g.above(
            rule ? 'التالي' : 'تأكيد',
            rule ? 'انتقل إلى الآية\nالتالية.' : 'أكّد إجابتك لترى\nالنتيجة.',
            button,
          ),
        ],
        [g.pauseTip(_pauseTitle, _pauseText)],
      ];
    };
