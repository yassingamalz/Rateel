import 'package:material_ui/material_ui.dart';

import '../lessons/lesson_shell.dart';
import '../lessons/lesson_widgets.dart';
import '../lessons/reading_lesson_page.dart';
import 'lesson_help.dart';

/// Screen 28 on the reading lesson (08): three pages of two tips, each one
/// pointing at a real control of 08 / 02 (owner, 2026-11-27: each tip must
/// describe the control it points at). Page 1 is the reference's page;
/// the texts of pages 2–3 are proposals (owner to confirm).
/// The outlines are placed on the controls' geometry (`ReadMetrics`,
/// `LessonBarMetrics`, `SkipMetrics`), the cards and arrows at the
/// reference's distances from them.
List<List<HelpTip>> readingHelpPages(Size size, double u) {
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
  // Card of w×h (u) centred under / over a control, kept 2u inside the screen.
  Rect centred(Rect t, double cw, double ch, {required double top}) {
    final left = (t.center.dx - u * cw / 2).clamp(u * 2, w - u * (cw + 2));
    return Rect.fromLTWH(left, top, u * cw, u * ch);
  }

  final ty = u * ReadMetrics.toolMid;

  // 02 capsule «n/N» (reference: outline 16 px around it).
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
  // Moon + «A» (reference: 34 px left/right, 13 px top/bottom).
  final moonA = pad(
    Rect.fromLTRB(
      cx + u * (ReadMetrics.moonDx - ReadMetrics.moonD / 2),
      ty - u * ReadMetrics.moonD / 2,
      cx + u * (ReadMetrics.aDx + ReadMetrics.aD / 2),
      ty + u * ReadMetrics.moonD / 2,
    ),
    4.0,
    1.5,
  );
  final rules = pad(
    Rect.fromLTWH(
      u * (ReadMetrics.side + ReadMetrics.pillInset),
      ty - u * ReadMetrics.pillH / 2,
      u * ReadMetrics.pillW,
      u * ReadMetrics.pillH,
    ),
    1.9,
    1.5,
  );
  final navRight = w - u * (ReadMetrics.side + ReadMetrics.nextInset);
  final navW =
      u *
      (2 * ReadMetrics.chevD + ReadMetrics.counterW + 2 * ReadMetrics.navGap);
  final nav = pad(
    Rect.fromLTRB(
      navRight - navW,
      ty - u * ReadMetrics.chevD / 2,
      navRight,
      ty + u * ReadMetrics.chevD / 2,
    ),
    1.9,
    1.5,
  );
  final pause = Rect.fromLTWH(
    w - u * (m + b),
    u * m,
    u * b,
    u * b,
  ).inflate(u * 1.4);
  final skip = pad(
    Rect.fromLTWH(
      u * SkipMetrics.side,
      u * ReadMetrics.skipTop,
      u * SkipMetrics.width,
      u * SkipMetrics.height,
    ),
    1.6,
    1.6,
  );

  // Reference tip 1: card 17.1u right of the outline, 3.6u under it; the
  // arrow leaves its left side 4.2u under the top and turns up 12.1u from
  // the outline's left edge.
  final card1 = Rect.fromLTWH(
    capsule.left + u * 17.1,
    capsule.bottom + u * 3.6,
    u * HelpMetrics.cardW,
    u * HelpMetrics.cardH,
  );
  // Reference tip 2: card centred 6.1u under the outline; arrow from its
  // top (1.9u right of the centre in RTL reading) to the outline.
  final card2 = centred(
    moonA,
    HelpMetrics.cardWideW,
    HelpMetrics.cardWideH,
    top: moonA.bottom + u * 6.1,
  );
  final card3 = centred(
    rules,
    HelpMetrics.cardW,
    HelpMetrics.cardH,
    top: rules.bottom + u * 6.1,
  );
  final card4 = centred(
    nav,
    HelpMetrics.cardWideW,
    HelpMetrics.cardWideH,
    top: nav.bottom + u * 6.1,
  );
  // Pause: tip 1 mirrored (card left of the button, arrow turns up).
  final card5 = Rect.fromLTWH(
    pause.center.dx - u * (5.0 + HelpMetrics.cardW),
    pause.bottom + u * 3.6,
    u * HelpMetrics.cardW,
    u * HelpMetrics.cardH,
  );
  // «تخطي»: card over it, arrow down.
  final card6 = centred(
    skip,
    HelpMetrics.cardW,
    HelpMetrics.cardH,
    top: skip.top - u * (6.1 + HelpMetrics.cardH),
  );

  HelpTip down(String title, String text, Rect target, Rect card) => HelpTip(
    title: title,
    text: text,
    target: target,
    card: card,
    from: Offset(card.center.dx - u * 1.9, card.top),
    to: Offset(target.center.dx, target.bottom - u * 1.0),
  );

  return [
    [
      HelpTip(
        title: 'تابع تقدمك',
        text: 'يعرض عدد الأجزاء المنجزة\nمن الدرس.',
        target: capsule,
        card: card1,
        from: Offset(card1.left, card1.top + u * 4.2),
        to: Offset(capsule.left + u * 12.1, capsule.bottom - u * 1.9),
        elbow: true,
      ),
      down(
        'المظهر وحجم الخط',
        'بدّل بين الداكن والفاتح\nواضبط حجم النص للقراءة.',
        moonA,
        card2,
      ),
    ],
    [
      down(
        'قواعد التجويد',
        'افتح شرح القواعد\nوالألوان في النص.',
        rules,
        card3,
      ),
      down(
        'التنقل بين الأجزاء',
        'استخدم السهمين أو اسحب\nللانتقال بين أجزاء الدرس.',
        nav,
        card4,
      ),
    ],
    [
      HelpTip(
        title: 'إيقاف الدرس',
        text: 'أوقف الدرس مؤقتاً، ومن القائمة\nتعود إلى هذه الإرشادات.',
        target: pause,
        card: card5,
        from: Offset(card5.right, card5.top + u * 4.2),
        to: Offset(pause.center.dx, pause.bottom - u * 1.0),
        elbow: true,
        circle: true,
      ),
      HelpTip(
        title: 'تخطي',
        text: 'أنهِ الدرس مباشرة\nإن كنت تعرفه.',
        target: skip,
        card: card6,
        from: Offset(card6.center.dx + u * 1.9, card6.bottom),
        to: Offset(skip.center.dx, skip.top + u * 1.0),
      ),
    ],
  ];
}
