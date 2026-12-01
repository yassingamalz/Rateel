import 'package:material_ui/material_ui.dart';

import '../lessons/lesson_shell.dart';
import '../lessons/recitation_lesson_page.dart';
import 'lesson_help.dart';

/// Screen 28 on the recitation lesson (09): three pages of two tips, each one
/// pointing at a real control of 09 / 02 (each tip describes its control).
/// Texts are proposals (owner to confirm); the swipe tip is the Angular one
/// («اسحب يميناً أو يساراً للتنقل بين الآيات»).
List<List<HelpTip>> recitationHelpPages(Size size, double u) {
  final w = size.width;
  final cx = w / 2;
  const m = LessonBarMetrics.margin;
  const b = LessonBarMetrics.button;
  Rect pad(Rect r, double x, double y) => Rect.fromLTRB(
    r.left - u * x,
    r.top - u * y,
    r.right + u * x,
    r.bottom + u * y,
  );
  Rect above(Rect t, double cw, double ch) {
    final left = (t.center.dx - u * cw / 2).clamp(u * 2, w - u * (cw + 2));
    return Rect.fromLTWH(left, t.top - u * (5.0 + ch), u * cw, u * ch);
  }

  HelpTip up(String title, String text, Rect target, Rect card) => HelpTip(
    title: title,
    text: text,
    target: target,
    card: card,
    from: Offset(card.center.dx + u * 1.9, card.bottom),
    to: Offset(target.center.dx, target.top + u * 1.0),
  );

  final capsule = pad(
    Rect.fromLTWH(
      u * m,
      u * (m + b / 2 - LessonBarMetrics.capsuleH / 2),
      u * LessonBarMetrics.capsuleW,
      u * LessonBarMetrics.capsuleH,
    ),
    1.9,
    1.9,
  );
  final card1 = Rect.fromLTWH(
    capsule.left + u * 17.1,
    capsule.bottom + u * 3.6,
    u * HelpMetrics.cardW,
    u * HelpMetrics.cardH,
  );
  final pill = pad(
    Rect.fromCenter(
      center: Offset(cx, u * ReciteMetrics.pillCy),
      width: u * ReciteMetrics.pillW,
      height: u * ReciteMetrics.pillH,
    ),
    1.6,
    1.2,
  );
  final cardL = u * ReciteMetrics.cardLeft;
  final cardR = w - u * ReciteMetrics.cardRight;
  final boxW = (cardR - cardL - u * ReciteMetrics.boxGap) / 2;
  final mine = pad(
    Rect.fromLTWH(
      cardR - boxW,
      u * ReciteMetrics.boxTop,
      boxW,
      u * ReciteMetrics.boxH,
    ),
    1.2,
    1.2,
  );
  final reciter = pad(
    Rect.fromLTWH(cardL, u * ReciteMetrics.boxTop, boxW, u * ReciteMetrics.boxH),
    1.2,
    1.2,
  );
  final tab = Rect.fromLTWH(
    0,
    u * (ReciteMetrics.cardTop + ReciteMetrics.tabInset),
    u * ReciteMetrics.tabW,
    u * ReciteMetrics.tabH,
  ).inflate(u * 1.2);
  final moon = Rect.fromCircle(
    center: Offset(u * ReciteMetrics.moonCx, u * ReciteMetrics.moonCy),
    radius: u * ReciteMetrics.moonD / 2,
  ).inflate(u * 1.4);
  final cardTab = Rect.fromLTWH(
    tab.right + u * 6.0,
    tab.top + u * 2.0,
    u * HelpMetrics.cardW,
    u * HelpMetrics.cardH,
  );
  final cardMoon = Rect.fromLTWH(
    moon.right + u * 8.0,
    moon.top - u * (HelpMetrics.cardH + 4.0),
    u * HelpMetrics.cardW,
    u * HelpMetrics.cardH,
  );

  return [
    [
      HelpTip(
        title: 'تابع تقدمك',
        text: 'يعرض عدد الآيات التي\nسجّلت تلاوتها.',
        target: capsule,
        card: card1,
        from: Offset(card1.left, card1.top + u * 4.2),
        to: Offset(capsule.left + u * 12.1, capsule.bottom - u * 1.9),
        elbow: true,
      ),
      up(
        'ابدأ القراءة',
        'انقر على زر الميكروفون للبدء\nفي القراءة، ثم انقر لإيقافه.',
        pill,
        above(pill, HelpMetrics.cardWideW, HelpMetrics.cardWideH),
      ),
    ],
    [
      up(
        'تلاوتك',
        'استمع إلى تسجيلك\nبعد أن تنتهي من القراءة.',
        mine,
        above(mine, HelpMetrics.cardW, HelpMetrics.cardH),
      ),
      up(
        'القارئ',
        'استمع إلى القارئ أولاً،\nثم قارن تلاوتك بتلاوته.',
        reciter,
        above(reciter, HelpMetrics.cardW, HelpMetrics.cardH),
      ),
    ],
    [
      HelpTip(
        title: 'الآية التالية',
        text: 'اسحب يميناً أو يساراً\nللتنقل بين الآيات.',
        target: tab,
        card: cardTab,
        from: Offset(cardTab.left, cardTab.center.dy),
        to: Offset(tab.right - u * 1.0, tab.center.dy),
      ),
      HelpTip(
        title: 'المظهر',
        text: 'بدّل بين الداكن\nوالفاتح.',
        target: moon,
        card: cardMoon,
        from: Offset(cardMoon.left, cardMoon.bottom - u * 4.2),
        to: Offset(moon.center.dx, moon.top + u * 1.0),
        elbow: true,
        circle: true,
      ),
    ],
  ];
}
