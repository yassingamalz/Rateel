import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';

import '../core/screen_decor.dart';
import '../theme/rateel_theme.dart';

/// Screen 14, coming soon (reference `14-in-arrivo.webp`, 1844×853, Angular
/// `coming-soon`). Shown for the sections that do not exist yet: Quran,
/// training, certificates (as the Angular routes).
///
/// Every size is in u = height / 100, measured on the reference (u = 8.53 px).
/// The left column (cards) is anchored to the left edge, the right column
/// (emblem, title) to the rail: extra width on wider phones goes between them.
///
/// Motion (Angular, light): the emblem scales and turns in, the title rises,
/// the cards rise one after the other. One controller, played once: nothing
/// repeats (PERFORMANCE.md).
class ComingSoonScreen extends StatefulWidget {
  const ComingSoonScreen({super.key});

  @override
  State<ComingSoonScreen> createState() => _ComingSoonScreenState();
}

const _bg = 'assets/ui/coming_soon/background.webp';
const _bgLight = 'assets/ui/splash/background_light.webp';
const _emblem = 'assets/ui/coming_soon/quran_emblem.webp';
const _frame = 'assets/ui/coming_soon/badge_frame.webp';

class _Feature {
  const _Feature(this.glyph, this.glyphW, this.glyphH, this.title, this.text);
  final String glyph;
  final double glyphW; // glyph box in u, measured on the reference
  final double glyphH;
  final String title;
  final String text;
}

/// Texts from the Angular original (coming-soon.component.html), in the
/// reference's places: RTL, so the first card is on the right.
const _features = [
  _Feature(
    'assets/ui/coming_soon/glyph_headphones.webp',
    6.4,
    5.6,
    'دروس صوتية',
    'استمع إلى تلاوات نموذجية\nمع شرح مفصل للقواعد',
  ),
  _Feature(
    'assets/ui/coming_soon/glyph_microphone.webp',
    4.7,
    7.2,
    'تدريب النطق',
    'تسجيل صوتي وتحليل أدائك\nفي قراءة القرآن',
  ),
  _Feature(
    'assets/ui/coming_soon/glyph_group.webp',
    7.3,
    4.9,
    'جلسات جماعية',
    'تعلم وتدرب مع مجموعات\nأخرى من المتعلمين',
  ),
  _Feature(
    'assets/ui/coming_soon/glyph_certificate.webp',
    5.6,
    5.7,
    'شهادات إتمام',
    'احصل على شهادة معتمدة\nبعد إكمال كل مستوى',
  ),
];

class _ComingSoonScreenState extends State<ComingSoonScreen>
    with SingleTickerProviderStateMixin {
  _SoonPal get _k => _SoonPal.of(context);

  late final AnimationController _entry = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 1400),
  );
  bool _precached = false;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_precached) return;
    _precached = true;
    final assets = [_bg, _emblem, _frame, for (final f in _features) f.glyph];
    Future.wait([for (final a in assets) precacheImage(AssetImage(a), context)])
        .timeout(const Duration(seconds: 2), onTimeout: () => [])
        .whenComplete(() {
          if (mounted) _entry.forward();
        });
  }

  @override
  void dispose() {
    _entry.dispose();
    super.dispose();
  }

  Animation<double> _interval(double a, double b, Curve curve) =>
      CurvedAnimation(
        parent: _entry,
        curve: Interval(a, b, curve: curve),
      );

  // Settings «حجم الخط» (screen 23) applies here too (E4, owner 2026-11-30:
  // 90–110%); the texts stay inside their art boxes.
  @override
  Widget build(BuildContext context) => _build(context);

  Widget _build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, box) {
        final w = box.maxWidth;
        final u = box.maxHeight / 100;
        // Right column centre: 321 px left of the content's right edge.
        final rightCx = w - u * 37.6;
        return Stack(
          clipBehavior: Clip.none,
          children: [
            // Owner's background (arcs, girih corners, waves, mosque), drawn
            // over the whole content box as in the reference.
            Positioned.fill(
              child: RepaintBoundary(
                child: Image(
                  // Light: the light background of 30 / 31 until A1.
                  image: AssetImage(_k.p.light ? _bgLight : _bg),
                  fit: BoxFit.fill,
                  color: _k.soonBgTone,
                  colorBlendMode: BlendMode.modulate,
                ),
              ),
            ),
            ..._cards(u, w),
            ..._right(u, rightCx),
          ],
        );
      },
    );
  }

  List<Widget> _right(double u, double cx) {
    final emblem = _interval(0.0, 0.7, Curves.easeOutBack);
    final emblemFade = _interval(0.0, 0.35, Curves.easeOut);
    final text = _interval(0.15, 0.6, Curves.easeOut);
    Widget rise(Widget child) => AnimatedBuilder(
      animation: text,
      child: RepaintBoundary(child: child),
      builder: (context, child) => Opacity(
        opacity: text.value.clamp(0.0, 1.0),
        child: Transform.translate(
          offset: Offset(0, u * 4.7 * (1 - text.value)),
          child: child,
        ),
      ),
    );
    final half = u * 30;
    return [
      Positioned(
        left: cx - u * 14.05,
        top: u * 7.75,
        width: u * 28.1,
        height: u * 31,
        child: AnimatedBuilder(
          animation: emblem,
          child: const RepaintBoundary(
            child: Image(image: AssetImage(_emblem), fit: BoxFit.fill),
          ),
          builder: (context, child) => Opacity(
            opacity: emblemFade.value.clamp(0.0, 1.0),
            child: Transform.rotate(
              angle: -15 * math.pi / 180 * (1 - emblem.value),
              child: Transform.scale(
                scale: 0.5 + 0.5 * emblem.value,
                child: child,
              ),
            ),
          ),
        ),
      ),
      // Two title lines placed one by one: cream glyphs y 333–407, gold 415–505.
      for (final (top, line, color) in [
        (37.6, 'ميزات تجويد', _k.soonTitle),
        (48.95, 'القرآن قريباً', _k.soonTitleGold),
      ])
        Positioned(
          left: cx - half,
          width: half * 2,
          top: u * top,
          child: rise(
            Text(
              line,
              textAlign: TextAlign.center,
              style: cairo(
                u * 9.6,
                weight: 700,
                color: color,
              ).copyWith(height: 1.0, shadows: _textShadow(u)),
            ),
          ),
        ),
      Positioned(
        left: cx - u * 21.5,
        width: u * 43,
        top: u * 62.6,
        height: u * 5.2,
        // The reference's ornament is 44 px tall: the shared divider at 1.2×.
        child: rise(GoldDivider(u: u * 1.2, copperInLight: true)),
      ),
      Positioned(
        left: cx - half,
        width: half * 2,
        top: u * 68.6,
        child: rise(
          Text(
            'نعمل على تطوير ميزات جديدة\nلمساعدتك في تعلم وإتقان قواعد\nالتجويد',
            textAlign: TextAlign.center,
            style: cairo(
              u * 3.95,
              weight: 400,
              color: _k.soonSubtitle,
            ).copyWith(height: 1.25),
          ),
        ),
      ),
    ];
  }

  List<Shadow> _textShadow(double u) => [
    if (!_k.p.light)
      Shadow(
        color: const Color(0x66000000),
        offset: Offset(0, u * 0.3),
        blurRadius: u * 0.8,
      ),
  ];

  List<Widget> _cards(double u, double w) {
    // Reference boxes: columns x 84–552 and 579–1045, rows y 77–414 and
    // 440–777 (px at 853).
    const lefts = [67.9, 9.85]; // RTL: first card on the right
    const tops = [9.0, 51.6];
    // Narrower screens (16:9; 2026-12-01 size check): the grid shrinks as a
    // whole, centred on its rows, so it stays clear of the title column
    // (its left edge is 67.6u from the right, 3u gap).
    const gridL = 9.85, gridW = 67.9 + 54.7 - 9.85, gridT = 9.0;
    const gridH = 51.6 + 39.5 - 9.0;
    final room = w / u - 67.6 - 3 - gridL;
    final s = (room / gridW).clamp(0.6, 1.0);
    final dy = gridH * (1 - s) / 2;
    return [
      for (var i = 0; i < 4; i++)
        Positioned(
          left: u * (gridL + (lefts[i % 2] - gridL) * s),
          top: u * (gridT + dy + (tops[i ~/ 2] - gridT) * s),
          width: u * 54.7 * s,
          height: u * 39.5 * s,
          child: FittedBox(
            child: SizedBox(
              width: u * 54.7,
              height: u * 39.5,
              child: _rising(
                i,
                u,
                RepaintBoundary(
                  child: _FeatureCard(feature: _features[i], u: u),
                ),
              ),
            ),
          ),
        ),
    ];
  }

  /// Angular stagger: 150 ms apart, 500 ms each, rising 30 px.
  Widget _rising(int i, double u, Widget child) {
    final start = 0.25 + 0.107 * i;
    final a = _interval(start, math.min(1, start + 0.36), Curves.easeOutCubic);
    return AnimatedBuilder(
      animation: a,
      child: child,
      builder: (context, child) => Opacity(
        opacity: a.value.clamp(0.0, 1.0),
        child: Transform.translate(
          offset: Offset(0, u * 3.5 * (1 - a.value)),
          child: child,
        ),
      ),
    );
  }
}

class _FeatureCard extends StatelessWidget {
  const _FeatureCard({required this.feature, required this.u});

  final _Feature feature;
  final double u;

  @override
  Widget build(BuildContext context) {
    final ck = _SoonPal.of(context);
    final f = feature;
    return DecoratedBox(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(u * 4.7),
        gradient: LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [ck.soonCardTop, ck.soonCardBottom],
        ),
        border: Border.all(color: ck.soonCardRim, width: u * 0.3),
        boxShadow: [
          BoxShadow(
            color: ck.p.c(
              const Color(0x40000000),
              RateelLight.railShade.withValues(alpha: 0.14),
            ),
            offset: Offset(0, u * 0.6),
            blurRadius: u * 1.6,
          ),
        ],
      ),
      child: Stack(
        clipBehavior: Clip.none,
        children: [
          // Lobed gold badge with the glyph (frame 113×123 px at 853).
          Positioned(
            left: 0,
            right: 0,
            top: u * 2.2,
            height: u * 14.4,
            child: Center(
              child: SizedBox(
                width: u * 13.2,
                height: u * 14.4,
                child: Stack(
                  alignment: Alignment.center,
                  children: [
                    const Positioned.fill(
                      child: Image(image: AssetImage(_frame), fit: BoxFit.fill),
                    ),
                    SizedBox(
                      width: u * f.glyphW,
                      height: u * f.glyphH,
                      child: Image(
                        image: AssetImage(f.glyph),
                        fit: BoxFit.contain,
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
          Positioned(
            left: 0,
            right: 0,
            top: u * 17.0,
            child: Text(
              f.title,
              textAlign: TextAlign.center,
              style: cairo(
                u * 4.9,
                weight: 700,
                // Card titles: ink in light (critic v1-b).
                color: ck.p.c(RateelColors.soonTitle, RateelLight.ink),
              ).copyWith(height: 1.2),
            ),
          ),
          // Short gold rule, 58×4 px.
          Positioned(
            top: u * 24.9,
            left: 0,
            right: 0,
            child: Center(
              child: Container(
                width: u * 6.8,
                height: u * 0.45,
                decoration: BoxDecoration(
                  color: ck.soonRule,
                  borderRadius: BorderRadius.circular(u * 0.2),
                ),
              ),
            ),
          ),
          Positioned(
            left: u * 2,
            right: u * 2,
            top: u * 26.9,
            child: Text(
              f.text,
              textAlign: TextAlign.center,
              style: cairo(
                u * 3.3,
                weight: 400,
                color: ck.soonText,
              ).copyWith(height: 1.4),
            ),
          ),
        ],
      ),
    );
  }
}

/// Colours of this screen in the two themes (LIGHT-THEME.md).
class _SoonPal {
  const _SoonPal(this.p);

  factory _SoonPal.of(BuildContext context) => _SoonPal(appPal(context));

  final AppPal p;

  Color get soonTitle => p.c(RateelColors.soonTitle, RateelLight.titleInk);
  Color get soonTitleGold =>
      p.c(RateelColors.soonTitleGold, const Color(0xFFAE7A22));
  Color get soonText => p.c(RateelColors.soonText, RateelLight.inkSoft);
  Color get soonSubtitle => p.c(RateelColors.soonSubtitle, RateelLight.inkSoft);
  Color get soonRule => p.c(RateelColors.soonRule, RateelLight.gold);
  Color get soonCardTop => p.c(RateelColors.soonCardTop, RateelLight.cardTop);
  Color get soonCardBottom =>
      p.c(RateelColors.soonCardBottom, RateelLight.cardBottom);
  Color get soonCardRim => p.c(RateelColors.soonCardRim, RateelLight.cardRim);
  Color get soonBgTone => p.c(RateelColors.soonBgTone, const Color(0xFFFFFFFF));
}
