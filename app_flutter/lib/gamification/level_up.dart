import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../achievements/level_screen.dart' show LevelScreen, levelName;
import '../core/app_settings.dart';
import '../core/haptics.dart';
import '../core/sounds.dart';
import '../lessons/lesson_decor.dart';
import '../lessons/reading_lesson_page.dart' show ReadMetrics;
import '../lessons/test_lesson_page.dart'
    show LessonButton, LessonBtnGlyph;
import '../lessons/lesson_widgets.dart' show LessonPill;
import '../theme/rateel_theme.dart';
import 'points.dart';

/// Level-up celebration «مستوى جديد!» (owner's phone check of 1.0.903, item 1;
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
        pageBuilder: (context, a, b) => LevelScreen(level: level),
        transitionsBuilder: (context, a, b, child) =>
            FadeTransition(opacity: a, child: child),
      ),
    );
  }
}

/// Sizes in u (1u = 1 % of the height), measured on the references
/// (1844×853): medal 30u wide centred at 21u, card 104u × 59u from 33u.
class LevelUpMetrics {
  static const medalW = 35.0;
  static const medalTop = 3.2;
  static const raysCy = 22.0;
  static const raysR = 62.0;
  static const cardW = 104.0;
  static const cardTop = 33.0;
  static const cardH = 59.0;
  static const cardRadius = 4.6;
  static const titleCy = 12.2; // from the card top
  static const titleSize = 8.2;
  static const levelCy = 21.0;
  static const levelSize = 5.3;
  static const lineCy = 27.6;
  static const lineSize = 3.8;
  static const mosqueW = 60.0;
  static const mosqueH = 12.5;
  static const mosqueBottom = 17.2; // from the card bottom
  static const buttonsBottom = 5.0;
  static const buttonH = 10.6;
  static const nextW = 39.9;
  static const viewW = 41.0;
  static const buttonGap = 4.6;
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
            final cx = w / 2;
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
                            .withValues(alpha: 0.82 * veil),
                      ),
                    ),
                    Positioned.fill(
                      child: IgnorePointer(
                        child: Opacity(
                          opacity: rays,
                          child: CustomPaint(
                            painter: _RaysPainter(
                              centre: Offset(cx, u * _M.raysCy),
                              radius: u * _M.raysR * (0.7 + 0.3 * rays),
                              colour: p.c(
                                const Color(0xFFF2C65C),
                                const Color(0xFFF0B640),
                              ),
                              strength: p.d(0.30, 0.42),
                            ),
                          ),
                        ),
                      ),
                    ),
                    Positioned(
                      left: cx - u * _M.medalW / 2,
                      top: u * _M.medalTop,
                      width: u * _M.medalW,
                      height: u * _M.medalW * 512 / 487,
                      child: Opacity(
                        opacity: medal.clamp(0.0, 1.0),
                        child: Transform.scale(
                          scale: 0.5 + 0.5 * medal,
                          child: _Medal(u: u, level: widget.level),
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
                        child: _card(p, u, points, next),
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
    final gold = p.c(const Color(0xFFE8BE58), const Color(0xFFC08A2A));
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
            // Mosque skyline over a soft hill, above the buttons.
            Positioned(
              left: u * (_M.cardW - _M.mosqueW) / 2,
              width: u * _M.mosqueW,
              height: u * _M.mosqueH,
              bottom: u * _M.mosqueBottom,
              child: Opacity(
                opacity: p.d(0.55, 0.5),
                child: Image.asset(
                  p.t > 0.5
                      ? 'assets/ui/decor/mosque_v2_light.webp'
                      : 'assets/ui/decor/mosque_v2_dark.webp',
                  fit: BoxFit.contain,
                ),
              ),
            ),
            Positioned(
              left: 0,
              right: 0,
              bottom: u * (_M.mosqueBottom - 3.6),
              height: u * 5,
              child: CustomPaint(
                painter: _HillPainter(
                  fill: p.c(const Color(0xFF0E3A27), const Color(0xFFF8ECD4)),
                  line: gold.withValues(alpha: p.d(0.45, 0.55)),
                  u: u,
                ),
              ),
            ),
            text('مستوى جديد!', _M.titleCy, _M.titleSize, 700, ink),
            text(levelName(widget.level), _M.levelCy, _M.levelSize, 700, gold),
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
                      child: LessonButton(
                        u: u,
                        p: p,
                        label: 'متابعة',
                        glyph: LessonBtnGlyph.chevron,
                        height: _M.buttonH,
                        onTap: () => _close(false),
                      ),
                    ),
                    SizedBox(width: u * _M.buttonGap),
                    SizedBox(
                      width: u * _M.viewW,
                      // Outlined, as the reference: the app's glass pill
                      // («تخطي»), cream in the light theme.
                      child: LessonPill(
                        u: u,
                        label: 'عرض المستوى',
                        glyph: null,
                        light: p.t,
                        cream: true,
                        height: _M.buttonH,
                        fontSize: 4.4,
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

/// The library's gold medal (13) with the new level on its disc (centre at
/// 0.5 / 0.40 of the image, 0.62 wide, as `_MedalNumber` of 13).
class _Medal extends StatelessWidget {
  const _Medal({required this.u, required this.level});

  final double u;
  final int level;

  @override
  Widget build(BuildContext context) => Stack(
    fit: StackFit.expand,
    children: [
      Align(
        alignment: const Alignment(0, -0.2),
        child: FractionallySizedBox(
          widthFactor: 0.7,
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
      Image.asset(
        'assets/ui/badges/blank_gold.webp',
        fit: BoxFit.contain,
        filterQuality: FilterQuality.medium,
      ),
      Align(
        alignment: const Alignment(0, -0.2),
        child: FractionallySizedBox(
          widthFactor: 0.62,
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
    const n = 22;
    final paint = Paint()
      ..shader = RadialGradient(
        colors: [
          colour.withValues(alpha: strength),
          colour.withValues(alpha: strength * 0.45),
          colour.withValues(alpha: 0),
        ],
        stops: const [0.15, 0.5, 1.0],
      ).createShader(Rect.fromCircle(center: centre, radius: radius));
    for (var i = 0; i < n; i++) {
      final a = i / n * 2 * math.pi;
      final half = (i.isEven ? 0.07 : 0.04);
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
      radius * 0.45,
      Paint()
        ..shader = RadialGradient(
          colors: [
            colour.withValues(alpha: strength * 0.9),
            colour.withValues(alpha: 0),
          ],
        ).createShader(Rect.fromCircle(center: centre, radius: radius * 0.45)),
    );
  }

  @override
  bool shouldRepaint(_RaysPainter o) =>
      o.radius != radius || o.colour != colour || o.strength != strength;
}

/// The soft hill under the mosque skyline (reference: a gentle arc with a
/// thin gold line), filling down to the card's bottom.
class _HillPainter extends CustomPainter {
  _HillPainter({required this.fill, required this.line, required this.u});

  final Color fill;
  final Color line;
  final double u;

  @override
  void paint(Canvas canvas, Size size) {
    final path = Path()
      ..moveTo(0, size.height * 0.75)
      ..quadraticBezierTo(
        size.width / 2,
        -size.height * 0.25,
        size.width,
        size.height * 0.75,
      );
    canvas.drawPath(
      Path.from(path)
        ..lineTo(size.width, size.height)
        ..lineTo(0, size.height)
        ..close(),
      Paint()..color = fill.withValues(alpha: 0.0),
    );
    canvas.drawPath(
      path,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = math.max(1, u * 0.22)
        ..shader = LinearGradient(
          colors: [line.withValues(alpha: 0), line, line.withValues(alpha: 0)],
        ).createShader(Offset.zero & size),
    );
  }

  @override
  bool shouldRepaint(_HillPainter o) => o.fill != fill || o.line != line;
}
