import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../achievements/level_screen.dart' show LevelScreen, levelName;
import '../core/app_settings.dart';
import '../core/haptics.dart';
import '../core/sounds.dart';
import '../lessons/lesson_decor.dart';
import '../lessons/reading_lesson_page.dart' show ReadMetrics;
import '../lessons/test_lesson_page.dart' show LessonButton, LessonBtnGlyph;
import '../theme/rateel_theme.dart';
import 'points.dart';

/// Level-up celebration «مستوى جديد» (owner's phone check of 1.0.903, item 1;
/// ChatGPT references `docs/design-assets/level-up/levelup-ref-{dark,light}.png`,
/// 2026-12-02). Owner r4: it never appears over a lesson; it shows on the
/// lessons page (06) once the learner is back there, after the end card. The
/// last level celebrated is saved, so every new level is celebrated once.
class LevelUpStore {
  LevelUpStore._();

  static const _key = 'level.seen.v1';
  static SharedPreferences? _prefs;

  /// Last level celebrated (0 = not loaded yet: nothing shows).
  static int seen = 0;

  /// Review aid `?levelUp=1`: the current level is shown once on 06.
  static bool force = false;

  /// After the progress is loaded (points known).
  static Future<void> load() async {
    try {
      final p = _prefs = await SharedPreferences.getInstance().timeout(
        const Duration(seconds: 2),
      );
      seen = p.getInt(_key) ?? levelOf(userPoints.value);
    } catch (_) {
      seen = levelOf(userPoints.value);
    }
    if (force) seen = math.max(1, levelOf(userPoints.value) - 1);
  }

  static bool get pending => seen > 0 && levelOf(userPoints.value) > seen;

  static void markSeen(int level) {
    seen = level;
    try {
      _prefs?.setInt(_key, level);
    } catch (_) {}
  }

  /// Settings «إعادة ضبط التقدم».
  static void reset() => markSeen(1);
}

/// Shows the celebration when a new level was reached; completes when it is
/// closed. «عرض المستوى» opens the level page of 13.
Future<void> showLevelUpIfAny(BuildContext context) async {
  if (!LevelUpStore.pending) return;
  final level = levelOf(userPoints.value);
  LevelUpStore.markSeen(level);
  final nav = Navigator.of(context, rootNavigator: true);
  final view = await nav.push<bool>(
    PageRouteBuilder<bool>(
      opaque: false,
      transitionDuration: const Duration(milliseconds: 200),
      reverseTransitionDuration: const Duration(milliseconds: 260),
      pageBuilder: (context, a, b) => Material(
        type: MaterialType.transparency,
        child: LevelUpOverlay(level: level),
      ),
      transitionsBuilder: (context, a, b, child) =>
          FadeTransition(opacity: a, child: child),
    ),
  );
  if (view == true && nav.mounted) {
    await nav.push<void>(
      PageRouteBuilder<void>(
        transitionDuration: const Duration(milliseconds: 260),
        // The root navigator has no Material above the page: without one
        // every Text shows Flutter's yellow «missing Material» underline
        // (owner, 2026-12-02, after «عرض المستوى»).
        pageBuilder: (context, a, b) => Material(
          type: MaterialType.transparency,
          child: LevelScreen(level: level),
        ),
        transitionsBuilder: (context, a, b, child) =>
            FadeTransition(opacity: a, child: child),
      ),
    );
  }
}

/// Sizes in u (1u = 1 % of the height), measured one to one on the owner's
/// references (1844×853, 2026-12-02): card 455–1345 × 280–788 px, medal top
/// 73 px, centres at 0.488 (card) and 0.492 (medal) of the width, buttons
/// 662–748 px, title ink 354–416 px, line 496–531 px, skyline 515–655 px.
class LevelUpMetrics {
  static const cardCx = 0.488; // of the width
  static const medalCx = 0.492;
  static const medalW = 35.0;
  static const medalTop = 7.6;
  static const raysCy = 21.6;
  static const raysR = 80.0;
  static const cardW = 104.3;
  static const cardTop = 32.8;
  static const cardH = 59.6;
  static const cardRadius = 4.6;
  static const titleCy = 11.3; // from the card top
  static const titleSize = 8.6;
  static const levelCy = 19.9;
  static const levelSize = 5.0;
  static const lineCy = 27.0;
  static const lineSize = 3.9;
  static const skylineBottom = 15.6; // from the card bottom
  static const buttonsBottom = 4.7;
  static const buttonH = 10.1;
  static const nextW = 40.0;
  static const viewW = 41.6;
  static const buttonGap = 4.5;
}

typedef _M = LevelUpMetrics;

class LevelUpOverlay extends StatefulWidget {
  const LevelUpOverlay({super.key, required this.level});

  final int level;

  @override
  State<LevelUpOverlay> createState() => _LevelUpOverlayState();
}

class _LevelUpOverlayState extends State<LevelUpOverlay>
    with SingleTickerProviderStateMixin {
  late final _in = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 1400),
  )..forward();

  @override
  void initState() {
    super.initState();
    Future<void>.delayed(const Duration(milliseconds: 350), () {
      if (!mounted) return;
      Sounds.passed();
      Haptics.success();
    });
  }

  @override
  void dispose() {
    _in.dispose();
    super.dispose();
  }

  double _iv(double a, double b, [Curve c = Curves.easeOutCubic]) =>
      c.transform(((_in.value - a) / (b - a)).clamp(0.0, 1.0));

  void _close(bool view) {
    Haptics.tap();
    Navigator.of(context).pop(view);
  }

  @override
  Widget build(BuildContext context) {
    final points = userPoints.value;
    final next = pointsToNext(points);
    // System back = «متابعة».
    return SizedBox.expand(
      child: ValueListenableBuilder<bool>(
        valueListenable: AppSettings.light,
        builder: (context, light, _) => LayoutBuilder(
          builder: (context, box) {
            final u = box.maxHeight / 100;
            final w = box.maxWidth;
            final cx = w * _M.cardCx;
            final mx = w * _M.medalCx;
            final p = LessonPal(light ? 1 : 0);
            return AnimatedBuilder(
              animation: _in,
              builder: (context, _) {
                final veil = _iv(0, 0.25);
                final rays = _iv(0.1, 0.55);
                final medal = _iv(0.12, 0.55, Curves.easeOutBack);
                final card = _iv(0.3, 0.7);
                final cardTop = u * (_M.cardTop + 3 * (1 - card));
                return Stack(
                  clipBehavior: Clip.none,
                  children: [
                    Positioned.fill(
                      child: ColoredBox(
                        color: p
                            .c(const Color(0xC0020F09), const Color(0xC8FAF1E0))
                            .withValues(alpha: p.d(0.6, 0.42) * veil),
                      ),
                    ),
                    Positioned.fill(
                      child: IgnorePointer(
                        child: Opacity(
                          opacity: rays,
                          child: CustomPaint(
                            painter: _RaysPainter(
                              centre: Offset(mx, u * _M.raysCy),
                              radius: u * _M.raysR * (0.7 + 0.3 * rays),
                              colour: p.c(
                                const Color(0xFFF2C65C),
                                const Color(0xFFF0B640),
                              ),
                              strength: p.d(0.42, 0.5),
                            ),
                          ),
                        ),
                      ),
                    ),
                    Positioned(
                      left: cx - u * _M.cardW / 2,
                      top: cardTop,
                      width: u * _M.cardW,
                      height: u * _M.cardH,
                      child: Opacity(
                        opacity: card,
                        child: DecoratedBox(
                          // Light theme: the reference's warm gold halo.
                          decoration: BoxDecoration(
                            borderRadius: BorderRadius.circular(
                              u * _M.cardRadius,
                            ),
                            boxShadow: [
                              if (p.t > 0)
                                BoxShadow(
                                  color: const Color(0xFFF2C24E)
                                      .withValues(alpha: 0.55 * p.t),
                                  blurRadius: u * 6.5,
                                  spreadRadius: u * 1.8,
                                ),
                            ],
                          ),
                          position: DecorationPosition.background,
                          child: DecoratedBox(
                            // Light theme: the reference's gold rim.
                            position: DecorationPosition.foreground,
                            decoration: BoxDecoration(
                              borderRadius: BorderRadius.circular(
                                u * _M.cardRadius,
                              ),
                              border: p.t > 0.5
                                  ? Border.all(
                                      color: const Color(0xFFE9BE4C),
                                      width: u * 0.35,
                                    )
                                  : null,
                            ),
                            child: _card(p, u, points, next),
                          ),
                        ),
                      ),
                    ),
                    Positioned(
                      left: mx - u * _M.medalW / 2,
                      top: u * _M.medalTop,
                      width: u * _M.medalW,
                      height: u * _M.medalW * 664 / 768,
                      child: Opacity(
                        opacity: medal.clamp(0.0, 1.0),
                        child: Transform.scale(
                          scale: 0.5 + 0.5 * medal,
                          child: _Medal(u: u, level: widget.level),
                        ),
                      ),
                    ),
                  ],
                );
              },
            );
          },
        ),
      ),
    );
  }

  Widget _card(LessonPal p, double u, int points, int next) {
    final ink = p.c(RateelColors.leaderText, RateelColors.readLInk);
    final gold = p.c(const Color(0xFFE8BE58), const Color(0xFFD69A1E));
    final buttons = _iv(0.6, 1);
    Widget text(String s, double cy, double size, double weight, Color c) =>
        Positioned(
          left: u * 4,
          right: u * 4,
          top: u * (cy - size),
          height: u * size * 2,
          child: Center(
            child: FittedBox(
              fit: BoxFit.scaleDown,
              child: Text(
                s,
                textDirection: TextDirection.rtl,
                style: readex(u * size, weight: weight, color: c).copyWith(
                  height: 1.2,
                  shadows: p.t > 0.5 ? null : titleShadows(u),
                ),
              ),
            ),
          ),
        );
    return CustomPaint(
      painter: GoldCardPainter(p, u, u * _M.cardRadius),
      child: ClipRRect(
        borderRadius: BorderRadius.circular(u * _M.cardRadius),
        child: Stack(
          clipBehavior: Clip.none,
          children: [
            // Lattice in the top corners, fading towards the centre.
            Positioned.fill(
              child: LatticeField(
                p: p,
                u: u,
                cell: ReadMetrics.cell,
                opacity: p.d(0.22, 0.4),
                mask: const LinearGradient(
                  begin: Alignment.topCenter,
                  end: Alignment.bottomCenter,
                  colors: [Color(0xFF000000), Color(0x00000000)],
                  stops: [0.0, 0.3],
                ),
              ),
            ),
            // The owner's skyline on its hill (P5), the width of the card,
            // fading into the card at its bottom edge.
            Positioned(
              left: 0,
              right: 0,
              height: u * _M.cardW * 161 / 1024,
              bottom: u * _M.skylineBottom,
              child: ShaderMask(
                blendMode: BlendMode.dstIn,
                shaderCallback: (r) => const LinearGradient(
                  begin: Alignment.topCenter,
                  end: Alignment.bottomCenter,
                  colors: [Color(0xFF000000), Color(0x00000000)],
                  stops: [0.72, 1.0],
                ).createShader(r),
                child: Image.asset(
                  p.t > 0.5
                      ? 'assets/ui/level_up/skyline_light.webp'
                      : 'assets/ui/level_up/skyline_dark.webp',
                  fit: BoxFit.fill,
                ),
              ),
            ),
            text('مستوى جديد', _M.titleCy, _M.titleSize, 700, ink),
            text(levelName(widget.level), _M.levelCy, _M.levelSize, 600, gold),
            text(
              next > 0 ? '$points نقطة · $next للمستوى التالي' : '$points نقطة',
              _M.lineCy,
              _M.lineSize,
              400,
              ink.withValues(alpha: 0.9),
            ),
            Positioned(
              left: 0,
              right: 0,
              bottom: u * _M.buttonsBottom,
              height: u * _M.buttonH,
              child: Opacity(
                opacity: buttons,
                child: Row(
                  mainAxisAlignment: MainAxisAlignment.center,
                  textDirection: TextDirection.rtl,
                  children: [
                    SizedBox(
                      width: u * _M.nextW,
                      // Light: the reference's bright yellow pill with dark
                      // ink; dark: the app's gold-rimmed button (as the
                      // reference).
                      child: p.t > 0.5
                          ? _BrightButton(
                              u: u,
                              label: 'متابعة',
                              onTap: () => _close(false),
                            )
                          : LessonButton(
                              u: u,
                              p: p,
                              label: 'متابعة',
                              glyph: LessonBtnGlyph.chevron,
                              height: _M.buttonH,
                              fontSize: 4.0,
                              onTap: () => _close(false),
                            ),
                    ),
                    SizedBox(width: u * _M.buttonGap),
                    SizedBox(
                      width: u * _M.viewW,
                      // Outlined, as the reference: the app's glass pill
                      // («تخطي»), cream in the light theme.
                      child: _OutlineButton(
                        u: u,
                        p: p,
                        label: 'عرض المستوى',
                        onTap: () => _close(true),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

/// The owner's level-up medal (no ribbon, 2026-12-02) with the new level on
/// its disc.
class _Medal extends StatelessWidget {
  const _Medal({required this.u, required this.level});

  final double u;
  final int level;

  @override
  Widget build(BuildContext context) => Stack(
    fit: StackFit.expand,
    children: [
      Align(
        alignment: const Alignment(0, -0.08),
        child: FractionallySizedBox(
          widthFactor: 0.66,
          child: AspectRatio(
            aspectRatio: 1,
            child: DecoratedBox(
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                boxShadow: [
                  BoxShadow(
                    color: const Color(0xFFF2C65C).withValues(alpha: 0.45),
                    blurRadius: u * 5,
                    spreadRadius: u * 0.8,
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
      // Its shadow on the card (the reference: the medal in front of the
      // card, a soft dark shadow under the laurels).
      Align(
        alignment: const Alignment(0, 0.82),
        child: FractionallySizedBox(
          widthFactor: 0.62,
          heightFactor: 0.16,
          child: DecoratedBox(
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(u * 6),
              boxShadow: [
                BoxShadow(
                  color: Colors.black.withValues(alpha: 0.42),
                  blurRadius: u * 2.6,
                  offset: Offset(0, u * 1.2),
                ),
              ],
            ),
          ),
        ),
      ),
      Image.asset(
        'assets/ui/level_up/medal.webp',
        fit: BoxFit.contain,
        filterQuality: FilterQuality.medium,
      ),
      Align(
        // The owner's medal without ribbon: disc centre 0.50 / 0.46 of the
        // image, 0.57 wide.
        alignment: const Alignment(0, -0.08),
        child: FractionallySizedBox(
          widthFactor: 0.57,
          child: AspectRatio(
            aspectRatio: 1,
            child: Center(
              child: Transform.translate(
                offset: Offset(0, -u * 0.8), // Readex sets digits low
                child: Text(
                  '$level',
                  style: readex(
                    u * (level > 9 ? 10.5 : 13),
                    weight: 700,
                    color: const Color(0xFF3A2507),
                  ).copyWith(height: 1),
                ),
              ),
            ),
          ),
        ),
      ),
    ],
  );
}

/// Soft gold light rays behind the medal (one-shot, no endless animation).
class _RaysPainter extends CustomPainter {
  _RaysPainter({
    required this.centre,
    required this.radius,
    required this.colour,
    required this.strength,
  });

  final Offset centre;
  final double radius;
  final Color colour;
  final double strength;

  @override
  void paint(Canvas canvas, Size size) {
    const n = 28;
    final paint = Paint()
      ..shader = RadialGradient(
        colors: [
          colour.withValues(alpha: strength),
          colour.withValues(alpha: strength * 0.45),
          colour.withValues(alpha: 0),
        ],
        stops: const [0.1, 0.45, 1.0],
      ).createShader(Rect.fromCircle(center: centre, radius: radius));
    for (var i = 0; i < n; i++) {
      final a = i / n * 2 * math.pi;
      final half = (i.isEven ? 0.05 : 0.025);
      final path = Path()
        ..moveTo(centre.dx, centre.dy)
        ..lineTo(
          centre.dx + radius * math.cos(a - half),
          centre.dy + radius * math.sin(a - half),
        )
        ..lineTo(
          centre.dx + radius * math.cos(a + half),
          centre.dy + radius * math.sin(a + half),
        )
        ..close();
      canvas.drawPath(path, paint);
    }
    canvas.drawCircle(
      centre,
      radius * 0.3,
      Paint()
        ..shader = RadialGradient(
          colors: [
            colour.withValues(alpha: strength * 0.9),
            colour.withValues(alpha: 0),
          ],
        ).createShader(Rect.fromCircle(center: centre, radius: radius * 0.3)),
    );
  }

  @override
  bool shouldRepaint(_RaysPainter o) =>
      o.radius != radius || o.colour != colour || o.strength != strength;
}

/// «عرض المستوى» as the reference: a quiet outline (pale green rim in the
/// dark theme, warm sand in the light one), no glow, cream / brown label.
class _OutlineButton extends StatefulWidget {
  const _OutlineButton({
    required this.u,
    required this.p,
    required this.label,
    required this.onTap,
  });

  final double u;
  final LessonPal p;
  final String label;
  final VoidCallback onTap;

  @override
  State<_OutlineButton> createState() => _OutlineButtonState();
}

class _OutlineButtonState extends State<_OutlineButton> {
  bool _down = false;

  @override
  Widget build(BuildContext context) {
    final u = widget.u, p = widget.p;
    final h = u * LevelUpMetrics.buttonH;
    return GestureDetector(
      onTapDown: (_) => setState(() => _down = true),
      onTapCancel: () => setState(() => _down = false),
      onTapUp: (_) => setState(() => _down = false),
      onTap: widget.onTap,
      child: AnimatedScale(
        scale: _down ? 0.96 : 1,
        duration: const Duration(milliseconds: 120),
        child: Container(
          height: h,
          alignment: Alignment.center,
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(h / 2),
            color: p.c(const Color(0x59082A1D), const Color(0xFFFBF3E4)),
            border: Border.all(
              color: p.c(const Color(0xCC9CC8A6), const Color(0xFFCDAE82)),
              width: math.max(1.0, u * 0.22),
            ),
          ),
          child: Padding(
            padding: EdgeInsets.only(bottom: u * 0.45),
            child: Text(
              widget.label,
              textDirection: TextDirection.rtl,
              style: readex(
                u * 3.9,
                weight: 600,
                color: p.c(const Color(0xFFF4ECD6), const Color(0xFF4A2E14)),
              ).copyWith(height: 1.1),
            ),
          ),
        ),
      ),
    );
  }
}

/// «متابعة» in the light theme, as the reference: bright yellow-gold pill,
/// deeper gold rim, soft warm shadow, dark brown label and chevron.
class _BrightButton extends StatefulWidget {
  const _BrightButton({
    required this.u,
    required this.label,
    required this.onTap,
  });

  final double u;
  final String label;
  final VoidCallback onTap;

  @override
  State<_BrightButton> createState() => _BrightButtonState();
}

class _BrightButtonState extends State<_BrightButton> {
  bool _down = false;

  @override
  Widget build(BuildContext context) {
    final u = widget.u;
    final h = u * LevelUpMetrics.buttonH;
    const ink = Color(0xFF3A2507);
    return GestureDetector(
      onTapDown: (_) => setState(() => _down = true),
      onTapCancel: () => setState(() => _down = false),
      onTapUp: (_) => setState(() => _down = false),
      onTap: widget.onTap,
      child: AnimatedScale(
        scale: _down ? 0.96 : 1,
        duration: const Duration(milliseconds: 120),
        child: Container(
          height: h,
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(h / 2),
            gradient: const LinearGradient(
              begin: Alignment.topCenter,
              end: Alignment.bottomCenter,
              colors: [Color(0xFFFFD84A), Color(0xFFF3B41C)],
            ),
            border: Border.all(
              color: const Color(0xFFE0A114),
              width: math.max(1.0, u * 0.22),
            ),
            boxShadow: [
              BoxShadow(
                color: const Color(0xFFC88A1A).withValues(alpha: 0.35),
                blurRadius: u * 1.2,
                offset: Offset(0, u * 0.5),
              ),
            ],
          ),
          child: Padding(
            padding: EdgeInsets.only(bottom: u * 0.45),
            child: Row(
              mainAxisAlignment: MainAxisAlignment.center,
              textDirection: TextDirection.rtl,
              children: [
                Text(
                  widget.label,
                  textDirection: TextDirection.rtl,
                  style: readex(
                    u * 4.0,
                    weight: 700,
                    color: ink,
                  ).copyWith(height: 1.1),
                ),
                SizedBox(width: u * 2.2),
                Icon(Icons.chevron_left_rounded, color: ink, size: u * 5.2),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
