import 'dart:math' as math;
import 'dart:ui' show lerpDouble;

import 'package:material_ui/material_ui.dart';

import '../core/haptics.dart';
import '../lessons/lesson_decor.dart';
import '../lessons/lesson_widgets.dart';
import '../theme/rateel_theme.dart';

/// Geometry of screen 28 in u (1% of the screen height), measured on
/// `docs/flutter/screens/28-help-overlay/reference.webp` (1844×853,
/// u = 8.53 px). x values from the screen centre unless named otherwise.
class HelpMetrics {
  HelpMetrics._();
  // Title banner «كيف تستخدم الدرس؟»: x 548–1294, y 48–141.
  static const bannerW = 87.5;
  static const bannerH = 10.9;
  static const bannerTop =
      2.6; // reference 5.6: moved up so the lesson title stays readable
  static const bannerText = 5.6;
  static const bannerPoint = 0.5; // pointed end, share of the height
  static const bannerDiamond = 9.6; // tip → ornament diamond
  static const bannerLine = 3.9; // tip → start of the ornament line
  // ✕: Ø 69 px (the reference's corner spot is taken by the real 02 capsule:
  // it sits between the capsule and the banner, on the banner's line).
  static const closeD = 8.1;
  // Tip cards: 357×155 and 404×162 px.
  static const cardW = 41.9;
  static const cardH = 18.2;
  static const cardWideW = 47.4;
  static const cardWideH = 19.0;
  static const cardRadius = 2.8;
  static const cardTitle = 3.9;
  static const cardText = 3.0;
  // «التالي»: 299×77 px, top 669.
  static const nextW = 35.0;
  static const nextH = 9.0;
  static const nextTop = 78.4;
  static const nextText = 4.3;
  // Step dots: Ø 20 px, pitch 40 px, centre y 791.
  static const dotsY = 92.7;
  static const dot = 2.3;
  static const dotPitch = 4.7;
  // Dotted outline around the explained control.
  static const dotR = 0.24;
  static const dotGap = 1.15;
  static const arrow = 0.36;
}

/// One tip of a help page: the explained control ([target], already padded:
/// the dotted outline), its card and the arrow from [from] (on the card) to
/// [to] (on the control). [elbow]: the arrow leaves the card sideways and
/// turns up (reference tip 1), otherwise a soft S (tip 2).
class HelpTip {
  const HelpTip({
    required this.title,
    required this.text,
    required this.target,
    required this.card,
    required this.from,
    required this.to,
    this.elbow = false,
    this.circle = false,
  });

  final String title;
  final String text;
  final Rect target;
  final Rect card;
  final Offset from;
  final Offset to;
  final bool elbow;

  /// Round control (the 02 pause button): circular outline.
  final bool circle;
}

/// Pages of tips for a screen of [size] (u = 1% of the height).
typedef HelpPages = List<List<HelpTip>> Function(Size size, double u);

/// Screen 28, «كيف تستخدم الدرس؟» (owner, 2026-11-27/28): over the lesson,
/// dimmed by a veil, each explained control stays bright inside a dotted gold
/// outline with a card and an arrow; «التالي» and the step dots at the
/// bottom, ✕ to close. Two tips per page, as the reference.
class LessonHelpOverlay extends StatefulWidget {
  const LessonHelpOverlay({
    super.key,
    required this.pages,
    required this.onClose,
    this.light = 0,
    this.startPage = 0,
    this.nextRight,
    this.nextTop = HelpMetrics.nextTop,
  });

  /// «التالي» and the step dots at the bottom right, this many u from the
  /// right edge, instead of centred (screen 09: the centre holds the lesson's
  /// own main button, which a tip points at).
  final double? nextRight;

  final HelpPages pages;

  /// Top of «التالي» (u); the step dots follow it. Lessons whose own
  /// controls sit at the bottom centre (10, 22, 31) move it up.
  final double nextTop;
  final VoidCallback onClose;

  /// 0 dark, 1 light (the lesson's theme).
  final double light;
  final int startPage;

  @override
  State<LessonHelpOverlay> createState() => _LessonHelpOverlayState();
}

class _LessonHelpOverlayState extends State<LessonHelpOverlay>
    with TickerProviderStateMixin {
  late final _entry = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 320),
  )..forward();
  // Outlines glide from one page's controls to the next.
  late final _move = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 380),
    value: 1,
  );
  late int _page = widget.startPage;
  int _from = 0;
  bool _closing = false;

  @override
  void dispose() {
    _entry.dispose();
    _move.dispose();
    super.dispose();
  }

  Future<void> _close() async {
    if (_closing) return;
    _closing = true;
    Haptics.tap();
    await _entry.reverse();
    widget.onClose();
  }

  void _next(int count) {
    if (_page >= count - 1) {
      _close();
      return;
    }
    setState(() {
      _from = _page;
      _page++;
    });
    _move.forward(from: 0);
  }

  @override
  Widget build(BuildContext context) {
    final p = LessonPal(widget.light);
    return PopScope(
      canPop: false,
      onPopInvokedWithResult: (didPop, _) {
        if (!didPop) _close();
      },
      child: LayoutBuilder(
        builder: (context, box) {
          final size = box.biggest;
          final u = size.height / 100;
          final w = size.width;
          final pages = widget.pages(size, u);
          _page = _page.clamp(0, pages.length - 1);
          final tips = pages[_page];
          final before = pages[_from.clamp(0, pages.length - 1)];
          final bannerLeft = w / 2 - u * HelpMetrics.bannerW / 2;
          // ✕ between the 02 capsule's outline and the banner.
          final capsuleRight = pages.first.first.target.right;
          final closeCx = (capsuleRight + bannerLeft) / 2;
          final nr = widget.nextRight;
          final nextCx = nr == null
              ? w / 2
              : w - u * (nr + HelpMetrics.nextW / 2);
          return FadeTransition(
            opacity: CurvedAnimation(parent: _entry, curve: Curves.easeOut),
            child: Stack(
              fit: StackFit.expand,
              children: [
                // Veil with the holes and the dotted outlines; swallows taps.
                GestureDetector(
                  behavior: HitTestBehavior.opaque,
                  onTap: () {},
                  child: RepaintBoundary(
                    child: AnimatedBuilder(
                      animation: _move,
                      builder: (context, _) => CustomPaint(
                        painter: _VeilPainter(
                          u: u,
                          from: [for (final t in before) t],
                          to: tips,
                          t: Curves.easeInOutCubic.transform(_move.value),
                          veil: p.c(
                            RateelColors.readBgEdge.withValues(alpha: 0.44),
                            RateelColors.readLBgEdge.withValues(alpha: 0.55),
                          ),
                          dot: p.c(_Help.gold, _Help.goldLight),
                          glow: p.c(
                            _Help.gold.withValues(alpha: 0.45),
                            _Help.goldLight.withValues(alpha: 0.28),
                          ),
                        ),
                      ),
                    ),
                  ),
                ),
                Positioned(
                  left: bannerLeft,
                  top: u * HelpMetrics.bannerTop,
                  width: u * HelpMetrics.bannerW,
                  height: u * HelpMetrics.bannerH,
                  child: _Banner(u: u, p: p),
                ),
                Positioned(
                  left: closeCx - u * HelpMetrics.closeD / 2,
                  top:
                      u *
                      (HelpMetrics.bannerTop +
                          HelpMetrics.bannerH / 2 -
                          HelpMetrics.closeD / 2),
                  width: u * HelpMetrics.closeD,
                  height: u * HelpMetrics.closeD,
                  child: _CloseButton(u: u, p: p, onTap: _close),
                ),
                // Cards and arrows of the page (cross-fade between pages).
                Positioned.fill(
                  child: AnimatedSwitcher(
                    duration: const Duration(milliseconds: 300),
                    switchInCurve: Curves.easeOut,
                    switchOutCurve: Curves.easeIn,
                    transitionBuilder: (child, a) => FadeTransition(
                      opacity: a,
                      child: ScaleTransition(
                        scale: Tween(begin: 0.97, end: 1.0).animate(a),
                        child: child,
                      ),
                    ),
                    layoutBuilder: (current, previous) => Stack(
                      fit: StackFit.expand,
                      children: [...previous, ?current],
                    ),
                    child: _TipsLayer(
                      key: ValueKey(_page),
                      tips: tips,
                      u: u,
                      p: p,
                    ),
                  ),
                ),
                Positioned(
                  left: nextCx - u * HelpMetrics.nextW / 2,
                  top: u * widget.nextTop,
                  width: u * HelpMetrics.nextW,
                  height: u * HelpMetrics.nextH,
                  child: LessonPill(
                    u: u,
                    label: _page == pages.length - 1 ? 'تم' : 'التالي',
                    glyph: null,
                    // Reference: the › right of the label (before it in RTL).
                    leading: SizedBox(
                      width: u * 2.6,
                      height: u * 3.8,
                      child: CustomPaint(
                        painter: _ChevronPainter(
                          u: u,
                          color: RateelColors.countText,
                        ),
                      ),
                    ),
                    leadingGap: 4.6,
                    gold: true,
                    light: p.t,
                    height: HelpMetrics.nextH,
                    fontSize: HelpMetrics.nextText,
                    onTap: () => _next(pages.length),
                  ),
                ),
                Positioned(
                  left: nextCx - u * HelpMetrics.nextW / 2,
                  width: u * HelpMetrics.nextW,
                  top:
                      u *
                      (HelpMetrics.dotsY -
                          HelpMetrics.nextTop +
                          widget.nextTop -
                          HelpMetrics.dot),
                  height: u * HelpMetrics.dot * 2,
                  child: _Dots(u: u, p: p, count: pages.length, on: _page),
                ),
              ],
            ),
          );
        },
      ),
    );
  }
}

class _Help {
  _Help._();
  // Measured on the reference: outlines and arrows (dark), tip card fill.
  static const gold = Color(0xFFFFD45E);
  static const goldLight = Color(0xFFC08A26); // light theme: deeper gold
  static const cardTop = Color(0xFF064330);
  static const cardBottom = Color(0xFF043C2A);
  static const cardRim = Color(0xFFF2CD5A);
  static const text = Color(0xFFFBF6E2);
  static const bannerTop = Color(0xFF052E1E);
  static const bannerBottom = Color(0xFF042A1C);
  static const closeFill = Color(0xFF052E22);
}

class _TipsLayer extends StatelessWidget {
  const _TipsLayer({
    super.key,
    required this.tips,
    required this.u,
    required this.p,
  });

  final List<HelpTip> tips;
  final double u;
  final LessonPal p;

  @override
  Widget build(BuildContext context) {
    return Stack(
      fit: StackFit.expand,
      children: [
        IgnorePointer(
          child: CustomPaint(
            painter: _ArrowPainter(
              tips: tips,
              u: u,
              color: p.c(_Help.gold, _Help.goldLight),
              glow: p.c(
                _Help.gold.withValues(alpha: 0.5),
                _Help.goldLight.withValues(alpha: 0.0),
              ),
            ),
          ),
        ),
        for (final t in tips)
          Positioned.fromRect(
            rect: t.card,
            child: _TipCard(u: u, p: p, title: t.title, text: t.text),
          ),
      ],
    );
  }
}

/// Look of the tip cards of screen 28 (gold rim and glow on dark green glass;
/// light: cream card, deeper gold rim, soft brown shadow). Public so lesson
/// screens can show their instruction cards in the same style (screen 09).
BoxDecoration helpCardDecoration(LessonPal p, double u) => BoxDecoration(
  borderRadius: BorderRadius.circular(u * HelpMetrics.cardRadius),
  gradient: LinearGradient(
    begin: Alignment.topCenter,
    end: Alignment.bottomCenter,
    colors: [
      p.c(_Help.cardTop, RateelColors.readLCardTop),
      p.c(_Help.cardBottom, RateelColors.readLCardBottom),
    ],
  ),
  border: Border.all(
    color: p.c(_Help.cardRim, RateelColors.testLPartRim),
    width: math.max(1.0, u * 0.3),
  ),
  boxShadow: [
    BoxShadow(
      color: p.c(
        _Help.gold.withValues(alpha: 0.32),
        const Color(0xFF6B4A2A).withValues(alpha: 0.22),
      ),
      blurRadius: u * p.d(2.0, 1.4),
      offset: Offset(0, u * p.d(0, 0.5)),
    ),
  ],
);

/// Ink of the help cards (screen 28).
Color helpCardInk(LessonPal p) => p.c(_Help.text, RateelColors.readLInk);

/// Gold of the help outlines and arrows (screen 28).
Color helpGold(LessonPal p) => p.c(_Help.gold, _Help.goldLight);

class _TipCard extends StatelessWidget {
  const _TipCard({
    required this.u,
    required this.p,
    required this.title,
    required this.text,
  });

  final double u;
  final LessonPal p;
  final String title;
  final String text;

  @override
  Widget build(BuildContext context) {
    final ink = p.c(_Help.text, RateelColors.readLInk);
    return DecoratedBox(
      decoration: helpCardDecoration(p, u),
      child: Padding(
        padding: EdgeInsets.symmetric(horizontal: u * 2.6, vertical: u * 1.6),
        child: Center(
          child: FittedBox(
            fit: BoxFit.scaleDown,
            child: ConstrainedBox(
              constraints: BoxConstraints(
                maxWidth: u * (HelpMetrics.cardWideW - 5.2),
              ),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Text(
                    title,
                    textAlign: TextAlign.center,
                    textDirection: TextDirection.rtl,
                    style: readex(
                      u * HelpMetrics.cardTitle,
                      weight: 700,
                      color: ink,
                    ),
                  ),
                  SizedBox(height: u * 0.9),
                  Text(
                    text,
                    textAlign: TextAlign.center,
                    textDirection: TextDirection.rtl,
                    style: readex(
                      u * HelpMetrics.cardText,
                      weight: 420,
                      color: ink,
                    ).copyWith(height: 1.45),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}

class _Banner extends StatelessWidget {
  const _Banner({required this.u, required this.p});

  final double u;
  final LessonPal p;

  @override
  Widget build(BuildContext context) {
    return CustomPaint(
      painter: _BannerPainter(u: u, p: p),
      child: Center(
        child: Text(
          'كيف تستخدم الدرس؟',
          textDirection: TextDirection.rtl,
          style: readex(
            u * HelpMetrics.bannerText,
            weight: 700,
            color: p.c(_Help.text, RateelColors.readLTitle),
          ).copyWith(height: 1.0),
        ),
      ),
    );
  }
}

class _BannerPainter extends CustomPainter {
  _BannerPainter({required this.u, required this.p});

  final double u;
  final LessonPal p;

  Path _shape(Size s) {
    final h = s.height;
    final e = h * HelpMetrics.bannerPoint;
    final w = s.width;
    // Each end (reference): a sharp tip, a concave neck, then a rounded
    // shoulder into the straight edge.
    return Path()
      ..moveTo(0, h / 2)
      ..cubicTo(e * 0.32, h * 0.5, e * 0.40, h * 0.36, e * 0.46, h * 0.25)
      ..cubicTo(e * 0.54, h * 0.09, e * 0.70, 0, e, 0)
      ..lineTo(w - e, 0)
      ..cubicTo(w - e * 0.70, 0, w - e * 0.54, h * 0.09, w - e * 0.46, h * 0.25)
      ..cubicTo(w - e * 0.40, h * 0.36, w - e * 0.32, h * 0.5, w, h / 2)
      ..cubicTo(
        w - e * 0.32,
        h * 0.5,
        w - e * 0.40,
        h * 0.64,
        w - e * 0.46,
        h * 0.75,
      )
      ..cubicTo(w - e * 0.54, h * 0.91, w - e * 0.70, h, w - e, h)
      ..lineTo(e, h)
      ..cubicTo(e * 0.70, h, e * 0.54, h * 0.91, e * 0.46, h * 0.75)
      ..cubicTo(e * 0.40, h * 0.64, e * 0.32, h * 0.5, 0, h / 2)
      ..close();
  }

  @override
  void paint(Canvas canvas, Size size) {
    final shape = _shape(size);
    final rim = p.c(_Help.cardRim, RateelColors.testLPartRim);
    canvas.drawPath(
      shape,
      Paint()
        ..color = p.c(
          _Help.gold.withValues(alpha: 0.22),
          const Color(0xFF6B4A2A).withValues(alpha: 0.18),
        )
        ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 1.2),
    );
    canvas.drawPath(
      shape,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [
            p.c(_Help.bannerTop, RateelColors.readLCardTop),
            p.c(_Help.bannerBottom, RateelColors.readLCardBottom),
          ],
        ).createShader(Offset.zero & size),
    );
    canvas.drawPath(
      shape,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = math.max(1.0, u * 0.32)
        ..strokeJoin = StrokeJoin.round
        ..color = rim,
    );
    // Ornaments: a short line and a small diamond near each end.
    final cy = size.height / 2;
    final line = Paint()
      ..color = rim
      ..strokeWidth = math.max(1.0, u * 0.18);
    final d = u * 0.8;
    for (final left in [true, false]) {
      final x = left
          ? u * HelpMetrics.bannerDiamond
          : size.width - u * HelpMetrics.bannerDiamond;
      final s = left ? -1.0 : 1.0;
      canvas.drawLine(
        Offset(x + s * d, cy),
        Offset(
          left
              ? u * HelpMetrics.bannerLine
              : size.width - u * HelpMetrics.bannerLine,
          cy,
        ),
        line,
      );
      canvas.drawPath(
        Path()
          ..moveTo(x - d, cy)
          ..lineTo(x, cy - d)
          ..lineTo(x + d, cy)
          ..lineTo(x, cy + d)
          ..close(),
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = math.max(1.0, u * 0.2)
          ..color = rim,
      );
    }
  }

  @override
  bool shouldRepaint(_BannerPainter o) => o.u != u || o.p.t != p.t;
}

class _CloseButton extends StatelessWidget {
  const _CloseButton({required this.u, required this.p, required this.onTap});

  final double u;
  final LessonPal p;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Semantics(
      button: true,
      label: 'إغلاق',
      child: GestureDetector(
        behavior: HitTestBehavior.opaque,
        onTap: onTap,
        child: DecoratedBox(
          decoration: BoxDecoration(
            shape: BoxShape.circle,
            color: p.c(_Help.closeFill, RateelColors.readLADisc),
            border: Border.all(
              color: p.c(_Help.cardRim, RateelColors.testLPartRim),
              width: math.max(1.0, u * 0.3),
            ),
            boxShadow: [
              BoxShadow(
                color: p.c(
                  _Help.gold.withValues(alpha: 0.3),
                  const Color(0xFF6B4A2A).withValues(alpha: 0.2),
                ),
                blurRadius: u * 1.4,
              ),
            ],
          ),
          child: CustomPaint(
            painter: _CrossPainter(
              u: u,
              color: p.c(_Help.text, RateelColors.readLInk),
            ),
          ),
        ),
      ),
    );
  }
}

class _CrossPainter extends CustomPainter {
  _CrossPainter({required this.u, required this.color});

  final double u;
  final Color color;

  @override
  void paint(Canvas canvas, Size size) {
    final c = size.center(Offset.zero);
    final r = u * 1.45;
    final paint = Paint()
      ..color = color
      ..strokeWidth = u * 0.55
      ..strokeCap = StrokeCap.round;
    canvas.drawLine(c + Offset(-r, -r), c + Offset(r, r), paint);
    canvas.drawLine(c + Offset(r, -r), c + Offset(-r, r), paint);
  }

  @override
  bool shouldRepaint(_CrossPainter o) => o.u != u || o.color != color;
}

class _Dots extends StatelessWidget {
  const _Dots({
    required this.u,
    required this.p,
    required this.count,
    required this.on,
  });

  final double u;
  final LessonPal p;
  final int count;
  final int on;

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisAlignment: MainAxisAlignment.center,
      // RTL as the lesson dots of 08: the first step on the right.
      textDirection: TextDirection.rtl,
      children: [
        for (var i = 0; i < count; i++)
          Padding(
            padding: EdgeInsets.symmetric(
              horizontal: u * (HelpMetrics.dotPitch - HelpMetrics.dot) / 2,
            ),
            child: AnimatedContainer(
              duration: const Duration(milliseconds: 250),
              width: u * HelpMetrics.dot,
              height: u * HelpMetrics.dot,
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                color: i == on
                    ? p.c(RateelColors.readDotOn, RateelColors.readLDotOn)
                    : p.c(RateelColors.readDotOff, RateelColors.readLDotOff),
              ),
            ),
          ),
      ],
    );
  }
}

/// Veil over the lesson with a hole for each explained control, the dotted
/// gold outline and its soft glow.
class _VeilPainter extends CustomPainter {
  _VeilPainter({
    required this.u,
    required this.from,
    required this.to,
    required this.t,
    required this.veil,
    required this.dot,
    required this.glow,
  });

  final double u;
  final List<HelpTip> from;
  final List<HelpTip> to;
  final double t;
  final Color veil;
  final Color dot;
  final Color glow;

  RRect _shape(Rect r, bool circle) =>
      RRect.fromRectAndRadius(r, Radius.circular(r.shortestSide / 2));

  @override
  void paint(Canvas canvas, Size size) {
    final holes = <RRect>[];
    for (var i = 0; i < to.length; i++) {
      final b = to[i];
      final a = i < from.length ? from[i] : b;
      final r = Rect.lerp(a.target, b.target, t)!;
      holes.add(_shape(r, b.circle));
    }
    // Even-odd: each (separate) outline is a hole in the veil.
    final veilPath = Path()
      ..fillType = PathFillType.evenOdd
      ..addRect(Offset.zero & size);
    for (final h in holes) {
      veilPath.addRRect(h);
    }
    canvas.drawPath(veilPath, Paint()..color = veil);
    final glowPaint = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = u * 0.7
      ..color = glow
      ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 1.1);
    final dotPaint = Paint()..color = dot;
    for (final h in holes) {
      canvas.drawRRect(h, glowPaint);
      final path = Path()..addRRect(h);
      for (final m in path.computeMetrics()) {
        final n = math.max(8, (m.length / (u * HelpMetrics.dotGap)).round());
        final step = m.length / n;
        for (var i = 0; i < n; i++) {
          final pos = m.getTangentForOffset(i * step)!.position;
          canvas.drawCircle(pos, u * HelpMetrics.dotR, dotPaint);
        }
      }
    }
  }

  @override
  bool shouldRepaint(_VeilPainter o) =>
      o.t != t || o.to != to || o.from != from || o.veil != veil || o.u != u;
}

/// Curved gold arrows from the cards to the controls, open head at the end.
class _ArrowPainter extends CustomPainter {
  _ArrowPainter({
    required this.tips,
    required this.u,
    required this.color,
    required this.glow,
  });

  final List<HelpTip> tips;
  final double u;
  final Color color;
  final Color glow;

  @override
  void paint(Canvas canvas, Size size) {
    final stroke = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = u * HelpMetrics.arrow
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..color = color;
    final halo = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = u * 1.0
      ..strokeCap = StrokeCap.round
      ..color = glow
      ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 0.8);
    for (final tip in tips) {
      final a = tip.from;
      final b = tip.to;
      final path = Path()..moveTo(a.dx, a.dy);
      if (tip.elbow) {
        path.quadraticBezierTo(b.dx, a.dy, b.dx, b.dy);
      } else {
        path.cubicTo(
          a.dx,
          lerpDouble(a.dy, b.dy, 0.55)!,
          b.dx,
          lerpDouble(a.dy, b.dy, 0.45)!,
          b.dx,
          b.dy,
        );
      }
      // Head: along the last tangent.
      final metric = path.computeMetrics().last;
      final end = metric.getTangentForOffset(metric.length)!;
      final dir = end.vector / end.vector.distance;
      final len = u * 1.8;
      Offset rot(Offset v, double ang) => Offset(
        v.dx * math.cos(ang) - v.dy * math.sin(ang),
        v.dx * math.sin(ang) + v.dy * math.cos(ang),
      );
      final back = -dir * len;
      final head = Path()
        ..moveTo(b.dx + rot(back, 0.6).dx, b.dy + rot(back, 0.6).dy)
        ..lineTo(b.dx, b.dy)
        ..lineTo(b.dx + rot(back, -0.6).dx, b.dy + rot(back, -0.6).dy);
      if (glow.a > 0) {
        canvas.drawPath(path, halo);
        canvas.drawPath(head, halo);
      }
      canvas.drawPath(path, stroke);
      canvas.drawPath(head, stroke);
    }
  }

  @override
  bool shouldRepaint(_ArrowPainter o) =>
      o.tips != tips || o.u != u || o.color != color;
}

/// Bold › of «التالي» (reference: 15×32 px, stroke ≈ 5 px).
class _ChevronPainter extends CustomPainter {
  _ChevronPainter({required this.u, required this.color});

  final double u;
  final Color color;

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    final h = size.height;
    canvas.drawPath(
      Path()
        ..moveTo(w * 0.22, h * 0.1)
        ..lineTo(w * 0.78, h * 0.5)
        ..lineTo(w * 0.22, h * 0.9),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = u * 0.62
        ..strokeCap = StrokeCap.round
        ..strokeJoin = StrokeJoin.round
        ..color = color,
    );
  }

  @override
  bool shouldRepaint(_ChevronPainter o) => o.u != u || o.color != color;
}
