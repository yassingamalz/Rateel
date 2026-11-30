import 'package:material_ui/material_ui.dart';

import '../badges/badges_screen.dart' show GoldSubtitle;
import '../leaderboard/leaderboard_screen.dart' show LeaderRibbon, ribbonAsset;
import '../practice/practice_screen.dart' show practiceLightBg;
import '../theme/rateel_theme.dart';

/// Top part shared by the 13 level page, the leaderboard 11 and the badges 27
/// (owner 2026-11-30: «the top part of 11 / 27 as the 13 level page»):
/// background of 30 / 31 / 13 (gold oval, lattice corners, wave), the mosque
/// at the left of the ribbon, the ribbon with its arched title and an
/// optional subtitle. Geometry measured on 13 (redesign-d, critic v4,
/// owner review 7); the screens' panels stay where they are.
class PageHeader extends StatelessWidget {
  const PageHeader({
    super.key,
    required this.u,
    required this.light,
    required this.entry,
    required this.title,
    this.subtitle,
    this.subtitleColor,
    this.titleRef,
    this.titleLift = 0,
  });

  final double u;

  /// Light theme (0 / 1 as the screens' palettes).
  final bool light;

  /// Entry progress 0..1 of the screen's controller.
  final double entry;
  final String title;
  final String? subtitle;
  final Color? subtitleColor;

  /// Title whose arch the ribbon's band was tuned on (13's level name):
  /// a shorter title keeps the band's curve instead of a stronger one.
  final String? titleRef;

  /// Optical lift of the title in u (owner 2026-11-30: the 11 / 27 titles sat
  /// low, «المتصدرين»'s descenders touched the lower rim; 0.6u measured).
  final double titleLift;

  /// 13's first level name, on which the band's arch was measured.
  static const bandTitle = 'المستوى الأول';

  static const bgDark = 'assets/ui/coming_soon/background.webp';
  static const mosque = 'assets/ui/decor/mosque.webp';
  static const ribbonLight = 'assets/ui/achievements/ribbon_light.webp';

  /// Assets to precache before the entry animation.
  static List<String> assets(bool light) => [
    light ? practiceLightBg : bgDark,
    mosque,
    light ? ribbonLight : ribbonAsset,
  ];

  double _iv(double b, double e, [Curve c = Curves.easeOutCubic]) =>
      c.transform(((entry - b) / (e - b)).clamp(0.0, 1.0));

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, box) {
        final w = box.maxWidth;
        return Stack(
          clipBehavior: Clip.none,
          children: [
            Positioned.fill(
              key: const ValueKey('bg'),
              child: RepaintBoundary(
                child: light
                    ? Image(
                        image: AssetImage(practiceLightBg),
                        fit: BoxFit.fill,
                      )
                    : const Image(
                        image: AssetImage(bgDark),
                        fit: BoxFit.fill,
                        color: RateelColors.soonBgTone,
                        colorBlendMode: BlendMode.modulate,
                      ),
              ),
            ),
            // Mosque x 380–530 px, y 15–150 (redesign-d).
            Positioned(
              key: const ValueKey('mosque'),
              left: u * 40.6,
              top: u * 1.4,
              width: u * 26,
              height: u * 26 * 542 / 900,
              child: Opacity(
                opacity: _iv(0, 0.35),
                child: ShaderMask(
                  blendMode: BlendMode.dstIn,
                  shaderCallback: (r) => const LinearGradient(
                    begin: Alignment.topCenter,
                    end: Alignment.bottomCenter,
                    stops: [0.72, 0.95],
                    colors: [Color(0xFF000000), Color(0x00000000)],
                  ).createShader(r),
                  child: Image.asset(
                    mosque,
                    fit: BoxFit.contain,
                    color: light
                        ? RateelColors.pracLMosque
                        : RateelColors.achMosque,
                    colorBlendMode: BlendMode.srcIn,
                  ),
                ),
              ),
            ),
            Positioned(
              key: const ValueKey('ribbon'),
              left:
                  (w - u * 76) / 2 + u * 7.5, // critic v4: clear of the mosque
              top: u * 2.5 - u * 2 * (1 - _iv(0, 0.3, Curves.easeOutBack)),
              width: u * 76,
              height: u * 12.0,
              child: Opacity(
                opacity: _iv(0, 0.2),
                child: RepaintBoundary(
                  // Owner 2026-11-29: the title arched along the ribbon and
                  // filling it as the reference (both themes).
                  child: LeaderRibbon(
                    u: u * 0.85,
                    title: title,
                    titleRef: titleRef,
                    titleScale: light ? 1.03 : 1.06, // critic v4
                    // follows the band's centre line (measured)
                    sagScale: 1.75,
                    stretchX: light ? 1.15 : 1.06,
                    asset: light ? ribbonLight : ribbonAsset,
                    titleColors: light
                        ? const [Color(0xFF6A3E12), Color(0xFF4A2A0C)]
                        : null,
                    titleShadow: !light,
                    // Owner review 7: text centre ≈ band centre + 2px.
                    centre:
                        (light ? 0.424 : 0.427) -
                        titleLift / 12, // box height 12u
                  ),
                ),
              ),
            ),
            if (subtitle != null)
              Positioned(
                key: const ValueKey('subtitle'),
                left: u * 15,
                right: 0,
                top: u * 14.8,
                height: u * 4.4,
                child: Opacity(
                  opacity: _iv(0.05, 0.35),
                  child: GoldSubtitle(
                    u: u,
                    text: subtitle!,
                    color: subtitleColor,
                  ),
                ),
              ),
          ],
        );
      },
    );
  }
}
