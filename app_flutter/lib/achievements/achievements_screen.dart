import 'dart:math' as math;

import 'package:flutter_svg/flutter_svg.dart';
import 'package:material_ui/material_ui.dart';

import '../badges/badge_data.dart';
import '../badges/badges_screen.dart'
    show
        ArchPanelPainter,
        BadgesScreen,
        BadgeProgressBar,
        DragScroll,
        GoldDivider,
        RewardBox;
import '../core/app_settings.dart';
import '../core/haptics.dart';
import '../core/sounds.dart';
import '../gamification/points.dart';
import '../lessons/lesson_decor.dart' show LessonPal;
import '../practice/practice_screen.dart' show practiceLightBg;
import '../theme/rateel_theme.dart';
import 'achievement_data.dart';
import 'level_screen.dart';

/// Screen 13, achievements (الإنجازات). Reference (visual only):
/// docs/flutter/screens/13-achievements/redesign-*-{dark,light}.webp (1844×853,
/// owner 2026-11-28), plan §11 in docs/flutter/screens/13-achievements.md. Geometry in u = 1% of the height,
/// measured on the reference (u = 8.53 px). Data from the app (points, levels:
/// `gamification/points.dart`; achievements: `achievement_data.dart`), never
/// from the reference.
class AchievementsScreen extends StatefulWidget {
  const AchievementsScreen({super.key});

  /// Review aid: `?achTab=badges|points|collection` opens that tab at start
  /// (`badges` opens screen 27 above 13).
  static String? startTab;

  /// Review aid: `?pointsTo=950` sets the points once the screen is open
  /// (plays the level-up when a level is crossed).
  static int? pointsTo;

  @override
  State<AchievementsScreen> createState() => _AchievementsScreenState();
}

enum _Tab { achievements, badges, points, collection }

const _tabLabels = ['الإنجازات', 'الأوسمة', 'النقاط', 'المجموعة'];

/// Theme of the screen: 0 dark, 1 light (`AppSettings.light`, the toggle of 23).
LessonPal get _p => LessonPal(AppSettings.light.value ? 1 : 0);

/// Cream text (dark) / brown ink (light).
Color get _ink => _p.c(RateelColors.leaderText, RateelColors.pracLInk);

/// Geometry of the redesign, in u (1 % of the height), measured on
/// `redesign-b-points-dark.webp` (1844×853, content area 0–1685 px).
abstract final class AchMetrics {
  // Header panel x 105–1645, y 125–272; ogee arch 540–1160, apex y ≈ 2.
  static const panelLeft = 12.3, panelRight = 4.7, panelTop = 14.7;
  static const panelH = 17.2, panelRadius = 6.6;
  static const archHalf = 36.3, archRise = 14.4;
  // Mosque in the arch, x 765–945, base faded at ≈ 158 px.
  static const mosqueW = 33.0, mosqueTop = 3.4; // light: 42u, 1.0u (critic v4)
  // Points medal: disc centre (253, 150), 17u wide; label centre y 243.
  static const pointsCx = 29.7, pointsW = 15.1, pointsDiscCy = 17.2;
  static const pointsLabelCy = 29.0;
  // Level medal: disc centre (1525, 135), 15.2u wide; labels y 207 / 243.
  static const levelRightCx = 18.8, levelW = 13.0, levelDiscCy = 15.2;
  static const levelLabelCy = 25.0, nextLabelCy = 29.0;
  // Level bar x 412–1376, y 170–200.
  static const barLeft = 48.3, barRight = 36.2, barTop = 19.9, barH = 3.5;
  // Tabs x 105–1640, y 292–368.
  static const tabsLeft = 12.3, tabsRight = 5.3, tabsTop = 34.2, tabsH = 8.9;
  // Content below the tabs.
  static const contentTop = 44.0;
}

class _AchievementsScreenState extends State<AchievementsScreen>
    with TickerProviderStateMixin {
  late final AnimationController _entry = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 1500),
  );
  late final AnimationController _levelFx = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 1100),
  );
  _Tab _tab = _Tab.achievements;
  bool _precached = false;
  int _level = levelOf(userPoints.value);

  @override
  void initState() {
    super.initState();
    userPoints.addListener(_onPoints);
    AppSettings.light.addListener(_onTheme);
    switch (AchievementsScreen.startTab) {
      case 'points':
        _tab = _Tab.points;
      case 'collection':
        _tab = _Tab.collection;
    }
  }

  void _onTheme() => setState(() {});

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_precached) return;
    _precached = true;
    final assets = <String>{
      _blankGold,
      kitPadlock,
      _bgDark,
      practiceLightBg,
      for (final a in achievements) achievementEmblem(a),
      for (final a in achievements) achievementEmblemStart(a),
    };
    Future.wait(
      [for (final a in assets) precacheImage(AssetImage(a), context)],
    ).timeout(const Duration(seconds: 2), onTimeout: () => []).whenComplete(() {
      if (!mounted) return;
      _entry.forward().whenComplete(() {
        final to = AchievementsScreen.pointsTo;
        if (to != null && mounted) {
          AchievementsScreen.pointsTo = null;
          Future<void>.delayed(const Duration(milliseconds: 400), () {
            if (mounted) userPoints.value = to;
          });
        }
      });
      if (LevelScreen.startLevel != null) {
        final l = LevelScreen.startLevel!;
        LevelScreen.startLevel = null;
        Future<void>.delayed(const Duration(milliseconds: 100), () {
          if (mounted) Navigator.of(context).push(_fade(LevelScreen(level: l)));
        });
      }
      if (AchievementsScreen.startTab == 'badges') {
        AchievementsScreen.startTab = null;
        Future<void>.delayed(const Duration(milliseconds: 100), () {
          if (mounted) _openBadges();
        });
      }
    });
  }

  @override
  void dispose() {
    userPoints.removeListener(_onPoints);
    AppSettings.light.removeListener(_onTheme);
    _entry.dispose();
    _levelFx.dispose();
    super.dispose();
  }

  double _iv(double begin, double end, [Curve curve = Curves.easeOutCubic]) =>
      curve.transform(((_entry.value - begin) / (end - begin)).clamp(0.0, 1.0));

  /// Level up: a short gold burst on the level emblem, sound and haptics (the
  /// same as the badge celebration of 27). One-shot, no endless animation.
  void _onPoints() {
    final l = levelOf(userPoints.value);
    if (l > _level) {
      _levelFx.forward(from: 0);
      Sounds.passed();
      Haptics.success();
    }
    setState(() => _level = l);
  }

  void _openBadges() {
    Haptics.tap();
    Navigator.of(context).push(_fade(const BadgesScreen()));
  }

  void _openLevel() {
    Haptics.tap();
    Navigator.of(context).push(_fade(LevelScreen(level: _level)));
  }

  void _pickTab(int i) {
    final t = _Tab.values[i];
    if (t == _Tab.badges) {
      _openBadges(); // 27 opens full screen, the tab keeps its place
      return;
    }
    if (t == _tab) return;
    Haptics.tap();
    setState(() => _tab = t);
  }

  @override
  Widget build(BuildContext context) {
    final p = _p;
    return LayoutBuilder(
      builder: (context, box) {
        final u = box.maxHeight / 100;
        final w = box.maxWidth;
        return AnimatedBuilder(
          animation: _entry,
          builder: (context, _) => Stack(
            clipBehavior: Clip.none,
            children: [
              // Background of 30 / 31 (gold oval, lattice corners, wave,
              // mosque): the reference's whole decor.
              Positioned.fill(
                key: const ValueKey('bg'),
                child: RepaintBoundary(
                  child: p.t > 0.5
                      ? Image(
                          image: AssetImage(practiceLightBg),
                          fit: BoxFit.fill,
                        )
                      : const Image(
                          image: AssetImage(_bgDark),
                          fit: BoxFit.fill,
                          color: RateelColors.soonBgTone,
                          colorBlendMode: BlendMode.modulate,
                        ),
                ),
              ),
              _header(u, w),
              Positioned(
                key: const ValueKey('tabs'),
                left: u * AchMetrics.tabsLeft,
                right: u * AchMetrics.tabsRight,
                top: u * AchMetrics.tabsTop + u * 1.2 * (1 - _iv(0.15, 0.5)),
                height: u * AchMetrics.tabsH,
                child: Opacity(
                  opacity: _iv(0.15, 0.5),
                  child: RepaintBoundary(
                    child: _TabBar(
                      u: u,
                      selected: _tab.index,
                      onPick: _pickTab,
                    ),
                  ),
                ),
              ),
              Positioned(
                key: const ValueKey('content'),
                left: 0,
                right: 0,
                top: u * AchMetrics.contentTop + u * 1.2 * (1 - _iv(0.3, 0.7)),
                bottom: 0,
                child: Opacity(
                  opacity: _iv(0.3, 0.7),
                  child: AnimatedSwitcher(
                    duration: const Duration(milliseconds: 380),
                    switchInCurve: Curves.easeOutCubic,
                    transitionBuilder: (child, a) => FadeTransition(
                      opacity: a,
                      child: ScaleTransition(
                        scale: Tween(begin: 0.96, end: 1.0).animate(a),
                        child: child,
                      ),
                    ),
                    child: switch (_tab) {
                      _Tab.achievements => _AchievementsRow(
                        key: ValueKey('t-ach-${p.t}'),
                        u: u,
                        entry: _entry,
                        onOpen: _showDetail,
                      ),
                      _Tab.points => _PointsTab(
                        key: ValueKey('t-pts-${p.t}'),
                        u: u,
                      ),
                      _Tab.collection => _CollectionTab(
                        key: ValueKey('t-col-${p.t}'),
                        u: u,
                        onOpen: _showDetail,
                      ),
                      _Tab.badges => const SizedBox.shrink(),
                    },
                  ),
                ),
              ),
            ],
          ),
        );
      },
    );
  }

  void _showDetail(CollectionItem item) {
    Haptics.tap();
    showGeneralDialog<void>(
      context: context,
      barrierDismissible: true,
      barrierLabel: 'close',
      barrierColor: Colors.black.withValues(alpha: 0.55),
      transitionDuration: const Duration(milliseconds: 260),
      pageBuilder: (context, a, b) => _DetailDialog(item: item),
      transitionBuilder: (context, a, b, child) => FadeTransition(
        opacity: CurvedAnimation(parent: a, curve: Curves.easeOut),
        child: ScaleTransition(
          scale: Tween(
            begin: 0.94,
            end: 1.0,
          ).animate(CurvedAnimation(parent: a, curve: Curves.easeOutCubic)),
          child: child,
        ),
      ),
    );
  }

  // ----------------------------------------------------------------- header

  Widget _header(double u, double w) {
    final p = _p;
    final k = _iv(0, 0.4);
    final points = userPoints.value;
    final level = _level;
    final next = pointsToNext(points);
    final panelL = u * AchMetrics.panelLeft;
    final panelR = w - u * AchMetrics.panelRight;
    final cx = (panelL + panelR) / 2;
    double medalH(double wu) => u * wu * 512 / 487;
    return Stack(
      key: const ValueKey('header'),
      clipBehavior: Clip.none,
      children: [
        Positioned(
          left: panelL,
          right: u * AchMetrics.panelRight,
          top: u * AchMetrics.panelTop + u * 1.2 * (1 - k),
          height: u * AchMetrics.panelH,
          child: Opacity(
            opacity: k,
            child: RepaintBoundary(
              child: CustomPaint(
                painter: ArchPanelPainter(
                  u: u,
                  radiusU: AchMetrics.panelRadius,
                  archHalfU: AchMetrics.archHalf,
                  archRiseU: AchMetrics.archRise,
                  innerArch: false,
                  onion: true,
                  glowAlpha: p.d(0.15, 0.10),
                  shadowAlpha: p.d(0.4, 0.08),
                  fill: p.t > 0.5
                      ? const [
                          RateelColors.achLPanelTop,
                          RateelColors.achLPanelBottom,
                          RateelColors.achLPanelBottom,
                        ]
                      : null,
                  rim: p.t > 0.5
                      ? const [
                          RateelColors.achLRimEdge,
                          RateelColors.achLRimCore,
                          RateelColors.achLRimLight,
                        ]
                      : null,
                ),
              ),
            ),
          ),
        ),
        // Mosque in the arch (the 31 mosque, beige in the light theme).
        Positioned(
          // Critic v3: composition 1.6u (light 3.6u) right of the apex, base
          // clipped at the bar top (19.9u) so it rests on the bar.
          left: cx + u * p.d(1.6, 3.6) - u * p.d(AchMetrics.mosqueW, 42) / 2,
          top: u * p.d(AchMetrics.mosqueTop, 1.0),
          width: u * p.d(AchMetrics.mosqueW, 42),
          height: u * (19.9 - p.d(AchMetrics.mosqueTop, 1.0)),
          child: Opacity(
            opacity: k,
            child: IgnorePointer(
              child: ShaderMask(
                blendMode: BlendMode.dstIn,
                shaderCallback: (r) => LinearGradient(
                  begin: Alignment.topCenter,
                  end: Alignment.bottomCenter,
                  stops: p.t > 0.5 ? const [0.70, 1.0] : const [0.55, 1.0],
                  colors: const [Color(0xFF000000), Color(0x00000000)],
                ).createShader(r),
                // Owner 2026-11-29: the reference's mosque (one minaret, one
                // big dome) from the library, larger and resting on the bar.
                child: Opacity(
                  opacity: p.d(0.75, 0.9),
                  child: Image.asset(
                    p.t > 0.5
                        ? 'assets/ui/decor/mosque_v2_light.webp'
                        : 'assets/ui/decor/mosque_v2_dark.webp',
                    fit: BoxFit.fitWidth,
                    alignment: Alignment.topCenter,
                    color: p.t > 0.5 ? const Color(0xFFE0C092) : null,
                    colorBlendMode: p.t > 0.5 ? BlendMode.srcIn : null,
                  ),
                ),
              ),
            ),
          ),
        ),
        // Points (left): empty gold medal of the library, number in code.
        Positioned(
          left: u * (AchMetrics.pointsCx - AchMetrics.pointsW / 2),
          top: u * AchMetrics.pointsDiscCy - medalH(AchMetrics.pointsW) * 0.40,
          width: u * AchMetrics.pointsW,
          height: medalH(AchMetrics.pointsW),
          child: Opacity(
            opacity: k,
            child: _MedalNumber(
              u: u,
              glow: true,
              child: _entry.value > 0.12
                  ? TweenAnimationBuilder<double>(
                      tween: Tween(begin: 0, end: points.toDouble()),
                      duration: const Duration(milliseconds: 750),
                      curve: Curves.easeOutCubic,
                      builder: (context, v, _) => _num(u, v.round(), 5.6),
                    )
                  : _num(u, 0, 5.6),
            ),
          ),
        ),
        _centred(
          u,
          left: u * (AchMetrics.pointsCx - 12),
          width: u * 24,
          cy: AchMetrics.pointsLabelCy,
          child: Opacity(opacity: k, child: _label(u, 'النقاط', 3.9)),
        ),
        // Level (right): the same medal; tap opens the level page.
        Positioned(
          left: w - u * (AchMetrics.levelRightCx + AchMetrics.levelW / 2),
          top: u * AchMetrics.levelDiscCy - medalH(AchMetrics.levelW) * 0.40,
          width: u * AchMetrics.levelW,
          height: medalH(AchMetrics.levelW),
          child: Opacity(
            opacity: k,
            child: GestureDetector(
              behavior: HitTestBehavior.opaque,
              onTap: _openLevel,
              child: AnimatedBuilder(
                animation: _levelFx,
                builder: (context, _) {
                  final t = _levelFx.value;
                  final bump = math.sin(math.pi * t.clamp(0.0, 1.0));
                  return Transform.scale(
                    scale: 1 + 0.22 * bump,
                    child: DecoratedBox(
                      decoration: BoxDecoration(
                        shape: BoxShape.circle,
                        boxShadow: [
                          BoxShadow(
                            color: RateelColors.goldHighlight.withValues(
                              alpha: 0.55 * bump,
                            ),
                            blurRadius: u * 5 * bump,
                            spreadRadius: u * 1.2 * bump,
                          ),
                        ],
                      ),
                      child: _MedalNumber(
                        u: u,
                        glow: true,
                        child: _num(u, level, 6.6),
                      ),
                    ),
                  );
                },
              ),
            ),
          ),
        ),
        _centred(
          u,
          left: w - u * (AchMetrics.levelRightCx + 12),
          width: u * 24,
          cy: AchMetrics.levelLabelCy,
          child: GestureDetector(
            onTap: _openLevel,
            child: Opacity(opacity: k, child: _label(u, 'المستوى', 3.9)),
          ),
        ),
        _centred(
          u,
          left: w - u * (AchMetrics.levelRightCx + 12),
          width: u * 24,
          cy: AchMetrics.nextLabelCy,
          child: Opacity(
            opacity: k,
            child: Text(
              next == 0 ? 'المستوى الأقصى' : '\u2066$next\u2069 للتالي',
              maxLines: 1,
              textDirection: TextDirection.rtl,
              style: readex(
                u * 3.0,
                weight: 560,
                color: p.c(
                  RateelColors.setGoldTop,
                  RateelColors.pracLDoneBottom,
                ),
              ),
            ),
          ),
        ),
        // Progress through the level (owner: level progress, not unlocked / total).
        Positioned(
          left: u * AchMetrics.barLeft,
          right: u * AchMetrics.barRight,
          top: u * (AchMetrics.barTop - p.d(0, 0.2)),
          height: u * (AchMetrics.barH + p.d(0, 0.4)),
          child: Opacity(
            opacity: k,
            child: _entry.value > 0.3
                ? BadgeProgressBar(
                    u: u,
                    share: levelShare(points),
                    track: p.t > 0.5 ? RateelColors.achLBarTrack : null,
                    rim: p.t > 0.5 ? RateelColors.achLTabRim : null,
                  )
                : const SizedBox.shrink(),
          ),
        ),
      ],
    );
  }

  /// A child centred on the line [cy] (u); Readex sets Arabic low, so the box
  /// is lifted a little (LESSONS-LEARNED).
  Widget _centred(
    double u, {
    required double left,
    required double width,
    required double cy,
    required Widget child,
  }) => Positioned(
    left: left,
    width: width,
    top: u * (cy - 3) - u * 0.35,
    height: u * 6,
    child: Center(
      child: FittedBox(fit: BoxFit.scaleDown, child: child),
    ),
  );

  Widget _num(double u, int n, double size) => Directionality(
    textDirection: TextDirection.ltr,
    child: Text(
      '$n',
      maxLines: 1,
      style: readex(u * size, weight: 700, color: RateelColors.countText),
    ),
  );

  Widget _label(double u, String text, double size) => Text(
    text,
    maxLines: 1,
    style: readex(
      u * size,
      weight: 560,
      color: _ink,
    ).copyWith(shadows: _p.t > 0.5 ? null : titleShadows(u)),
  );
}

const _bgDark = 'assets/ui/coming_soon/background.webp';

const _blankGold = 'assets/ui/badges/blank_gold.webp';

/// The library's empty gold medal with [child] (a number) on its disc.
class _MedalNumber extends StatelessWidget {
  const _MedalNumber({required this.u, required this.child, this.glow = false});
  final double u;
  final Widget child;

  /// Warm halo behind the header medals (critic v1: gold 25 %, blur 2.2u).
  final bool glow;

  @override
  Widget build(BuildContext context) {
    return Stack(
      fit: StackFit.expand,
      children: [
        if (glow)
          Align(
            alignment: const Alignment(0, -0.2),
            child: FractionallySizedBox(
              widthFactor: 0.62,
              child: AspectRatio(
                aspectRatio: 1,
                child: DecoratedBox(
                  decoration: BoxDecoration(
                    shape: BoxShape.circle,
                    boxShadow: [
                      BoxShadow(
                        color: RateelColors.gold.withValues(alpha: 0.25),
                        blurRadius: u * 2.2,
                        spreadRadius: u * 0.6,
                      ),
                    ],
                  ),
                ),
              ),
            ),
          ),
        Image.asset(
          _blankGold,
          fit: BoxFit.contain,
          filterQuality: FilterQuality.medium,
        ),
        // The disc: centre at 0.5 / 0.40 of the image, 0.62 wide.
        Align(
          alignment: const Alignment(0, -0.2),
          child: FractionallySizedBox(
            widthFactor: 0.62,
            child: AspectRatio(
              aspectRatio: 1,
              child: Center(
                child: FittedBox(
                  fit: BoxFit.scaleDown,
                  child: Transform.translate(
                    offset: Offset(0, -u * 0.3), // Readex sets digits low
                    child: child,
                  ),
                ),
              ),
            ),
          ),
        ),
      ],
    );
  }
}

Route<T> _fade<T>(Widget page) => PageRouteBuilder<T>(
  transitionDuration: const Duration(milliseconds: 260),
  reverseTransitionDuration: const Duration(milliseconds: 200),
  pageBuilder: (context, a, b) => page,
  transitionsBuilder: (context, a, b, child) =>
      FadeTransition(opacity: a, child: child),
);

// -------------------------------------------------------------------- tabs

class _TabBar extends StatelessWidget {
  const _TabBar({
    required this.u,
    required this.selected,
    required this.onPick,
  });
  final double u;
  final int selected;
  final ValueChanged<int> onPick;

  static const _icons = [
    'assets/ui/nav/leaderboard.svg',
    'assets/ui/nav/achievements.svg',
    null, // points: owner's coin with a star (PNG glyph, tinted)
    'assets/ui/nav/quran.svg',
  ];

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, box) {
        final h = box.maxHeight;
        final segW = box.maxWidth / 4;
        // RTL: tab 0 at the right edge.
        double rightOf(int i) => i * segW;
        return Stack(
          clipBehavior: Clip.none,
          children: [
            Positioned.fill(
              child: DecoratedBox(
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(h / 2),
                  color: _p.c(RateelColors.achTabBar, RateelColors.achLTabBar),
                  border: Border.all(
                    color: _p.c(
                      RateelColors.achArchGold.withValues(alpha: 0.45),
                      RateelColors.achLTabRim,
                    ),
                    width: math.max(1.0, u * 0.25),
                  ),
                ),
              ),
            ),
            for (var i = 1; i < 4; i++)
              if (i != selected && i - 1 != selected)
                Positioned(
                  right: rightOf(i) - u * 0.08,
                  top: h * 0.24,
                  width: math.max(1.0, u * 0.16),
                  height: h * 0.52,
                  child: ColoredBox(
                    color: _p.c(
                      RateelColors.leaderTabSeparator.withValues(alpha: 0.5),
                      RateelColors.achLTabRim,
                    ),
                  ),
                ),
            AnimatedPositioned(
              duration: const Duration(milliseconds: 360),
              curve: Curves.easeInOutCubic,
              right: rightOf(selected),
              top: 0,
              width: segW,
              height: h,
              child: DecoratedBox(
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(h / 2),
                  // Critic v1 (adjusted target of the glossy reference): 2
                  // stops, a thin top light, one soft glow; pale gold in the
                  // light theme.
                  gradient: LinearGradient(
                    begin: Alignment.topCenter,
                    end: Alignment.bottomCenter,
                    colors: _p.t > 0.5
                        ? const [
                            RateelColors.achLPillTop,
                            RateelColors.achLPillBottom,
                          ]
                        : const [
                            RateelColors.achPillTop,
                            RateelColors.achPillBottom,
                          ],
                  ),
                  border: Border(
                    top: BorderSide(
                      color: RateelColors.goldHighlight.withValues(alpha: 0.6),
                      width: math.max(1.0, u * 0.12),
                    ),
                  ),
                  boxShadow: [
                    BoxShadow(
                      color: RateelColors.gold.withValues(alpha: 0.25),
                      blurRadius: u * 1.4,
                      offset: Offset(0, u * 0.3),
                    ),
                  ],
                ),
              ),
            ),
            for (var i = 0; i < 4; i++)
              Positioned(
                right: rightOf(i),
                top: 0,
                width: segW,
                height: h,
                child: GestureDetector(
                  behavior: HitTestBehavior.opaque,
                  onTap: () => onPick(i),
                  child: _tabContent(i, i == selected),
                ),
              ),
          ],
        );
      },
    );
  }

  Widget _tabContent(int i, bool on) {
    final color = on
        ? _p.c(RateelColors.countText, RateelColors.achLPillInk)
        : _p.c(const Color(0xFFF4EAD0), RateelColors.pracLGlyph);
    final icon = _icons[i];
    return Center(
      child: FittedBox(
        fit: BoxFit.scaleDown,
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            // RTL: icon at the right of the label (first child).
            SizedBox(
              width: u * 4.8,
              height: u * 4.8,
              child: icon == null
                  // Owner 2026-11-30: the drawn coin stack was a black blob
                  // on the selected tab; one-colour glyph, tinted.
                  // Trimmed PNG: 80 % of the box, as tall as the trophy and
                  // medal SVGs beside it (owner: proportional sizes).
                  ? FractionallySizedBox(
                      heightFactor: 0.8,
                      widthFactor: 0.8,
                      child: Image.asset(
                        'assets/ui/glyphs/flat/coin_star.webp',
                        color: color,
                        colorBlendMode: BlendMode.srcIn,
                        filterQuality: FilterQuality.medium,
                        fit: BoxFit.contain,
                      ),
                    )
                  : SvgPicture.asset(
                      icon,
                      theme: SvgTheme(currentColor: color),
                      fit: BoxFit.contain,
                    ),
            ),
            SizedBox(width: u * 1.6),
            Transform.translate(
              // Readex sets Arabic low: lift it 0.45u (LESSONS-LEARNED).
              offset: Offset(0, -u * 0.45),
              child: AnimatedDefaultTextStyle(
                duration: const Duration(milliseconds: 300),
                style: readex(u * 3.9, weight: on ? 620 : 500, color: color),
                child: Text(_tabLabels[i]),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

// ---------------------------------------------------------------- carousel

/// Pages of [perPage] items with arrows, dots and drag; page 0 at the right
/// (RTL). Arrows: «‹» at the left = next, «›» at the right = previous.
class _Pager extends StatefulWidget {
  const _Pager({
    required this.u,
    required this.count,
    required this.perPage,
    required this.rowTop,
    required this.rowH,
    required this.itemBuilder,
    this.dotsTop = 45.1,
    this.left = 18.6,
    this.right = 17.4,
    this.gap = 6.8,
    this.arrowLeftCx = 9.7,
    this.arrowRightCx = 8.7,
  });

  /// Row edges, gap and arrow centres (from the left / right edge), in u.
  final double left;
  final double right;
  final double gap;
  final double arrowLeftCx;
  final double arrowRightCx;

  final double u;
  final int count;
  final int perPage;

  /// In u from the top of the content area, and the height of the row.
  final double rowTop;
  final double rowH;
  final double dotsTop;
  final Widget Function(BuildContext context, int index, double width)
  itemBuilder;

  @override
  State<_Pager> createState() => _PagerState();
}

class _PagerState extends State<_Pager> {
  final _c = PageController();
  int _page = 0;

  int get _pages => math.max(1, (widget.count / widget.perPage).ceil());

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  void _go(int p) {
    if (p < 0 || p >= _pages) return;
    Haptics.tap();
    _c.animateToPage(
      p,
      duration: const Duration(milliseconds: 350),
      curve: Curves.easeInOutCubic,
    );
  }

  @override
  Widget build(BuildContext context) {
    final u = widget.u;
    return LayoutBuilder(
      builder: (context, box) {
        final left = u * widget.left;
        final right = u * widget.right;
        final gap = u * widget.gap;
        final cardW =
            (box.maxWidth - left - right - gap * (widget.perPage - 1)) /
            widget.perPage;
        final midY = u * widget.rowTop + u * widget.rowH / 2;
        return Stack(
          clipBehavior: Clip.none,
          children: [
            Positioned(
              left: left,
              right: right,
              top: u * widget.rowTop,
              height: u * widget.rowH,
              child: ScrollConfiguration(
                behavior: const DragScroll(),
                child: PageView.builder(
                  controller: _c,
                  itemCount: _pages,
                  onPageChanged: (p) => setState(() => _page = p),
                  itemBuilder: (context, p) => RepaintBoundary(
                    child: Row(
                      children: [
                        for (var i = 0; i < widget.perPage; i++) ...[
                          if (i > 0) SizedBox(width: gap),
                          SizedBox(
                            width: cardW,
                            child: p * widget.perPage + i < widget.count
                                ? widget.itemBuilder(
                                    context,
                                    p * widget.perPage + i,
                                    cardW,
                                  )
                                : null,
                          ),
                        ],
                      ],
                    ),
                  ),
                ),
              ),
            ),
            // «‹» at the left = next page (no arrows while the list is empty).
            if (widget.count > 0)
              Positioned(
                left: u * (widget.arrowLeftCx - 4.0),
                top: midY - u * 4.0,
                width: u * 8.0,
                height: u * 8.0,
                child: _Arrow(
                  u: u,
                  pointsLeft: true,
                  enabled: _page < _pages - 1,
                  onTap: () => _go(_page + 1),
                ),
              ),
            if (widget.count > 0)
              Positioned(
                right: u * (widget.arrowRightCx - 4.0),
                top: midY - u * 4.0,
                width: u * 8.0,
                height: u * 8.0,
                child: _Arrow(
                  u: u,
                  pointsLeft: false,
                  enabled: _page > 0,
                  onTap: () => _go(_page - 1),
                ),
              ),
            if (_pages > 1)
              Positioned(
                left: 0,
                right: 0,
                top: u * widget.dotsTop - u * 1.2,
                height: u * 2.4,
                child: Center(
                  child: Row(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      for (var i = 0; i < _pages; i++)
                        GestureDetector(
                          behavior: HitTestBehavior.opaque,
                          onTap: () => _go(i),
                          child: Padding(
                            padding: EdgeInsets.symmetric(horizontal: u * 1.15),
                            child: AnimatedContainer(
                              duration: const Duration(milliseconds: 250),
                              width: u * 2.6,
                              height: u * 2.6,
                              decoration: BoxDecoration(
                                shape: BoxShape.circle,
                                color: i == _page
                                    ? RateelColors.setGoldBottom
                                    : _p.c(
                                        RateelColors.leaderTabSeparator
                                            .withValues(alpha: 0.45),
                                        RateelColors.achLTabRim,
                                      ),
                              ),
                            ),
                          ),
                        ),
                    ],
                  ),
                ),
              ),
          ],
        );
      },
    );
  }
}

class _Arrow extends StatelessWidget {
  const _Arrow({
    required this.u,
    required this.pointsLeft,
    required this.enabled,
    required this.onTap,
  });
  final double u;
  final bool pointsLeft;
  final bool enabled;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      behavior: HitTestBehavior.opaque,
      onTap: enabled ? onTap : null,
      child: AnimatedOpacity(
        duration: const Duration(milliseconds: 200),
        opacity: enabled ? 1 : 0.45,
        child: DecoratedBox(
          decoration: BoxDecoration(
            shape: BoxShape.circle,
            color: _p.c(RateelColors.achPillFill, RateelColors.pracLLaterFill),
            border: Border.all(
              color: _p.c(
                RateelColors.achArchGold.withValues(alpha: 0.7),
                RateelColors.pracLSeparator,
              ),
              width: math.max(1.0, u * 0.2),
            ),
          ),
          child: CustomPaint(
            painter: _ChevronPainter(u: u, pointsLeft: pointsLeft),
          ),
        ),
      ),
    );
  }
}

class _ChevronPainter extends CustomPainter {
  _ChevronPainter({required this.u, required this.pointsLeft});
  final double u;
  final bool pointsLeft;

  @override
  void paint(Canvas canvas, Size size) {
    final c = size.center(Offset.zero);
    final d = u * 1.35;
    final s = pointsLeft ? 1.0 : -1.0;
    final path = Path()
      ..moveTo(c.dx + s * d * 0.55, c.dy - d * 1.2)
      ..lineTo(c.dx - s * d * 0.55, c.dy)
      ..lineTo(c.dx + s * d * 0.55, c.dy + d * 1.2);
    canvas.drawPath(
      path,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = u * 0.62
        ..strokeCap = StrokeCap.round
        ..strokeJoin = StrokeJoin.round
        ..color = _p.c(const Color(0xFFF4EAD0), RateelColors.pracLInk),
    );
  }

  @override
  bool shouldRepaint(_ChevronPainter old) =>
      old.u != u || old.pointsLeft != pointsLeft;
}

// ------------------------------------------------------ tab: achievements

/// The 5 achievements in one row (owner, 2026-11-28: `redesign-a`), first at
/// the right (RTL). Cards x 105–1640 px as the tabs, y 405–699, gap 30 px.
class _AchievementsRow extends StatelessWidget {
  const _AchievementsRow({
    super.key,
    required this.u,
    required this.entry,
    required this.onOpen,
  });
  final double u;
  final Animation<double> entry;
  final ValueChanged<CollectionItem> onOpen;

  static const top = 3.5, height = 34.5, gap = 3.5;

  @override
  Widget build(BuildContext context) {
    final items = collectionItems().take(achievements.length).toList();
    return Directionality(
      textDirection: TextDirection.rtl,
      child: Padding(
        padding: EdgeInsets.fromLTRB(
          u * AchMetrics.tabsLeft,
          u * top,
          u * AchMetrics.tabsRight,
          0,
        ),
        child: Align(
          alignment: Alignment.topCenter,
          child: SizedBox(
            height: u * height,
            child: Row(
              children: [
                for (var i = 0; i < achievements.length; i++) ...[
                  if (i > 0) SizedBox(width: u * gap),
                  Expanded(
                    child: _Stagger(
                      entry: entry,
                      index: i,
                      u: u,
                      child: RepaintBoundary(
                        child: _AchievementCard(
                          u: u,
                          a: achievements[i],
                          onTap: () => onOpen(items[i]),
                        ),
                      ),
                    ),
                  ),
                ],
              ],
            ),
          ),
        ),
      ),
    );
  }
}

/// Cards pop in staggered (60 ms, 1.2u rise + fade) during the screen entry.
class _Stagger extends StatelessWidget {
  const _Stagger({
    required this.entry,
    required this.index,
    required this.u,
    required this.child,
  });
  final Animation<double> entry;
  final int index;
  final double u;
  final Widget child;

  @override
  Widget build(BuildContext context) {
    final b = 0.35 + index * 0.04;
    final t = Curves.easeOutCubic.transform(
      ((entry.value - b) / 0.3).clamp(0.0, 1.0),
    );
    return Opacity(
      opacity: t,
      child: Transform.translate(
        offset: Offset(0, u * 1.2 * (1 - t)),
        child: child,
      ),
    );
  }
}

enum _CardState { earned, progress, locked }

/// Dimmed and desaturated, as the locked medals of 27 (saturation 0.35,
/// brightness 0.6).
ColorFilter _dimFilter() {
  const sat = 0.35;
  const bri = 0.6;
  const lr = 0.2126, lg = 0.7152, lb = 0.0722;
  double m(double l, bool diag) => ((1 - sat) * l + (diag ? sat : 0)) * bri;
  return ColorFilter.matrix([
    m(lr, true),
    m(lg, false),
    m(lb, false),
    0,
    0,
    m(lr, false),
    m(lg, true),
    m(lb, false),
    0,
    0,
    m(lr, false),
    m(lg, false),
    m(lb, true),
    0,
    0,
    0,
    0,
    0,
    1,
    0,
  ]);
}

/// Locked medal as screen 27: the brown engraving dimmed and desaturated,
/// the padlock over its centre (same fractions as 27's `_BadgeMedal`).
class _LockedMedal extends StatelessWidget {
  const _LockedMedal({required this.asset, this.alwaysDark = false});
  final String asset;

  /// The detail sheet is dark in both themes (BACKLOG): keep the dark medal.
  final bool alwaysDark;

  @override
  Widget build(BuildContext context) {
    final light = !alwaysDark && _p.t > 0.5;
    // Light theme, card emblems C1–C5 (2026-12-19): the greyed emblem, faded
    // on the cream card, with the padlock (the A5 medal is a badge medal).
    final emblem = asset.contains('/achievements/emblem_');
    // Light theme: the owner's light locked medal (A5), padlock included.
    if (light && !emblem) {
      return AspectRatio(
        aspectRatio: 487 / 512,
        child: Image.asset(
          '$achAsset/locked_medal_light.webp',
          fit: BoxFit.contain,
          filterQuality: FilterQuality.medium,
        ),
      );
    }
    return AspectRatio(
      aspectRatio: 487 / 512,
      child: LayoutBuilder(
        builder: (context, b) => Stack(
          clipBehavior: Clip.none,
          children: [
            Positioned.fill(
              // The emblem's `_start` image is already greyed: no second dim
              // in the dark theme (background-free icons, 2026-12-20).
              child: light || emblem
                  ? Opacity(
                      opacity: light ? 0.55 : 0.85,
                      child: Image.asset(
                        asset,
                        fit: BoxFit.fill,
                        filterQuality: FilterQuality.medium,
                      ),
                    )
                  : ColorFiltered(
                      colorFilter: _dimFilter(),
                      child: Image.asset(
                        asset,
                        fit: BoxFit.fill,
                        filterQuality: FilterQuality.medium,
                      ),
                    ),
            ),
            Positioned(
              left: b.maxWidth * 0.3660,
              top: b.maxHeight * 0.2633,
              width: b.maxWidth * 0.2610,
              height: b.maxHeight * 0.3153,
              child: Image.asset(kitPadlock, fit: BoxFit.fill),
            ),
          ],
        ),
      ),
    );
  }
}

/// One achievement card (`redesign-a`): arch line over the emblem, title, gold
/// divider, state (earned «مكتمل ✓» / bar + % / locked 0 %), points pill.
/// Inside measures in u from the card top (card 34.5u high).
class _AchievementCard extends StatefulWidget {
  const _AchievementCard({
    required this.u,
    required this.a,
    required this.onTap,
  });
  final double u;
  final Achievement a;
  final VoidCallback onTap;

  @override
  State<_AchievementCard> createState() => _AchievementCardState();
}

class _AchievementCardState extends State<_AchievementCard> {
  bool _down = false;

  @override
  Widget build(BuildContext context) {
    final u = widget.u;
    final a = widget.a;
    final p = _p;
    final light = p.t > 0.5;
    final earned = achievementEarned(a);
    final share = achievementShare(a);
    final state = earned
        ? _CardState.earned
        : share > 0
        ? _CardState.progress
        : _CardState.locked;
    final radius = u * 4.2; // owner review 5: rounder corners as `redesign-a`
    // Critic v1: 2–3 stop fills (edge-lit in the dark, −3 % at the bottom in
    // the light theme).
    final fill = switch (state) {
      _CardState.locked when light => const [
        RateelColors.achLLockedFill,
        Color(0xFFEFE7DE),
      ],
      _CardState.earned when light => const [
        Color(0xFFF7FAE6),
        Color(0xFFEEF6E0),
      ],
      _ when light => const [Color(0xFFFEF4E5), Color(0xFFF7EAD3)],
      _CardState.locked => const [
        Color(0xFF0C3F28),
        Color(0xFF0D2E1F),
        Color(0xFF1A3523),
      ],
      _ => const [
        RateelColors.achCardTop,
        RateelColors.achCardMid,
        RateelColors.achCardBottom,
      ],
    };
    final rim = switch (state) {
      _CardState.earned =>
        light ? RateelColors.achLDoneRim : RateelColors.achDoneRimOuter,
      _CardState.progress =>
        light ? RateelColors.achLProgRim : RateelColors.achArchGold,
      _CardState.locked =>
        light ? RateelColors.achLLockedRim : RateelColors.achLockedRim,
    };
    final medal = state == _CardState.locked
        ? _LockedMedal(asset: achievementEmblemStart(a))
        : Image.asset(
            achievementEmblem(a),
            fit: BoxFit.contain,
            filterQuality: FilterQuality.medium,
          );
    return GestureDetector(
      behavior: HitTestBehavior.opaque,
      onTapDown: (_) => setState(() => _down = true),
      onTapCancel: () => setState(() => _down = false),
      onTapUp: (_) => setState(() => _down = false),
      onTap: widget.onTap,
      child: AnimatedScale(
        scale: _down ? 0.98 : 1,
        duration: const Duration(milliseconds: 120),
        child: LayoutBuilder(
          builder: (context, box) {
            final cw = box.maxWidth;
            return Stack(
              clipBehavior: Clip.none,
              children: [
                // Owner review 5: earned = a green card behind, peeking out
                // 0.9u on the left (`redesign-a`), not a strip inside.
                // Dark only: the light reference has no tab (owner review 6).
                if (state == _CardState.earned && !light)
                  Positioned(
                    left: -u * 0.9,
                    top: u * 1.2,
                    bottom: u * 1.2,
                    width: u * 4,
                    child: DecoratedBox(
                      decoration: BoxDecoration(
                        borderRadius: BorderRadius.circular(radius),
                        gradient: const LinearGradient(
                          begin: Alignment.topCenter,
                          end: Alignment.bottomCenter,
                          colors: [Color(0xFF3FE06A), Color(0xFF22B25A)],
                        ),
                        boxShadow: [
                          BoxShadow(
                            color: RateelColors.achDoneGreen.withValues(
                              alpha: 0.35,
                            ),
                            blurRadius: u * 1.0,
                          ),
                        ],
                      ),
                    ),
                  ),
                Positioned.fill(
                  child: DecoratedBox(
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(radius),
                      gradient: LinearGradient(
                        begin: Alignment.topCenter,
                        end: Alignment.bottomCenter,
                        colors: fill,
                      ),
                      border: Border.all(
                        color: rim.withValues(
                          alpha: state == _CardState.locked ? 0.8 : 1,
                        ),
                        width: math.max(1.0, u * (light ? 0.3 : 0.24)),
                      ),
                      boxShadow: [
                        BoxShadow(
                          color: light
                              ? RateelColors.achLCardShadow
                              : Colors.black.withValues(alpha: 0.35),
                          blurRadius: u * (light ? 1.6 : 1.4),
                          offset: Offset(0, u * 0.5),
                        ),
                        if (state != _CardState.locked)
                          BoxShadow(
                            color:
                                (state == _CardState.earned && !light
                                        ? RateelColors.achDoneGreen
                                        : rim)
                                    .withValues(alpha: light ? 0.18 : 0.22),
                            blurRadius: u * 1.2,
                          ),
                      ],
                    ),
                  ),
                ),
                // Critic v4: the light card outline swells into a cusp (2u).
                if (light)
                  Positioned(
                    left: cw / 2 - u * 6.2,
                    width: u * 12.4,
                    top: -u * 2.1,
                    height: u * 2.7,
                    child: CustomPaint(
                      painter: _CuspPainter(
                        u: u,
                        fill: fill.first,
                        rim: rim.withValues(
                          alpha: state == _CardState.locked ? 0.8 : 1,
                        ),
                      ),
                    ),
                  ),
                // Inner light line of the rim (critic v1: two-line rim).
                if (state != _CardState.locked)
                  Positioned.fill(
                    child: IgnorePointer(
                      child: Padding(
                        padding: EdgeInsets.all(u * (light ? 0.3 : 0.24)),
                        child: DecoratedBox(
                          decoration: BoxDecoration(
                            borderRadius: BorderRadius.circular(
                              radius - u * 0.24,
                            ),
                            border: Border.all(
                              color: switch (state) {
                                _CardState.earned when !light =>
                                  RateelColors.achDoneRimInner.withValues(
                                    alpha: 0.8,
                                  ),
                                _CardState.earned => const Color(0xFFCEE8B9),
                                _ when light => RateelColors.achLProgRimLight,
                                _ => RateelColors.goldHighlight.withValues(
                                  alpha: 0.5,
                                ),
                              },
                              width: math.max(1.0, u * 0.12),
                            ),
                          ),
                        ),
                      ),
                    ),
                  ),
                // Arch line over the emblem (pokes above the card in light).
                // Owner's arch (ChatGPT P1/P2 from the reference, 2026-11-29):
                // filled mihrab dome; locked = desaturated.
                Positioned(
                  left: cw / 2 - u * (light ? 8.1 : 8.4),
                  width: u * (light ? 16.2 : 16.8),
                  top: u * (light ? 1.3 : 1.7),
                  height: u * 12.0,
                  child: _ArchImage(
                    asset: light
                        ? '$achAsset/arch_card_light.webp'
                        : '$achAsset/arch_card_dark.webp',
                    dim: state == _CardState.locked,
                  ),
                ),
                Positioned(
                  left: cw / 2 - u * 4.8,
                  width: u * 9.6,
                  top: u * 8.9 - u * 4.8,
                  height: u * 9.6,
                  child: medal,
                ),
                Positioned(
                  left: u * 1.5,
                  right: u * 1.5,
                  top: u * 14.6,
                  height: u * 5.0,
                  child: Center(
                    child: FittedBox(
                      fit: BoxFit.scaleDown,
                      child: Text(
                        a.name,
                        maxLines: 1,
                        style: readex(
                          u * 3.9,
                          weight: 580,
                          color: _ink,
                        ).copyWith(shadows: light ? null : titleShadows(u)),
                      ),
                    ),
                  ),
                ),
                Positioned(
                  left: cw / 2 - u * 7.5,
                  width: u * 15,
                  top: u * 19.4,
                  height: u * 1.0,
                  child: GoldDivider(u: u * 0.8),
                ),
                Positioned(
                  left: u * 2.2,
                  right: u * 2.2,
                  top: u * 20.4,
                  height: u * 5.6,
                  child: Center(
                    child: state == _CardState.earned
                        ? _Pill(
                            u: u,
                            width: 24.6,
                            height: 5.3,
                            done: true,
                            child: _DoneLabel(u: u),
                          )
                        : _ProgressLabel(u: u, share: share),
                  ),
                ),
                Positioned(
                  left: 0,
                  right: 0,
                  top: u * 26.7,
                  height: u * 5.9,
                  child: Center(
                    child: _Pill(
                      u: u,
                      width: 18,
                      height: 5.9,
                      child: _PointsLabel(u: u, text: '${a.reward}'),
                    ),
                  ),
                ),
              ],
            );
          },
        ),
      ),
    );
  }
}

class _Pill extends StatelessWidget {
  const _Pill({
    required this.u,
    required this.width,
    required this.child,
    this.height = 7,
    this.done = false,
  });
  final double u;
  final double width;
  final double height;
  final bool done;
  final Widget child;

  @override
  Widget build(BuildContext context) {
    final p = _p;
    final rim = done
        ? p.c(
            RateelColors.achDoneGreen.withValues(alpha: 0.45),
            RateelColors.achLDoneRim,
          )
        : p.c(RateelColors.leaderRowEdge, RateelColors.pracLLaterRim);
    // Critic v4: dark points pill with a lit gold top rim.
    final litRim = !done && p.t < 0.5;
    return CustomPaint(
      foregroundPainter: litRim ? _PillRimPainter(u: u) : null,
      child: Container(
        width: u * width,
        height: u * height,
        alignment: Alignment.center,
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(u * height / 2),
          color: done
              ? p.c(RateelColors.achPillFill, const Color(0xFFE6F4DA))
              : p.c(const Color(0xFF033422), RateelColors.pracLLaterFill),
          border: litRim
              ? null
              : Border.all(color: rim, width: math.max(1.0, u * 0.2)),
        ),
        child: child,
      ),
    );
  }
}

class _PointsLabel extends StatelessWidget {
  const _PointsLabel({required this.u, required this.text});
  final double u;
  final String text;

  @override
  Widget build(BuildContext context) {
    return FittedBox(
      fit: BoxFit.scaleDown,
      child: Directionality(
        textDirection: TextDirection.ltr,
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Text(text, style: readex(u * 3.8, weight: 600, color: _ink)),
            SizedBox(width: u * 0.9),
            SvgPicture.asset(
              'assets/ui/glyphs/star.svg',
              width: u * 4.4,
              height: u * 4.4,
              theme: SvgTheme(currentColor: RateelColors.leaderStar[0]),
            ),
          ],
        ),
      ),
    );
  }
}

class _DoneLabel extends StatelessWidget {
  const _DoneLabel({required this.u});
  final double u;

  @override
  Widget build(BuildContext context) {
    final green = _p.c(RateelColors.achDoneText, RateelColors.achLDoneInk);
    return FittedBox(
      fit: BoxFit.scaleDown,
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Container(
            width: u * 3.8,
            height: u * 3.8,
            decoration: BoxDecoration(shape: BoxShape.circle, color: green),
            child: CustomPaint(painter: _CheckPainter(u * 0.8)),
          ),
          SizedBox(width: u * 1.3),
          Transform.translate(
            offset: Offset(0, -u * 0.35),
            child: Text(
              'مكتمل',
              style: readex(u * 3.4, weight: 600, color: green),
            ),
          ),
        ],
      ),
    );
  }
}

class _CheckPainter extends CustomPainter {
  _CheckPainter(this.u);
  final double u;

  @override
  void paint(Canvas canvas, Size size) {
    final c = size.center(Offset.zero);
    canvas.drawPath(
      Path()
        ..moveTo(c.dx - u * 1.2, c.dy + u * 0.05)
        ..lineTo(c.dx - u * 0.3, c.dy + u * 0.95)
        ..lineTo(c.dx + u * 1.35, c.dy - u * 0.95),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = u * 0.62
        ..strokeCap = StrokeCap.round
        ..strokeJoin = StrokeJoin.round
        ..color = const Color(0xFFFFFFFF),
    );
  }

  @override
  bool shouldRepaint(_CheckPainter old) => old.u != u;
}

/// Bar + «n%» (the percentage at the left, RTL bar filling from the right).
class _ProgressLabel extends StatelessWidget {
  const _ProgressLabel({required this.u, required this.share});
  final double u;
  final double share;

  @override
  Widget build(BuildContext context) {
    final light = _p.t > 0.5;
    return Directionality(
      textDirection: TextDirection.rtl,
      child: Row(
        children: [
          Directionality(
            textDirection: TextDirection.ltr,
            child: Text(
              '${(share * 100).round()}%',
              style: readex(u * 3.2, weight: 600, color: _ink),
            ),
          ),
          SizedBox(width: u * 1.2),
          Expanded(
            child: SizedBox(
              height: u * 2.4,
              child: BadgeProgressBar(
                u: u * 0.7,
                share: share,
                track: light ? RateelColors.achLBarTrack : null,
                rim: light ? RateelColors.achLTabRim : null,
              ),
            ),
          ),
        ],
      ),
    );
  }
}

// ------------------------------------------------------------- tab: points

/// Tab النقاط = screen 26 (`redesign-b`): three totals (earned / bonus / spent),
/// «آخر النشاطات» and the activity cards (3 per page, arrows, dots).
class _PointsTab extends StatelessWidget {
  const _PointsTab({super.key, required this.u});
  final double u;

  @override
  Widget build(BuildContext context) {
    final kinds = [PointsKind.earned, PointsKind.bonus, PointsKind.spent];
    return LayoutBuilder(
      builder: (context, box) {
        // Totals x 113–1635 px, y 395–517; gap 28 px.
        final left = u * 13.2;
        final right = u * 5.9;
        final gap = u * 3.3;
        return Stack(
          clipBehavior: Clip.none,
          children: [
            Positioned(
              left: left,
              right: right,
              top: u * 2.3,
              height: u * 14.3,
              child: Directionality(
                textDirection: TextDirection.rtl,
                child: Row(
                  children: [
                    for (var i = 0; i < 3; i++) ...[
                      if (i > 0) SizedBox(width: gap),
                      Expanded(
                        child: _SummaryTile(
                          u: u,
                          kind: kinds[i],
                          value: pointsSum(kinds[i]),
                        ),
                      ),
                    ],
                  ],
                ),
              ),
            ),
            // «آخر النشاطات» between two gold lines, centre y 548 px.
            Positioned(
              left: u * 30,
              right: u * 22,
              top: u * 17.6,
              height: u * 5.2,
              child: Row(
                children: [
                  Expanded(child: _SideLine(u: u, towardRight: false)),
                  SizedBox(width: u * 6.6),
                  Transform.translate(
                    offset: Offset(0, -u * 0.35),
                    child: Text(
                      'آخر النشاطات',
                      style: readex(u * 4.3, weight: 620, color: _ink),
                    ),
                  ),
                  SizedBox(width: u * 6.6),
                  Expanded(child: _SideLine(u: u, towardRight: true)),
                ],
              ),
            ),
            // Empty history of a new learner (owner 2026-11-30, decision page: sentence b).
            if (pointsActivities.isEmpty)
              Positioned(
                left: u * 17.6,
                right: u * 12.3,
                top: u * 27,
                height: u * 12,
                child: Center(
                  child: Text(
                    'ابدأ رحلتك: كل درس تكمله يضيف نقاطًا هنا',
                    textAlign: TextAlign.center,
                    textDirection: TextDirection.rtl,
                    style: readex(
                      u * 3.6,
                      weight: 500,
                      color: _ink.withValues(alpha: 0.78),
                    ),
                  ),
                ),
              ),
            Positioned.fill(
              child: _Pager(
                u: u,
                count: pointsActivities.length,
                perPage: 3,
                left: 17.6,
                right: 12.3,
                gap: 4.3,
                arrowLeftCx: 10.0,
                arrowRightCx: 5.3,
                rowTop: 24.9,
                rowH: 17.6,
                dotsTop: 48.0,
                itemBuilder: (context, i, w) =>
                    _ActivityCard(u: u, activity: pointsActivities[i]),
              ),
            ),
          ],
        );
      },
    );
  }
}

Color _kindColor(PointsKind k) => switch (k) {
  PointsKind.earned => _p.c(
    RateelColors.achDoneGreen,
    RateelColors.achLDoneInk,
  ),
  PointsKind.bonus => _p.c(
    RateelColors.setGoldTop,
    RateelColors.pracLDoneBottom,
  ),
  PointsKind.spent => _p.c(RateelColors.achSpent, RateelColors.achLSpent),
};

/// Owner's assets of 2026-11-29 (critic v1, A1–A6): `assets/ui/achievements/`.
const achAsset = 'assets/ui/achievements';

/// Flat icons of the points tab (owner's ChatGPT images P12–P17, 2026-11-29):
/// cream / flat gold in the dark theme, gold with a brown outline in the light.
String _pointsIcon(String name) {
  final light = _p.t > 0.5;
  return '$achAsset/icon_${name}_${light ? 'light' : 'dark'}.webp';
}

String _kindIconOf(PointsKind k) => switch (k) {
  PointsKind.earned => _pointsIcon('coins2'), // owner P14: two stacks
  PointsKind.bonus => _pointsIcon('gift'),
  PointsKind.spent => _pointsIcon('coins'),
};

/// Gold tint of the owner's line frames (seal, activity arch).
Color get _frameGold => _p.c(const Color(0xFFE9B743), const Color(0xFFD9A441));

class _SummaryTile extends StatelessWidget {
  const _SummaryTile({
    required this.u,
    required this.kind,
    required this.value,
  });
  final double u;
  final PointsKind kind;
  final int value;

  static const _labels = {
    PointsKind.earned: 'المكتسبة',
    PointsKind.bonus: 'المكافآت',
    PointsKind.spent: 'المستخدمة',
  };

  @override
  Widget build(BuildContext context) {
    final p = _p;
    final light = p.t > 0.5;
    final color = _kindColor(kind);
    final (fill, rim) = switch (kind) {
      PointsKind.earned when light => (
        RateelColors.achLDoneFill,
        RateelColors.achLDoneRim,
      ),
      PointsKind.bonus when light => (
        RateelColors.achLBonusFill,
        RateelColors.pracLSeparator,
      ),
      PointsKind.spent when light => (
        RateelColors.achLSpentFill,
        RateelColors.achLSpentRim,
      ),
      PointsKind.earned => (const Color(0xFF045A31), RateelColors.achDoneGreen),
      _ => (const Color(0xFF1E4326), RateelColors.achArchGold),
    };
    final spent = kind == PointsKind.spent;
    return Container(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(u * 3.4),
        gradient: LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [
            fill,
            light
                ? fill
                : kind == PointsKind.earned
                ? const Color(0xFF023E26)
                : const Color(0xFF0C3A25),
          ],
        ),
        border: Border.all(color: rim, width: math.max(1.0, u * 0.24)),
        boxShadow: [
          BoxShadow(
            color: rim.withValues(alpha: light ? 0.14 : 0.22),
            blurRadius: u * 1.2,
          ),
        ],
      ),
      // Inner light line of the rim (critic v2).
      foregroundDecoration: BoxDecoration(
        borderRadius: BorderRadius.circular(u * 3.4),
        border: Border.all(
          color: Color.lerp(
            rim,
            const Color(0xFFFFFFFF),
            0.45,
          )!.withValues(alpha: light ? 0.6 : 0.7),
          width: math.max(1.0, u * 0.12),
        ),
      ),
      child: Directionality(
        textDirection: TextDirection.rtl,
        child: Row(
          children: [
            // Critic v5 (measured on `redesign-b`, mean of the three tiles).
            SizedBox(width: u * (light ? 4.3 : 7.3)),
            SizedBox(
              width: u * 11.3,
              height: u * 11.3,
              child: _StarFrame(
                u: u,
                padding: _sealPaddingU(kind, light) * u,
                child: Image.asset(_kindIconOf(kind), fit: BoxFit.contain),
              ),
            ),
            Expanded(
              child: Transform.translate(
                offset: Offset(0, -u * 0.9), // critic v5
                child: FittedBox(
                  fit: BoxFit.scaleDown,
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      Directionality(
                        textDirection: TextDirection.ltr,
                        child: Text(
                          value == 0 ? '0' : '${spent ? '-' : '+'}$value', // new learner: «0», no sign
                          style: readex(
                            u * 5.5,
                            weight: 720,
                            color: color,
                          ).copyWith(height: 1.15),
                        ),
                      ),
                      Transform.translate(
                        offset: Offset(0, -u * 0.6),
                        child: Text(
                          _labels[kind]!,
                          style: readex(
                            u * 3.4,
                            weight: 540,
                            color: _ink,
                          ).copyWith(height: 1.2),
                        ),
                      ),
                    ],
                  ),
                ),
              ),
            ),
            SizedBox(width: u * (light ? 6.0 : 11.0)),
          ],
        ),
      ),
    );
  }
}

/// Icon padding inside the seal, per kind (critic v5, measured).
EdgeInsets _sealPaddingU(PointsKind k, bool light) => light
    ? (k == PointsKind.spent
          ? const EdgeInsets.all(3.15)
          : const EdgeInsets.all(2.9))
    : switch (k) {
        PointsKind.earned => const EdgeInsets.fromLTRB(2.05, 1.8, 2.05, 2.3),
        PointsKind.bonus => const EdgeInsets.all(3.05),
        PointsKind.spent => const EdgeInsets.all(3.3),
      };

/// Eight-pointed star frame (two rotated squares, thin line) with an icon:
/// the emblem frame of the points tab (`redesign-b`).
class _StarFrame extends StatelessWidget {
  const _StarFrame({required this.u, required this.child, this.padding});
  final double u;
  final Widget child;
  final EdgeInsets? padding;

  @override
  Widget build(BuildContext context) {
    return Stack(
      fit: StackFit.expand,
      children: [
        // Owner's scalloped seal (P13 frame), thin gold line as the reference.
        Image.asset(
          '$achAsset/seal_frame.webp',
          fit: BoxFit.contain,
          color: _frameGold,
          colorBlendMode: BlendMode.srcIn,
          filterQuality: FilterQuality.medium,
        ),
        // Light: a soft white disc behind the icon (critic v5).
        if (_p.t > 0.5)
          Center(
            child: Container(
              width: u * 8.4,
              height: u * 8.4,
              decoration: const BoxDecoration(
                shape: BoxShape.circle,
                gradient: RadialGradient(
                  colors: [Color(0xCCFFFFFF), Color(0x00FFFFFF)],
                ),
              ),
            ),
          ),
        Padding(padding: padding ?? EdgeInsets.all(u * 2.9), child: child),
      ],
    );
  }
}

class _ActivityCard extends StatelessWidget {
  const _ActivityCard({required this.u, required this.activity});
  final double u;
  final PointsActivity activity;

  @override
  Widget build(BuildContext context) {
    final a = activity;
    final p = _p;
    final light = p.t > 0.5;
    final spent = a.kind == PointsKind.spent;
    final color = _kindColor(a.kind);
    final when = a.daysAgo == 0
        ? 'اليوم'
        : a.daysAgo == 1
        ? 'أمس'
        : a.daysAgo == 2
        ? 'منذ يومين'
        : 'منذ ${a.daysAgo} أيام';
    // By source (critic v1): lesson / course = Quran on its stand, test =
    // clipboard (A3), challenge = flame, bonus = gift (A1), spent = coins (A2).
    final icon = switch (a.from) {
      ActivitySource.lesson || ActivitySource.course => _pointsIcon('quran'),
      ActivitySource.test => _pointsIcon('clipboard'),
      ActivitySource.challenge => 'assets/ui/icons/flame_gold_01.webp',
      ActivitySource.bonus => _pointsIcon('gift'),
      ActivitySource.spent => _pointsIcon('coins'),
    };
    return DecoratedBox(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(u * 3.0),
        gradient: LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: light
              ? const [Color(0xFFFFFDF8), RateelColors.pracLTileBottom]
              : const [
                  RateelColors.achCardTop,
                  RateelColors.achCardMid,
                  RateelColors.achCardBottom,
                ],
        ),
        border: Border.all(
          color: p
              .c(RateelColors.achArchGold, RateelColors.pracLTileRim)
              .withValues(alpha: light ? 1 : 0.85),
          width: math.max(1.0, u * 0.22),
        ),
        boxShadow: [
          BoxShadow(
            color: light
                ? const Color(0x1A8A5A22)
                : RateelColors.achArchGold.withValues(alpha: 0.18),
            blurRadius: u * 1.4,
            offset: Offset(0, light ? u * 0.4 : 0),
          ),
        ],
      ),
      child: Directionality(
        textDirection: TextDirection.rtl,
        child: Row(
          children: [
            // Owner review 8: as `redesign-b` (light frame smaller and further
            // from the edge; icons bigger and lower in the arch).
            // Critic v5 (measured, mean of the three reference cards).
            SizedBox(width: u * (light ? 2.2 : 3.9)),
            Padding(
              padding: EdgeInsets.only(bottom: light ? 0 : u * 1.2),
              child: SizedBox(
                width: u * (light ? 10.9 : 10.6),
                height: u * (light ? 12.9 : 11.5),
                child: Stack(
                  fit: StackFit.expand,
                  children: [
                    // Owner's tall arch (ChatGPT P3/P4, 2026-11-29).
                    // Dark: the owner's thin arch line (P17); light: onion frame.
                    light
                        ? Image.asset(
                            '$achAsset/arch_activity_light.webp',
                            fit: BoxFit.fill,
                            // Critic v5: the reference outline is fainter.
                            color: const Color(0xC7FFFFFF),
                            colorBlendMode: BlendMode.modulate,
                            filterQuality: FilterQuality.medium,
                          )
                        : ShaderMask(
                            // Critic v5: the feet fade out as the reference.
                            blendMode: BlendMode.dstIn,
                            shaderCallback: (r) => const LinearGradient(
                              begin: Alignment.topCenter,
                              end: Alignment.bottomCenter,
                              stops: [0, 0.86, 1],
                              colors: [
                                Color(0xFF000000),
                                Color(0xFF000000),
                                Color(0x00000000),
                              ],
                            ).createShader(r),
                            child: Image.asset(
                              '$achAsset/arch_line.webp',
                              fit: BoxFit.fill,
                              color: _frameGold,
                              colorBlendMode: BlendMode.srcIn,
                              filterQuality: FilterQuality.medium,
                            ),
                          ),
                    Padding(
                      padding: EdgeInsets.fromLTRB(
                        u * (light ? 1.95 : 1.6),
                        u * (light ? 3.45 : 4.2),
                        u * (light ? 1.95 : 1.6),
                        u * (light ? 3.05 : 1.2),
                      ),
                      child: Image.asset(icon, fit: BoxFit.contain),
                    ),
                  ],
                ),
              ),
            ),
            SizedBox(width: u * (light ? 2.5 : 2.9)),
            Expanded(
              child: Transform.translate(
                offset: Offset(0, -u * 1.0), // critic v5: block 1u higher
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    Align(
                      alignment: Alignment.centerLeft,
                      child: Directionality(
                        textDirection: TextDirection.ltr,
                        child: Row(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            SvgPicture.asset(
                              'assets/ui/glyphs/star.svg',
                              width: u * 3.8,
                              height: u * 3.8,
                              theme: SvgTheme(
                                currentColor: RateelColors.leaderStar[0],
                              ),
                            ),
                            SizedBox(width: u * 0.8),
                            Text(
                              '${spent ? '' : '+'}${a.points}',
                              style: readex(u * 4.4, weight: 640, color: color),
                            ),
                          ],
                        ),
                      ),
                    ),
                    SizedBox(height: u * 0.6),
                    FittedBox(
                      fit: BoxFit.scaleDown,
                      alignment: Alignment.centerRight,
                      child: Text(
                        a.title,
                        maxLines: 1,
                        style: readex(u * 2.95, weight: 540, color: _ink),
                      ),
                    ),
                    SizedBox(height: u * 1.0),
                    Text(
                      when,
                      style: readex(
                        u * 2.8,
                        weight: 400,
                        color: p.c(
                          RateelColors.leaderText.withValues(alpha: 0.65),
                          RateelColors.achLInkSoft,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ),
            SizedBox(width: u * 3.7),
          ],
        ),
      ),
    );
  }
}

// ---------------------------------------------------------- tab: collection

class _CollectionTab extends StatelessWidget {
  const _CollectionTab({super.key, required this.u, required this.onOpen});
  final double u;
  final ValueChanged<CollectionItem> onOpen;

  @override
  Widget build(BuildContext context) {
    final items = collectionItems();
    final earned = items.where((e) => e.earned).length;
    final padL = u * AchMetrics.tabsLeft;
    final padR = u * AchMetrics.tabsRight;
    return LayoutBuilder(
      builder: (context, box) {
        final gap = u * 1.9;
        const cols = 6;
        final tileW = (box.maxWidth - padL - padR - gap * (cols - 1)) / cols;
        return Stack(
          clipBehavior: Clip.none,
          children: [
            // «المجموعة n / 14» at the right, a gold line to the left
            // (`redesign-c`, y 370 px).
            Positioned(
              left: padL + u * 30,
              right: padR + u * 4.8,
              top: u * 0.4, // owner review 7: lower, not stuck to the tabs
              height: u * 4.4,
              child: Directionality(
                textDirection: TextDirection.rtl,
                child: Row(
                  children: [
                    Transform.translate(
                      offset: Offset(0, -u * 0.3),
                      child: Text(
                        'المجموعة  \u2066$earned\u2009/\u2009${items.length}\u2069',
                        style: readex(u * 3.45, weight: 680, color: _ink),
                      ),
                    ),
                    SizedBox(width: u * 3),
                    Expanded(child: _SideLine(u: u, towardRight: true)),
                  ],
                ),
              ),
            ),
            Positioned(
              left: 0,
              right: 0,
              top: u * 5.8, // owner review 6/7: room under «المجموعة»; the grid scrolls
              bottom: 0,
              // Critic v1: the next row fades out at the bottom (scrollable).
              child: ShaderMask(
                blendMode: BlendMode.dstIn,
                shaderCallback: (r) => LinearGradient(
                  begin: Alignment.topCenter,
                  end: Alignment.bottomCenter,
                  stops: [0, (r.height - u * 4) / r.height, 1],
                  colors: const [
                    Color(0xFF000000),
                    Color(0xFF000000),
                    Color(0x00000000),
                  ],
                ).createShader(r),
                child: ScrollConfiguration(
                  behavior: const DragScroll(),
                  child: GridView.builder(
                    physics: const BouncingScrollPhysics(),
                    padding: EdgeInsets.fromLTRB(
                      padL,
                      u * 0.6,
                      padR,
                      u * 4,
                    ), // cusp visible
                    gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(
                      crossAxisCount: cols,
                      crossAxisSpacing: gap,
                      mainAxisSpacing: u * 1.05,
                      childAspectRatio: tileW / (u * 23.45),
                    ),
                    itemCount: items.length,
                    itemBuilder: (context, i) => RepaintBoundary(
                      child: _CollectionTile(
                        u: u,
                        item: items[i],
                        onTap: () => onOpen(items[i]),
                      ),
                    ),
                  ),
                ),
              ),
            ),
          ],
        );
      },
    );
  }
}

/// Rarity pill colours of `redesign-c` (conflict N6: no token).
const _rarityColors = {
  Rarity.common: (Color(0xFFB9C4BC), Color(0xFF8A7A68)),
  Rarity.uncommon: (Color(0xFF6FD08C), Color(0xFF2F9A4A)),
  Rarity.rare: (Color(0xFF6FB6F2), Color(0xFF2F78C2)),
  Rarity.epic: (Color(0xFFB98CF0), Color(0xFF5A2596)),
  Rarity.legendary: (Color(0xFFF2B623), Color(0xFFB57B06)),
};

class _CollectionTile extends StatelessWidget {
  const _CollectionTile({
    required this.u,
    required this.item,
    required this.onTap,
  });
  final double u;
  final CollectionItem item;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final p = _p;
    final light = p.t > 0.5;
    final img = Image.asset(
      item.image,
      fit: BoxFit.contain,
      filterQuality: FilterQuality.medium,
    );
    final rc = p.c(
      _rarityColors[item.rarity]!.$1,
      _rarityColors[item.rarity]!.$2,
    );
    final rim = item.earned
        ? p.c(RateelColors.achDoneGreen, RateelColors.achLDoneRim)
        : p.c(RateelColors.achArchGold, RateelColors.achLLockedTileRim);
    return GestureDetector(
      behavior: HitTestBehavior.opaque,
      onTap: onTap,
      // Owner 2026-11-29: the arch is part of the tile (its top edge rises
      // into a pointed mihrab over the medal), as `redesign-c`.
      child: CustomPaint(
        painter: _ArchTilePainter(
          u: u,
          fill: light
              ? item.earned
                    ? const [
                        RateelColors.achLDoneFill,
                        RateelColors.achLDoneFill,
                      ]
                    : const [
                        RateelColors.pracLTileTop,
                        RateelColors.pracLTileBottom,
                      ]
              : const [
                  RateelColors.achCardTop,
                  RateelColors.achCardMid,
                  RateelColors.achCardBottom,
                ],
          rim: rim.withValues(alpha: item.earned ? 0.95 : (light ? 1 : 0.6)),
          glow: item.earned
              ? rim.withValues(alpha: light ? 0.18 : 0.22)
              : (light ? const Color(0x148A5A22) : const Color(0x00000000)),
          light: light,
          dim: !item.earned,
        ),
        child: LayoutBuilder(
          builder: (context, b) => Stack(
            clipBehavior: Clip.none,
            children: [
              Positioned(
                // Critic v3: dark 9.4u inside the arch, light 12.2u under
                // the cusp.
                left: b.maxWidth / 2 - u * (light ? 5.5 : 4.5),
                width: u * (light ? 11.0 : 9.0),
                top: u * (light ? 1.5 : 3.75),
                height: u * (light ? 11.0 : 9.0),
                child: item.earned ? img : _LockedMedal(asset: item.startImage),
              ),
              Positioned(
                left: u * 1.2,
                right: u * 1.2,
                top: u * 12.6,
                height: u * 4.6,
                child: Center(
                  child: FittedBox(
                    fit: BoxFit.scaleDown,
                    child: Text(
                      item.name,
                      maxLines: 1,
                      style: readex(u * 3.5, weight: 580, color: _ink),
                    ),
                  ),
                ),
              ),
              Positioned(
                left: 0,
                right: 0,
                top: u * 18.0,
                height: u * 3.9,
                child: Center(
                  child: Container(
                    padding: EdgeInsets.symmetric(horizontal: u * 3.0),
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(u * 1.9),
                      color: rc.withValues(alpha: light ? 0.12 : 0.16),
                      border: Border.all(
                        color: rc.withValues(alpha: 0.7),
                        width: math.max(1.0, u * 0.16),
                      ),
                    ),
                    child: Transform.translate(
                      offset: Offset(0, -u * 0.25),
                      child: Text(
                        rarityLabels[item.rarity]!,
                        style: readex(u * 2.7, weight: 580, color: rc),
                      ),
                    ),
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

// ------------------------------------------------------------ detail sheet

/// Detail of an achievement or a badge (Angular `achievement-details-modal`,
/// without the share button: backlog). Same panel as 27.
class _DetailDialog extends StatelessWidget {
  const _DetailDialog({required this.item});
  final CollectionItem item;

  @override
  Widget build(BuildContext context) {
    final u = MediaQuery.sizeOf(context).height / 100;
    final img = Image.asset(
      item.image,
      height: u * 25.4,
      filterQuality: FilterQuality.medium,
    );
    const inset = 4.6;
    // Light theme (owner, 2026-11-30, review page 13d): the sheet follows
    // the app's light palette, as the detail panel of 27.
    final pal = appPal(context);
    final ink = pal.c(RateelColors.leaderText, RateelLight.ink);
    // A dialog route has no Material: without it the reward number got the
    // yellow debug underline.
    return Material(
      type: MaterialType.transparency,
      child: Center(
        child: SizedBox(
          width: u * 57.6,
          height: u * 70.5,
          child: Stack(
            clipBehavior: Clip.none,
            children: [
              Positioned.fill(
                child: CustomPaint(
                  painter: ArchPanelPainter(pal: pal, u: u),
                ),
              ),
              Positioned(
                left: 0,
                right: 0,
                top: u * 2.9,
                height: u * 25.4,
                child: Center(
                  child: item.earned
                      ? img
                      : SizedBox(
                          height: u * 25.4,
                          child: _LockedMedal(
                            asset: item.startImage,
                            alwaysDark: !pal.light,
                          ),
                        ),
                ),
              ),
              Positioned(
                left: u * 2,
                right: u * 2,
                top: u * 28.8,
                height: u * 6,
                child: Center(
                  child: FittedBox(
                    fit: BoxFit.scaleDown,
                    child: Text(
                      item.name,
                      maxLines: 1,
                      style: readex(u * 5.2, weight: 600, color: ink).copyWith(
                        shadows: pal.light ? null : titleShadows(u),
                        decoration: TextDecoration.none,
                      ),
                    ),
                  ),
                ),
              ),
              Positioned(
                left: u * inset,
                right: u * inset,
                top: u * 34.0,
                height: u * 9.4,
                child: Center(
                  child: Text(
                    item.description,
                    textAlign: TextAlign.center,
                    style: readex(
                      u * 3.0,
                      weight: 380,
                      color: ink.withValues(alpha: 0.92),
                    ).copyWith(height: 1.35, decoration: TextDecoration.none),
                  ),
                ),
              ),
              Positioned(
                left: u * 4.9,
                top: u * 45.2,
                height: u * 3.5,
                child: Center(
                  child: Directionality(
                    textDirection: TextDirection.ltr,
                    child: Text(
                      item.progressText.replaceAll(' / ', '\u2009/\u2009'),
                      style: readex(
                        u * 3.4,
                        weight: 600,
                        color: ink,
                      ).copyWith(decoration: TextDecoration.none),
                    ),
                  ),
                ),
              ),
              Positioned(
                right: u * inset,
                top: u * 45.2,
                width: u * 35.4,
                height: u * 3.5,
                child: BadgeProgressBar(u: u, share: item.share),
              ),
              Positioned(
                left: u * inset,
                right: u * inset,
                top: u * 52.0,
                height: u * 1.2,
                child: GoldDivider(u: u),
              ),
              Positioned(
                left: u * inset,
                right: u * inset,
                top: u * 54.9,
                height: u * 11.7,
                child: RewardBox(u: u, reward: item.reward),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// One gold line that is bright at the [towardRight] end (next to a title)
/// and fades outward, with a small diamond at the bright end (critic v1:
/// 0.3u thick, fading over ≈ 29u).
class _SideLine extends StatelessWidget {
  const _SideLine({required this.u, required this.towardRight});
  final double u;
  final bool towardRight;

  @override
  Widget build(BuildContext context) {
    final gold = _p.c(RateelColors.dividerMid, RateelColors.pracLSeparator);
    return SizedBox(
      height: u * 1.6,
      child: CustomPaint(
        painter: _SideLinePainter(u: u, right: towardRight, color: gold),
      ),
    );
  }
}

class _SideLinePainter extends CustomPainter {
  _SideLinePainter({required this.u, required this.right, required this.color});
  final double u;
  final bool right;
  final Color color;

  @override
  void paint(Canvas canvas, Size size) {
    final cy = size.height / 2;
    final d = u * 1.1; // half diagonal of the diamond (critic v4)
    final inner = right ? size.width - d : d;
    final len = math.min(size.width - d * 2, u * 29);
    final outer = right ? inner - len : inner + len;
    final line = Rect.fromLTRB(
      math.min(inner, outer),
      cy - u * 0.22,
      math.max(inner, outer),
      cy + u * 0.22,
    );
    canvas.drawRect(
      line,
      Paint()
        ..shader = LinearGradient(
          begin: right ? Alignment.centerRight : Alignment.centerLeft,
          end: right ? Alignment.centerLeft : Alignment.centerRight,
          colors: [color, color.withValues(alpha: 0)],
        ).createShader(line),
    );
    final c = Offset(inner, cy);
    canvas.drawPath(
      Path()
        ..moveTo(c.dx - d, cy)
        ..lineTo(c.dx, cy - d)
        ..lineTo(c.dx + d, cy)
        ..lineTo(c.dx, cy + d)
        ..close(),
      Paint()..color = color,
    );
  }

  @override
  bool shouldRepaint(_SideLinePainter old) =>
      old.u != u || old.right != right || old.color != color;
}

/// Collection tile (owner review 2, critic v3, `redesign-c`). Dark: a plain
/// tile with a thin pointed arch INSIDE it (apex 0.9u under the rim, straight
/// flanks, legs, small feet; the line bright at the apex fading to olive at
/// the feet). Light: the tile's top edge swells into a broad ogee cusp, no
/// inner arch.
class _ArchTilePainter extends CustomPainter {
  _ArchTilePainter({
    required this.u,
    required this.fill,
    required this.rim,
    required this.glow,
    required this.light,
    required this.dim,
  });
  final double u;
  final List<Color> fill;
  final Color rim;
  final Color glow;
  final bool light;

  /// Locked tile: the arch at 70 %.
  final bool dim;

  static const top = 1.05; // u: the tile's top edge (room for the cusp)
  static const archApex = 1.1; // u under the top edge

  Path _tile(Size size) {
    final r = u * 2.8;
    final t = u * top;
    final w = size.width;
    final h = size.height;
    final cx = w / 2;
    final p = Path()..moveTo(r, t);
    if (light) {
      p
        // Owner 2026-11-29: a pointed cusp as the reference (concave flanks
        // meeting in a sharp tip, 1.6u high), not a soft swell.
        ..lineTo(cx - u * 3.0, t)
        ..cubicTo(cx - u * 1.8, t, cx - u * 0.8, t - u * 0.6, cx, t - u * 1.6)
        ..cubicTo(cx + u * 0.8, t - u * 0.6, cx + u * 1.8, t, cx + u * 3.0, t);
    }
    return p
      ..lineTo(w - r, t)
      ..arcToPoint(Offset(w, t + r), radius: Radius.circular(r))
      ..lineTo(w, h - r)
      ..arcToPoint(Offset(w - r, h), radius: Radius.circular(r))
      ..lineTo(r, h)
      ..arcToPoint(Offset(0, h - r), radius: Radius.circular(r))
      ..lineTo(0, t + r)
      ..arcToPoint(Offset(r, t), radius: Radius.circular(r))
      ..close();
  }

  Path _arch(Size size) {
    final cx = size.width / 2;
    final a0 = u * (top + archApex);
    Path half(double s) => Path()
      ..moveTo(cx, a0)
      ..cubicTo(
        cx - s * u * 1.2,
        a0 + u * 0.6,
        cx - s * u * 6.6,
        a0 + u * 3.2,
        cx - s * u * 6.45,
        a0 + u * 6.3,
      )
      ..lineTo(cx - s * u * 6.6, a0 + u * 8.8)
      ..quadraticBezierTo(
        cx - s * u * 6.7,
        a0 + u * 9.2,
        cx - s * u * 7.4,
        a0 + u * 9.2,
      );
    return Path()
      ..addPath(half(1), Offset.zero)
      ..addPath(half(-1), Offset.zero);
  }

  @override
  void paint(Canvas canvas, Size size) {
    final tile = _tile(size);
    if (glow.a > 0) {
      canvas.drawPath(
        light ? tile.shift(Offset(0, u * 0.3)) : tile,
        Paint()
          ..color = glow
          ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 1.3),
      );
    }
    canvas.drawPath(
      tile,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: fill,
        ).createShader(Offset.zero & size),
    );
    if (!light) {
      final a0 = u * (top + archApex);
      final cx = size.width / 2;
      final k = dim ? 0.7 : 1.0;
      // Soft light inside the arch, behind the medal.
      canvas.drawCircle(
        Offset(cx, a0 + u * 3.5),
        u * 6,
        Paint()
          ..shader =
              RadialGradient(
                colors: [
                  const Color(0xFF2E7A48).withValues(alpha: 0.18 * k),
                  const Color(0x002E7A48),
                ],
              ).createShader(
                Rect.fromCircle(
                  center: Offset(cx, a0 + u * 3.5),
                  radius: u * 6,
                ),
              ),
      );
      canvas.drawPath(
        _arch(size),
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = u * 0.3
          ..strokeCap = StrokeCap.round
          ..shader = LinearGradient(
            begin: Alignment.topCenter,
            end: Alignment.bottomCenter,
            colors: [
              const Color(0xFFFFF6D0).withValues(alpha: k),
              const Color(0xFFC9A640).withValues(alpha: k),
              const Color(0xFF6E6A22).withValues(alpha: 0.6 * k),
            ],
            stops: const [0, 0.33, 1],
          ).createShader(Rect.fromLTWH(0, a0, size.width, u * 9.2)),
      );
    }
    final w = math.max(1.0, u * (light ? 0.3 : 0.24));
    canvas.drawPath(
      tile,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = w
        ..strokeJoin = StrokeJoin.round
        ..color = rim,
    );
    if (light) {
      // White inner bevel (critic v3).
      canvas.save();
      canvas.clipPath(tile);
      canvas.drawPath(
        tile,
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = u * 0.6
          ..color = const Color(0xCCFFFFFF),
      );
      canvas.restore();
    }
  }

  @override
  bool shouldRepaint(_ArchTilePainter old) =>
      old.u != u ||
      old.rim != rim ||
      old.glow != glow ||
      old.light != light ||
      old.dim != dim ||
      old.fill != fill;
}

/// The owner's arch image; locked cards show it desaturated and dimmer.
class _ArchImage extends StatelessWidget {
  const _ArchImage({required this.asset, required this.dim});
  final String asset;
  final bool dim;

  @override
  Widget build(BuildContext context) {
    final img = Image.asset(
      asset,
      fit: BoxFit.fill, // critic v4
      filterQuality: FilterQuality.medium,
    );
    if (!dim) return img;
    return Opacity(
      opacity: 0.8,
      child: ColorFiltered(
        colorFilter: const ColorFilter.matrix([
          0.45, 0.45, 0.1, 0, 0, //
          0.4, 0.5, 0.1, 0, 0, //
          0.4, 0.45, 0.15, 0, 0, //
          0, 0, 0, 1, 0,
        ]),
        child: img,
      ),
    );
  }
}

/// Critic v4: the cusp on the top edge of a light card (apex 2u above the
/// rim, base 12u), filled with the card colour, the rim continuing over it.
class _CuspPainter extends CustomPainter {
  _CuspPainter({required this.u, required this.fill, required this.rim});
  final double u;
  final Color fill;
  final Color rim;

  @override
  void paint(Canvas canvas, Size size) {
    final cx = size.width / 2;
    final t = u * 2.1; // the card's top edge inside this box
    final curve = Path()
      ..moveTo(cx - u * 6.0, t)
      ..cubicTo(
        cx - u * 3.6,
        t,
        cx - u * 1.6,
        t - u * 0.9,
        cx - u * 0.4,
        t - u * 1.8,
      )
      ..quadraticBezierTo(cx, t - u * 2.1, cx + u * 0.4, t - u * 1.8)
      ..cubicTo(cx + u * 1.6, t - u * 0.9, cx + u * 3.6, t, cx + u * 6.0, t);
    final body = Path.from(curve)
      ..lineTo(cx + u * 6.0, t + u * 0.5)
      ..lineTo(cx - u * 6.0, t + u * 0.5)
      ..close();
    canvas.drawPath(body, Paint()..color = fill);
    canvas.drawPath(
      curve,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = math.max(1.0, u * 0.3)
        ..strokeJoin = StrokeJoin.round
        ..color = rim,
    );
  }

  @override
  bool shouldRepaint(_CuspPainter old) =>
      old.u != u || old.fill != fill || old.rim != rim;
}

/// Critic v4: rim of the dark points pill, lit gold at the top.
class _PillRimPainter extends CustomPainter {
  _PillRimPainter({required this.u});
  final double u;

  @override
  void paint(Canvas canvas, Size size) {
    final w = math.max(1.0, u * 0.2);
    final r = RRect.fromRectAndRadius(
      (Offset.zero & size).deflate(w / 2),
      Radius.circular(size.height / 2),
    );
    canvas.drawRRect(
      r,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = w
        ..shader = const LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [Color(0xFFD9BE57), Color(0xFF4A5A30)],
          stops: [0, 0.6],
        ).createShader(Offset.zero & size),
    );
  }

  @override
  bool shouldRepaint(_PillRimPainter old) => old.u != u;
}
