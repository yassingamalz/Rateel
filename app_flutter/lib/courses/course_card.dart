import 'dart:math' as math;
import 'dart:ui' show lerpDouble;

import 'package:flutter_svg/flutter_svg.dart';
import 'package:material_ui/material_ui.dart';

import '../theme/rateel_theme.dart';
import 'course_data.dart';

/// One course card of the path (reference 03). Sizes in u (1% of the screen
/// height), measured on the reference card (616×426 px base, u = 8.51 px).
class CourseCard extends StatefulWidget {
  const CourseCard({
    super.key,
    required this.course,
    required this.u,
    required this.unlock,
    required this.breath,
    required this.progress,
    required this.lockShake,
    required this.onTap,
    this.onLongPress,
    this.artSet,
    this.number = 1,
    this.widthU = 72.4,
    this.heightU = 50,
    this.pill = 'مبتدئ',
    this.subtitle,
  });

  /// Text under the title (null: the description of the course).
  final String? subtitle;

  /// Text of the level pill: «مقترح لك» on the course suggested by the
  /// level of the first start (owner, decision page r3).
  final String pill;

  final Course course;
  final double u;

  /// 0 = locked, 1 = unlocked (gold rim, level pill, play and progress). In
  /// between during the unlock of the completion sequence.
  final double unlock;

  /// 0..1, breathing glow of the active rim.
  final double breath;

  /// Displayed progress (animated on entry).
  final double progress;

  /// -1..1, horizontal shake of the lock.
  final double lockShake;
  final VoidCallback onTap;
  final VoidCallback? onLongPress;

  /// Illustrated card style (owner's mockup, 2026-11-21): a large course
  /// illustration on the left fading into the card, a gold arc, text on the
  /// right. `green`, `gold`, `abstract` or `emblem` (`assets/ui/course_art/<set>/`);
  /// null = the reference-03 card.
  final String? artSet;

  /// Course number (1-based), for the illustration file.
  final int number;

  /// Card width in u (the illustrated cards are narrower).
  final double widthU;

  /// Card height in u (illustrated cards: 42u, owner 2026-11-24).
  final double heightU;

  @override
  State<CourseCard> createState() => _CourseCardState();
}

/// Light lock disc variant of the course cards: `a` cream + gold padlock,
/// `b` gold disc + brown padlock (review: `?courseLock=a|b`).
String courseLockLight = 'b'; // owner 2026-11-29: B

class _CourseCardState extends State<CourseCard> {
  bool _down = false;

  /// Theme position (0 dark, 1 light), set at every build (LIGHT-THEME.md).
  AppPal _p = const AppPal(0);

  // Settings «حجم الخط» (screen 23) applies here too (E4, owner 2026-11-30:
  // 90–110%); the texts stay inside their art boxes.
  @override
  Widget build(BuildContext context) => _build(context);

  Widget _build(BuildContext context) {
    _p = appPal(context);
    final p = _p;
    final u = widget.u;
    final c = widget.course;
    final t = widget.unlock;
    // Content cross-fades: locked layout out first, unlocked layout in after.
    final lockedOpacity = (1 - t / 0.5).clamp(0.0, 1.0);
    final activeOpacity = ((t - 0.4) / 0.5).clamp(0.0, 1.0);
    final radius = BorderRadius.circular(u * 4.7);
    return Semantics(
      button: true,
      label: c.title,
      child: GestureDetector(
        onTapDown: (_) => setState(() => _down = true),
        onTapCancel: () => setState(() => _down = false),
        onTapUp: (_) => setState(() => _down = false),
        onTap: widget.onTap,
        onLongPress: widget.onLongPress,
        child: AnimatedScale(
          scale: _down ? 0.97 : 1,
          duration: const Duration(milliseconds: 120),
          curve: Curves.easeOut,
          child: Container(
            decoration: BoxDecoration(
              borderRadius: radius,
              boxShadow: [
                // 1.5 px dark contact line under the card.
                BoxShadow(
                  color: p.c(RateelColors.cardContact, RateelLight.cardRimSide),
                  offset: Offset(0, u * 0.18),
                ),
                BoxShadow(
                  color: p.c(
                    Colors.black.withValues(alpha: 0.40),
                    RateelLight.railShade.withValues(alpha: 0.14),
                  ),
                  blurRadius: u * 2.2,
                  offset: Offset(0, u * 0.6),
                ),
                if (t > 0)
                  BoxShadow(
                    color: RateelColors.gold.withValues(
                      alpha:
                          t * lerpDouble(0.0, 0.10, widget.breath)! +
                          // Flash of light when the course unlocks.
                          0.35 * math.sin(math.pi * t),
                    ),
                    blurRadius: u * 2.4,
                  ),
              ],
            ),
            child: ClipRRect(
              borderRadius: radius,
              child: Stack(
                fit: StackFit.expand,
                children: [
                  DecoratedBox(
                    decoration: BoxDecoration(
                      gradient: LinearGradient(
                        begin: Alignment.topCenter,
                        end: Alignment.bottomCenter,
                        stops: const [0, 0.5, 0.72, 1],
                        colors: [
                          p.c(RateelColors.cardTop, RateelLight.cardTop),
                          p.c(RateelColors.cardMid, RateelLight.cardMid),
                          p.c(RateelColors.cardLow, RateelLight.cardMid),
                          p.c(RateelColors.cardBottom, RateelLight.cardBottom),
                        ],
                      ),
                    ),
                  ),
                  // Glass sheen: edges slightly lighter than the middle
                  // (dark only).
                  if (!p.light)
                    const DecoratedBox(
                      decoration: BoxDecoration(
                        gradient: LinearGradient(
                          stops: [0, 0.15, 0.85, 1],
                          colors: [
                            Color(0x400A4A36),
                            Color(0x000A4A36),
                            Color(0x000A4A36),
                            Color(0x400A4A36),
                          ],
                        ),
                      ),
                    ),
                  _pattern(u),
                  if (widget.artSet != null) _art(u),
                  if (lockedOpacity > 0)
                    ..._fade(
                      lockedOpacity,
                      widget.artSet != null
                          ? _illustratedText(u, active: false)
                          : _lockedContent(u),
                    ),
                  if (t > 0)
                    ..._fade(
                      activeOpacity,
                      widget.artSet != null
                          ? _illustratedActive(u)
                          : _activeContent(u),
                    ),
                  if (t < 1) _lock(u),
                  _rim(u, radius, t),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }

  /// Faint tone-on-tone lattice along the bottom (CR-07, tinted emerald).
  Widget _pattern(double u) {
    final h = u * 72.4 * 392 / 2172;
    return Positioned(
      left: 0,
      right: 0,
      bottom: -u * 3,
      height: h,
      child: IgnorePointer(
        child: ShaderMask(
          blendMode: BlendMode.dstIn,
          shaderCallback: (r) => const LinearGradient(
            begin: Alignment.topCenter,
            end: Alignment.bottomCenter,
            stops: [0.35, 0.85],
            colors: [Color(0x00000000), Color(0xFF000000)],
          ).createShader(r),
          child: SvgPicture.asset(
            'assets/ui/decor/card_pattern.svg',
            fit: BoxFit.fill,
            colorFilter: ColorFilter.mode(
              _p.c(
                RateelColors.cardPattern,
                RateelLight.lattice.withValues(alpha: 0.7),
              ),
              BlendMode.srcIn,
            ),
          ),
        ),
      ),
    );
  }

  List<Widget> _fade(double opacity, List<Widget> children) => [
    for (final w in children)
      if (w is Positioned)
        Positioned(
          left: w.left,
          top: w.top,
          right: w.right,
          bottom: w.bottom,
          width: w.width,
          height: w.height,
          child: Opacity(opacity: opacity, child: w.child),
        )
      else
        Opacity(opacity: opacity, child: w),
  ];

  Widget _rim(double u, BorderRadius radius, double t) => IgnorePointer(
    child: CustomPaint(
      painter: _RimPainter(radius: radius.topLeft.x, t: t, u: u, light: _p.t),
    ),
  );

  /// Illustration on the left, fading out towards the text.
  Widget _art(double u) {
    final set = widget.artSet!;
    // The green set only has courses 1–3: the others use the gold set.
    final n = widget.number;
    final folder = set == 'green' && n > 3 ? 'gold' : set;
    final file =
        'assets/ui/course_art/$folder/course_${n.toString().padLeft(2, '0')}.webp';
    // Owner, 2026-11-21 (style D, background): the course art, enlarged, comes
    // in from the left edge of the card as a translucent background (45%) and
    // fades out towards the text. No gold arc.
    // Box scaled with the card height (46u on a 50u card).
    final h = widget.heightU;
    // The glowing gold lines of the map (owner, 2026-12-26): same place and
    // fade, brighter than the filled emblems; copper on the light cards.
    final glow = set == 'glow';
    return Positioned(
      left: -u * h * (glow ? 0.07 : 0.12),
      top: u * h * (glow ? 0.05 : -0.04),
      width: u * h * (glow ? 0.8 : 0.92),
      height: u * h * (glow ? 0.8 : 0.92),
      child: IgnorePointer(
        child: Opacity(
          opacity: glow ? 0.95 : 0.45,
          child: ShaderMask(
            blendMode: BlendMode.dstIn,
            shaderCallback: (r) => LinearGradient(
              // The lines are gone before the longest names begin.
              stops: [0, 0.45, glow ? 0.86 : 0.92],
              colors: const [
                Color(0xFF000000),
                Color(0xFF000000),
                Color(0x00000000),
              ],
            ).createShader(r),
            // New courses (13–15) have no art yet: nothing.
            child: Image.asset(
              file,
              fit: BoxFit.contain,
              color: glow && _p.light ? RateelLight.ringEdge : null,
              colorBlendMode: BlendMode.srcIn,
              errorBuilder: (_, _, _) => const SizedBox.shrink(),
            ),
          ),
        ),
      ),
    );
  }

  /// Title (up to two lines), small gold divider and description on the right
  /// half of an illustrated card.
  List<Widget> _illustratedText(double u, {required bool active}) {
    final c = widget.course;
    // Owner, 2026-11-24: wider-than-tall cards (62u × 42u). Title (up to two
    // lines), divider and a two-line description flow from the top.
    return [
      Positioned(
        right: u * 3.5,
        width: u * 36,
        top: u * 11.4,
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          mainAxisSize: MainAxisSize.min,
          children: [
            LinesKeptText(
              c.title,
              maxLines: 2,
              style:
                  readex(
                    u * 4.4,
                    weight: 560,
                    color: _p.c(titleCream, RateelLight.ink),
                  ).copyWith(
                    height: 1.15,
                    shadows: _p.light ? null : titleShadows(u),
                  ),
            ),
            Padding(
              padding: EdgeInsetsDirectional.only(
                start: u * 7,
                top: u * 0.8,
                bottom: u * 0.8,
              ),
              child: SvgPicture.asset(
                'assets/ui/decor/title_divider.svg',
                width: u * 22,
                height: u * 2.2,
                fit: BoxFit.fill,
                colorFilter: _p.light
                    ? const ColorFilter.mode(
                        RateelLight.copper,
                        BlendMode.srcIn,
                      )
                    : null,
              ),
            ),
            LinesKeptText(
              widget.subtitle ?? c.description,
              maxLines: 2,
              style: readex(
                u * 3.0,
                weight: 340,
                color: _p.c(RateelColors.cream, RateelLight.inkSoft),
              ).copyWith(height: 4.3 / 3.0),
            ),
          ],
        ),
      ),
    ];
  }

  /// Course in progress, illustrated: pill top right, text, play + progress.
  List<Widget> _illustratedActive(double u) {
    final base = _activeContent(u);
    // base: [pill, icon, title, rule, description, play, bar, percent]
    final pill = base[0] as Positioned;
    final play = base[5] as Positioned;
    final bar = base[6] as Positioned;
    final pct = base[7] as Positioned;
    // Play row 6.7u above the bottom edge (base layout: 39.8u on a 50u card).
    final dy = u * (widget.heightU - 6.7 - 39.8);
    Positioned down(Positioned p, {double? width}) => Positioned(
      left: p.left,
      right: p.right,
      top: p.top! + dy,
      width: width ?? p.width,
      height: p.height,
      child: p.child,
    );
    return [
      Positioned(
        right: u * 3.5,
        // Owner, 2026-11-30 (review page, 03): the pill sits 1u higher.
        top: pill.top! - u * 1.0,
        width: pill.width,
        height: pill.height,
        child: pill.child,
      ),
      ..._illustratedText(u, active: true),
      down(play),
      down(bar, width: u * (widget.widthU - 18.7 - 6.2 - 7.6)),
      down(pct),
    ];
  }

  List<Widget> _activeContent(double u) {
    final c = widget.course;
    final pct = (widget.progress * 100).round();
    return [
      // Level pill «مستوى مبتدئ» with a star.
      Positioned(
        left: u * 6.25,
        top: u * 4.3,
        width: u * 28.2,
        height: u * 6.1,
        child: Container(
          decoration: BoxDecoration(
            color: _p.c(RateelColors.pillFill, RateelLight.pillFill),
            borderRadius: BorderRadius.circular(u * 3.05),
            border: Border.all(
              color: _p.c(RateelColors.gold, RateelLight.gold),
              width: u * 0.23,
            ),
          ),
          // Reference: ~16 px from the rim to the star, ~20 px from the text to
          // the left rim; the text scales down rather than touch the rim
          // (owner, 2026-11-21, seen on the phone).
          padding: EdgeInsets.only(left: u * 2.3, right: u * 1.9),
          child: Row(
            textDirection: TextDirection.rtl,
            mainAxisAlignment: MainAxisAlignment.start,
            children: [
              Transform.translate(
                // Star centred on the body of the text (owner, 2026-11-24).
                offset: Offset(0, u * 0.15),
                child: ShaderMask(
                  blendMode: BlendMode.srcIn,
                  shaderCallback: (r) => const LinearGradient(
                    begin: Alignment.topCenter,
                    end: Alignment.bottomCenter,
                    colors: [
                      RateelColors.glyphGoldTop,
                      RateelColors.glyphGoldBottom,
                    ],
                  ).createShader(r),
                  child: SvgPicture.asset(
                    'assets/ui/glyphs/star.svg',
                    width: u * 3.6,
                    height: u * 3.6,
                  ),
                ),
              ),
              SizedBox(width: u * 1.0),
              Flexible(
                child: FittedBox(
                  fit: BoxFit.scaleDown,
                  // Readex sets Arabic low in its line box: lift it to the
                  // optical centre of the pill (owner, 2026-11-21).
                  child: Transform.translate(
                    offset: Offset(0, -u * 0.45),
                    child: Text(
                      widget.pill,
                      textDirection: TextDirection.rtl,
                      style: readex(
                        u * 3.0,
                        weight: 400,
                        color: _p.c(RateelColors.gold, RateelLight.ink),
                      ).copyWith(height: 1),
                    ),
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
      _icon(u, right: u * 5.3, top: u * 3.75, height: u * 8.3, width: u * 13.0),
      _title(u, c.title, centerY: u * 17.0),
      _rule(u, centerY: u * 23.6, right: u * 7.3, width: u * 51.5),
      _description(u, c.description, firstCenterY: u * 27.7),
      // Play button: gold ring, olive glass, gold triangle.
      Positioned(
        left: u * 10.3 - u * 4.05,
        top: u * 39.8 - u * 4.05,
        width: u * 8.1,
        height: u * 8.1,
        child: Container(
          decoration: BoxDecoration(
            shape: BoxShape.circle,
            color: _p.c(RateelColors.playFill, RateelLight.pillFill),
            border: Border.all(
              color: _p.c(RateelColors.goldHighlight, RateelLight.gold),
              width: u * 0.3,
            ),
          ),
          alignment: Alignment.center,
          child: ShaderMask(
            blendMode: BlendMode.srcIn,
            shaderCallback: (r) => const LinearGradient(
              begin: Alignment.topCenter,
              end: Alignment.bottomCenter,
              colors: [RateelColors.glyphGoldTop, RateelColors.glyphGoldBottom],
            ).createShader(r),
            child: SvgPicture.asset(
              'assets/ui/glyphs/play.svg',
              width: u * 5.3,
              height: u * 5.3,
            ),
          ),
        ),
      ),
      // Progress bar.
      Positioned(
        left: u * 18.7,
        top: u * 39.8 - u * 0.7,
        width: u * 40.4,
        height: u * 1.4,
        child: Container(
          decoration: BoxDecoration(
            color: _p.c(RateelColors.progressTrack, RateelLight.track),
            borderRadius: BorderRadius.circular(u * 0.7),
          ),
          alignment: Alignment.centerLeft,
          child: FractionallySizedBox(
            widthFactor: widget.progress.clamp(0.0, 1.0),
            heightFactor: 1,
            child: Container(
              decoration: BoxDecoration(
                color: RateelColors.progressFill,
                borderRadius: BorderRadius.circular(u * 0.7),
              ),
            ),
          ),
        ),
      ),
      Positioned(
        // Fixed right-aligned slot: «100%» keeps clear of the bar.
        right: u * 6.2,
        width: u * 6.0,
        top: u * 39.8 - u * 2,
        height: u * 4,
        child: FittedBox(
          fit: BoxFit.scaleDown,
          alignment: Alignment.centerRight,
          child: Text(
            '$pct%',
            textDirection: TextDirection.ltr,
            maxLines: 1,
            softWrap: false,
            style: readex(
              u * 2.7,
              weight: 400,
              color: _p.c(RateelColors.label, RateelLight.ink),
            ).copyWith(height: 1),
          ),
        ),
      ),
    ];
  }

  /// Lock disc of a locked card; it pops and fades out when the course
  /// unlocks.
  Widget _lock(double u) {
    final t = widget.unlock;
    final pop = 1 + 0.35 * math.sin(math.pi * (t * 1.4).clamp(0.0, 1.0));
    final w = Positioned(
      right: u * 8.1 - u * 3.9 + widget.lockShake * u * 0.8,
      top: u * 7.5 - u * 3.9,
      width: u * 7.8,
      height: u * 7.8,
      // The owner's lock badge (CR-10: cream padlock in a dark disc with a
      // green ring), owner 2026-11-21. Light theme (owner 2026-11-29: gold or
      // dark yellow, matching the card): drawn in code, see [_lightLock].
      child: _p.light
          ? _lightLock(u)
          : Image.asset('assets/ui/glyphs/lock_badge.webp'),
    );
    return Positioned(
      left: w.left,
      top: w.top,
      right: w.right,
      width: w.width,
      height: w.height,
      child: Opacity(
        opacity: (1 - t * 1.3).clamp(0.0, 1.0),
        child: Transform.scale(scale: pop, child: w.child),
      ),
    );
  }

  /// Light lock disc (owner 2026-11-29, variants to compare; review aid
  /// `?courseLock=a|b`): a cream disc with a gold rim and the library's gold
  /// padlock, or b gold disc (the count bubbles' gold) with a brown padlock.
  Widget _lightLock(double u) {
    final gold = courseLockLight == 'b';
    // c: cream disc, gold rim, brown padlock (owner comparing).
    final brown = courseLockLight == 'c';
    return DecoratedBox(
      decoration: BoxDecoration(
        shape: BoxShape.circle,
        gradient: LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: gold
              ? const [RateelColors.badgeTop, RateelColors.badge]
              : const [RateelLight.cardTop, RateelLight.pillFill],
        ),
        border: Border.all(
          color: gold ? RateelLight.rimGoldLight : RateelLight.gold,
          width: u * 0.3,
        ),
        boxShadow: [
          BoxShadow(
            color: RateelLight.railShade.withValues(alpha: 0.18),
            blurRadius: u * 0.8,
            offset: Offset(0, u * 0.25),
          ),
        ],
      ),
      child: Padding(
        padding: EdgeInsets.all(u * (gold || brown ? 1.7 : 1.4)),
        child: gold || brown
            ? SvgPicture.asset(
                'assets/ui/glyphs/lock.svg',
                theme: const SvgTheme(currentColor: RateelLight.railIcon),
              )
            : SvgPicture.asset('assets/ui/units/padlock_gold.svg'),
      ),
    );
  }

  List<Widget> _lockedContent(double u) {
    final c = widget.course;
    return [
      _icon(
        u,
        centerX: u * 72.4 * 0.479,
        top: u * 3.35,
        height: u * 9.3,
        width: u * 13,
      ),
      _title(u, c.title, centerY: u * 17.2, right: u * 5.35),
      _rule(u, centerY: u * 23.9, right: u * 6.4, width: u * 54.8),
      _description(u, c.description, firstCenterY: u * 28.2, right: u * 5.7),
    ];
  }

  Widget _icon(
    double u, {
    double? right,
    double? centerX,
    required double top,
    required double height,
    required double width,
  }) {
    final asset = widget.course.icon;
    final w = width;
    // Course icons (shared library, assets/ui/courses/): right-aligned on the
    // course in progress, centred on locked cards.
    final align = right != null ? Alignment.centerRight : Alignment.center;
    final child = asset == null
        ? const SizedBox.shrink()
        : asset.endsWith('.svg')
        ? SvgPicture.asset(asset, fit: BoxFit.contain, alignment: align)
        : Image.asset(asset, fit: BoxFit.contain, alignment: align);
    return Positioned(
      right: right,
      left: centerX == null ? null : centerX - w / 2,
      top: top,
      width: w,
      height: height,
      child: IgnorePointer(child: child),
    );
  }

  Widget _title(
    double u,
    String text, {
    required double centerY,
    double? right,
  }) {
    return Positioned(
      left: u * 4,
      right: right ?? u * 6.4,
      top: centerY - u * 4,
      height: u * 8,
      child: Align(
        alignment: Alignment.centerRight,
        child: FittedBox(
          fit: BoxFit.scaleDown,
          child: Text(
            text,
            textDirection: TextDirection.rtl,
            maxLines: 1,
            style: readex(
              u * 5.3,
              weight: 560,
              color: _p.c(titleCream, RateelLight.ink),
            ).copyWith(height: 1, shadows: _p.light ? null : titleShadows(u)),
          ),
        ),
      ),
    );
  }

  /// Thin gold rule under the title, fading at both ends.
  Widget _rule(
    double u, {
    required double centerY,
    required double right,
    required double width,
  }) {
    return Positioned(
      right: right,
      width: width,
      top: centerY - 1,
      height: 2,
      child: DecoratedBox(
        decoration: BoxDecoration(
          gradient: LinearGradient(
            stops: const [0, 0.35, 0.85, 1],
            colors: _p.light
                ? const [
                    Color(0x00C99561),
                    RateelLight.copper,
                    RateelLight.gold,
                    Color(0x00C99561),
                  ]
                : const [
                    Color(0x00F2B623),
                    RateelColors.gold,
                    RateelColors.goldHighlight,
                    Color(0x00F2B623),
                  ],
          ),
        ),
      ),
    );
  }

  Widget _description(
    double u,
    String text, {
    required double firstCenterY,
    double? right,
  }) {
    final lineH = u * 4.95;
    return Positioned(
      left: u * 15.5,
      right: right ?? u * 6.4,
      top: firstCenterY - lineH / 2,
      height: lineH * 2,
      child: Text(
        text,
        textDirection: TextDirection.rtl,
        textAlign: TextAlign.right,
        maxLines: 2,
        overflow: TextOverflow.ellipsis,
        style: readex(
          u * 3.4,
          weight: 340,
          color: _p.c(RateelColors.cream, RateelLight.inkSoft),
        ).copyWith(height: lineH / (u * 3.4)),
      ),
    );
  }
}

/// Card rim. Locked: 4 px emerald glass edge, lighter at the top and bright at
/// the bottom (#2F6954 → #27654F → #559174). Unlocked: 4 px muted gold rim
/// (cardRimGold 1.6 px outside, cardRimGoldInner 2.4 px inside). [t] blends
/// them.
class _RimPainter extends CustomPainter {
  _RimPainter({
    required this.radius,
    required this.t,
    required this.u,
    this.light = 0,
  });

  final double radius;
  final double t;

  /// Theme position: the locked emerald rim becomes the tan card rim of 08.
  final double light;

  /// 1% of the screen height: rim widths scale with the screen (owner,
  /// 2026-11-21: fixed pixels looked far too thick on the phone).
  final double u;

  @override
  void paint(Canvas canvas, Size size) {
    final rect = Offset.zero & size;
    RRect inset(double d) =>
        RRect.fromRectAndRadius(rect.deflate(d), Radius.circular(radius - d));
    if (t < 1) {
      canvas.drawRRect(
        inset(u * 0.235),
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = u * 0.47
          ..shader = LinearGradient(
            begin: Alignment.topCenter,
            end: Alignment.bottomCenter,
            stops: const [0, 0.85, 1],
            colors: [
              Color.lerp(
                RateelColors.cardRimTop,
                RateelLight.cardRim,
                light,
              )!.withValues(alpha: 1 - t),
              Color.lerp(
                RateelColors.cardRim,
                RateelLight.cardRim,
                light,
              )!.withValues(alpha: 1 - t),
              Color.lerp(
                RateelColors.cardRimBottom,
                RateelLight.cardRimSide,
                light,
              )!.withValues(alpha: 1 - t),
            ],
          ).createShader(rect),
      );
    }
    if (t > 0) {
      canvas.drawRRect(
        inset(u * 0.095),
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = u * 0.19
          ..color = RateelColors.cardRimGold.withValues(alpha: t),
      );
      canvas.drawRRect(
        inset(u * 0.33),
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = u * 0.28
          ..color = RateelColors.cardRimGoldInner.withValues(alpha: t),
      );
    }
  }

  @override
  bool shouldRepaint(_RimPainter old) =>
      old.t != t || old.radius != radius || old.u != u || old.light != light;
}

/// Text that follows the text size of settings 23 (E4, owner 2026-11-30) but
/// keeps the number of lines it has at 100%: on a fixed art card a bigger
/// size must not push a title onto a second line or a description into the
/// progress row. Grows as much as it can (up to the setting) without adding a
/// line; right-aligned RTL, ellipsis after [maxLines].
class LinesKeptText extends StatelessWidget {
  const LinesKeptText(
    this.text, {
    super.key,
    required this.style,
    required this.maxLines,
  });

  final String text;
  final TextStyle style;
  final int maxLines;

  @override
  Widget build(BuildContext context) {
    final scaler = MediaQuery.textScalerOf(context);
    final target = scaler.scale(100) / 100;
    return LayoutBuilder(
      builder: (context, box) {
        int lines(double k) {
          final tp = TextPainter(
            text: TextSpan(text: text, style: style),
            textDirection: TextDirection.rtl,
            textAlign: TextAlign.right,
            maxLines: maxLines,
            ellipsis: '…',
            textScaler: TextScaler.linear(k),
          )..layout(maxWidth: box.maxWidth);
          final n = tp.computeLineMetrics().length;
          tp.dispose();
          return n;
        }

        var k = target;
        if (target > 1 && box.maxWidth.isFinite) {
          final base = lines(1);
          if (lines(target) > base) {
            var lo = 1.0, hi = target;
            for (var i = 0; i < 6; i++) {
              final mid = (lo + hi) / 2;
              if (lines(mid) > base) {
                hi = mid;
              } else {
                lo = mid;
              }
            }
            k = lo;
          }
        }
        return Text(
          text,
          textDirection: TextDirection.rtl,
          textAlign: TextAlign.right,
          maxLines: maxLines,
          overflow: TextOverflow.ellipsis,
          textScaler: TextScaler.linear(k),
          style: style,
        );
      },
    );
  }
}
