import 'dart:math' as math;

import 'package:flutter_svg/flutter_svg.dart';
import 'package:material_ui/material_ui.dart';

import '../badges/badges_screen.dart'
    show BadgeProgressBar, DragScroll, GoldDivider, GoldSubtitle;
import '../core/app_settings.dart';
import '../core/haptics.dart';
import '../courses/course_data.dart';
import '../gamification/points.dart';
import '../leaderboard/leaderboard_screen.dart'
    show GoldRimPainter, LeaderRibbon, ribbonAsset;
import '../lessons/lesson_data.dart';
import '../lessons/lesson_decor.dart' show LessonPal;
import '../practice/practice_screen.dart' show practiceLightBg;
import '../theme/rateel_theme.dart';
import '../units/unit_data.dart';

/// Level detail page «المستوى الثالث» (screen 13, owner's second reference:
/// docs/flutter/screens/13-achievements/reference-level-detail.webp, plan §9).
/// Opened by tapping the level emblem of 13. Level N = course N: the rows are
/// the real units of that course with their real progress today (owner,
/// 2026-11-27); the tabs الإنجازات / ترتيب المستوى are «coming soon».
class LevelScreen extends StatefulWidget {
  const LevelScreen({super.key, required this.level});
  final int level;

  /// Review aid: `?level=1` opens the level page of level 1 above 13.
  static int? startLevel;

  @override
  State<LevelScreen> createState() => _LevelScreenState();
}

const _ordinals = [
  'الأول',
  'الثاني',
  'الثالث',
  'الرابع',
  'الخامس',
  'السادس',
  'السابع',
  'الثامن',
  'التاسع',
  'العاشر',
  'الحادي عشر',
  'الثاني عشر',
];

/// Theme: 0 dark, 1 light (the toggle of 23), as screen 13.
LessonPal get _p => LessonPal(AppSettings.light.value ? 1 : 0);
Color get _ink => _p.c(RateelColors.leaderText, RateelColors.pracLInk);

String levelName(int level) => level >= 1 && level <= _ordinals.length
    ? 'المستوى ${_ordinals[level - 1]}'
    : 'المستوى $level';

class _LevelScreenState extends State<LevelScreen>
    with SingleTickerProviderStateMixin {
  late final AnimationController _entry = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 1500),
  );
  int _tab = 0;
  bool _precached = false;

  @override
  void initState() {
    super.initState();
    AppSettings.light.addListener(_onTheme);
  }

  void _onTheme() => setState(() {});

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_precached) return;
    _precached = true;
    Future.wait([
          for (final a in [
            ribbonAsset,
            'assets/ui/coming_soon/background.webp',
            practiceLightBg,
            'assets/ui/badges/blank_gold.webp',
            coinAssetOf,
          ])
            precacheImage(AssetImage(a), context),
        ])
        .timeout(const Duration(seconds: 2), onTimeout: () => [])
        .whenComplete(() {
          if (mounted) _entry.forward();
        });
  }

  @override
  void dispose() {
    AppSettings.light.removeListener(_onTheme);
    _entry.dispose();
    super.dispose();
  }

  double _iv(double b, double e, [Curve c = Curves.easeOutCubic]) =>
      c.transform(((_entry.value - b) / (e - b)).clamp(0.0, 1.0));

  int get _course => widget.level - 1;

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, box) {
        final u = box.maxHeight / 100;
        final w = box.maxWidth;
        final left = u * 7.0;
        const leftW = 56.4;
        final panelTop = u * 22.7;
        final panelBottom = box.maxHeight - u * 5.3;
        final rightLeft = left + u * leftW + u * 3.4;
        final rightRight = w - u * 3.6;
        final course = _course >= 0 && _course < courses.length
            ? courses[_course]
            : null;
        final p = _p;
        return AnimatedBuilder(
          animation: _entry,
          builder: (context, _) => Stack(
            clipBehavior: Clip.none,
            children: [
              // Background of 30 / 31 / 13 (redesign-d: gold oval, corners,
              // wave), the mosque at the left of the ribbon.
              Positioned.fill(
                key: const ValueKey('bg'),
                child: RepaintBoundary(
                  child: p.t > 0.5
                      ? Image(
                          image: AssetImage(practiceLightBg),
                          fit: BoxFit.fill,
                        )
                      : const Image(
                          image: AssetImage(
                            'assets/ui/coming_soon/background.webp',
                          ),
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
                      'assets/ui/decor/mosque.webp',
                      fit: BoxFit.contain,
                      color: p.c(
                        RateelColors.achMosque,
                        RateelColors.pracLMosque,
                      ),
                      colorBlendMode: BlendMode.srcIn,
                    ),
                  ),
                ),
              ),
              Positioned(
                key: const ValueKey('ribbon'),
                left:
                    (w - u * 76) / 2 +
                    u * 7.5, // critic v4: clear of the mosque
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
                      title: levelName(widget.level),
                      // Critic v3: the reference's ends sit 0.3–0.4u lower
                      // (sag ×1.4) and the title is wider.
                      titleScale: p.t > 0.5 ? 1.03 : 1.06, // critic v4
                      sagScale:
                          1.75, // follows the band's centre line (measured)
                      stretchX: p.t > 0.5 ? 1.15 : 1.06,
                      asset: p.t > 0.5
                          ? 'assets/ui/achievements/ribbon_light.webp'
                          : ribbonAsset,
                      titleColors: p.t > 0.5
                          ? const [Color(0xFF6A3E12), Color(0xFF4A2A0C)]
                          : null,
                      titleShadow: p.t < 0.5,
                      centre: p.t > 0.5 ? 0.424 : 0.427, // owner review 7: measured, text centre ≈ band centre + 2px as the reference
                    ),
                  ),
                ),
              ),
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
                    text: course?.description ?? 'دروس هذا المستوى',
                    color: p.t > 0.5 ? RateelColors.pracLInk : null,
                  ),
                ),
              ),
              Positioned(
                key: const ValueKey('left'),
                left: left,
                top: panelTop + u * 1.2 * (1 - _iv(0.1, 0.4)),
                width: u * leftW,
                height: panelBottom - panelTop,
                child: Opacity(
                  opacity: _iv(0.1, 0.4),
                  child: RepaintBoundary(
                    child: _LeftPanel(u: u, level: widget.level),
                  ),
                ),
              ),
              Positioned(
                key: const ValueKey('right'),
                left: rightLeft,
                right: w - rightRight,
                top: panelTop + u * 1.2 * (1 - _iv(0.15, 0.45)),
                height: panelBottom - panelTop,
                child: Opacity(
                  opacity: _iv(0.15, 0.45),
                  child: RepaintBoundary(
                    child: _RightPanel(
                      u: u,
                      tab: _tab,
                      course: _course,
                      entry: _entry,
                      onTab: (i) {
                        if (i == _tab) return;
                        Haptics.tap();
                        setState(() => _tab = i);
                      },
                    ),
                  ),
                ),
              ),
            ],
          ),
        );
      },
    );
  }
}

const coinAssetOf = 'assets/ui/leaderboard/coins_gold.webp';

// ------------------------------------------------------------- left panel

class _LeftPanel extends StatelessWidget {
  const _LeftPanel({required this.u, required this.level});
  final double u;
  final int level;

  @override
  Widget build(BuildContext context) {
    final points = userPoints.value;
    final reached = levelOf(points);
    // Progress through this level: full when it is behind, empty when ahead.
    final share = reached == level
        ? levelShare(points)
        : (reached > level ? 1.0 : 0.0);
    final start = levelStart(level);
    final end = levelEnd(level);
    final size = end == null ? 0 : end - start;
    final current = reached == level
        ? points - start
        : (reached > level ? size : 0);
    // Mock reward (display only, BACKLOG): 1K coins per level.
    final reward = '${level}K';
    const inset = 4.6;
    final light = _p.t > 0.5;
    return CustomPaint(
      // Owner review 2 + critic v3: a concave «tent» arch, neon rim with an
      // inner glow, inner mihrab line (`redesign-d`).
      painter: _LevelPanelPainter(u: u, light: light),
      child: Stack(
        clipBehavior: Clip.none,
        children: [
          Positioned(
            left: 0,
            right: 0,
            top: u * 2.4,
            height: u * 22.7,
            child: Center(
              child: AspectRatio(
                aspectRatio: 487 / 512,
                child: Stack(
                  fit: StackFit.expand,
                  children: [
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
                            child: FittedBox(
                              fit: BoxFit.scaleDown,
                              child: Transform.translate(
                                offset: Offset(0, -u * 0.5),
                                child: Directionality(
                                  textDirection: TextDirection.ltr,
                                  child: Text(
                                    '$level',
                                    style: readex(
                                      u * 12,
                                      weight: 760,
                                      color: RateelColors.countText,
                                    ),
                                  ),
                                ),
                              ),
                            ),
                          ),
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
          Positioned(
            left: u * 2,
            right: u * 2,
            top: u * 25.8,
            height: u * 6,
            child: Center(
              child: FittedBox(
                fit: BoxFit.scaleDown,
                child: Text(
                  levelName(level),
                  maxLines: 1,
                  style: readex(
                    u * 5.2,
                    weight: 600,
                    color: _ink,
                  ).copyWith(shadows: light ? null : titleShadows(u)),
                ),
              ),
            ),
          ),
          Positioned(
            left: u * inset,
            right: u * inset,
            top: u * 31.7,
            height: u * 9.4,
            child: Center(
              child: Text(
                'أكمل دروس هذا المستوى لتنتقل إلى المستوى التالي',
                textAlign: TextAlign.center,
                style: readex(
                  u * 3.0,
                  weight: 400,
                  color: _ink.withValues(alpha: 0.92),
                ).copyWith(height: 1.35),
              ),
            ),
          ),
          Positioned(
            left: u * 4.9,
            top: u * 43.6,
            height: u * 3.5,
            child: Center(
              child: Directionality(
                textDirection: TextDirection.ltr,
                child: Text(
                  end == null ? '$points' : '$current / $size',
                  style: readex(u * 3.4, weight: 600, color: _ink),
                ),
              ),
            ),
          ),
          Positioned(
            right: u * inset,
            top: u * 43.6,
            width: u * 28.2,
            height: u * 3.5,
            child: BadgeProgressBar(
              u: u,
              share: share,
              track: light ? RateelColors.achLBarTrack : null,
              rim: light ? RateelColors.achLTabRim : null,
            ),
          ),
          Positioned(
            left: u * inset,
            right: u * inset,
            top: u * 50.2,
            height: u * 1.2,
            child: GoldDivider(u: u),
          ),
          Positioned(
            left: u * inset,
            right: u * inset,
            top: u * 54.1,
            height: u * 13.0,
            child: _LevelReward(u: u, reward: reward, light: light),
          ),
        ],
      ),
    );
  }
}

// ------------------------------------------------------------ right panel

class _RightPanel extends StatelessWidget {
  const _RightPanel({
    required this.u,
    required this.tab,
    required this.course,
    required this.entry,
    required this.onTab,
  });
  final double u;
  final int tab;
  final int course;
  final Animation<double> entry;
  final ValueChanged<int> onTab;

  static const _labels = ['الدروس', 'الإنجازات', 'ترتيب المستوى'];
  static const _icons = [
    'assets/ui/nav/quran.svg',
    'assets/ui/nav/leaderboard.svg',
    'assets/ui/nav/training.svg',
  ];
  static const _widths = [30.1, 29.9, 34.2];

  @override
  Widget build(BuildContext context) {
    final radius = BorderRadius.circular(u * 5.3);
    final light = _p.t > 0.5;
    return DecoratedBox(
      decoration: BoxDecoration(
        borderRadius: radius,
        boxShadow: [
          BoxShadow(
            color: RateelColors.gold.withValues(alpha: light ? 0.1 : 0.15),
            blurRadius: u * 2,
          ),
          BoxShadow(
            color: Colors.black.withValues(alpha: light ? 0.06 : 0.4),
            blurRadius: u * 2.2,
            offset: Offset(0, u * 0.6),
          ),
        ],
      ),
      child: CustomPaint(
        foregroundPainter: light
            ? _LightRimPainter(u: u, radius: u * 5.3)
            : GoldRimPainter(u: u, radius: u * 5.3),
        child: ClipRRect(
          borderRadius: radius,
          child: ColoredBox(
            color: light ? RateelColors.achLPanelTop : RateelColors.leaderBg,
            child: Stack(
              clipBehavior: Clip.none,
              children: [
                Positioned(
                  left: 0,
                  right: 0,
                  top: u * 9.2,
                  bottom: u * 1.5,
                  // Critic v1: rows never run under the rim; the next row
                  // fades out over 4u.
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
                    child: tab == 0
                        ? _UnitList(u: u, course: course, entry: entry)
                        : _SoonNote(u: u),
                  ),
                ),
                Positioned(
                  right: u * 4.9,
                  top: u * 2.3,
                  height: u * 6.1,
                  child: _tabs(),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Widget _tabs() {
    final h = u * 6.1;
    final rights = <double>[];
    var x = 0.0;
    for (final w in _widths) {
      rights.add(x);
      x += (w + 2.8) * u;
    }
    return SizedBox(
      width: x,
      height: h,
      child: Stack(
        clipBehavior: Clip.none,
        children: [
          for (var i = 0; i < 3; i++)
            Positioned(
              right: rights[i],
              top: 0,
              width: _widths[i] * u,
              height: h,
              child: DecoratedBox(
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(h / 2),
                  color: _p.t > 0.5 ? RateelColors.achLTabBar : null,
                  border: Border.all(
                    color: _p.c(RateelColors.rowRim, RateelColors.achLTabRim),
                    width: math.max(1.0, u * 0.2),
                  ),
                ),
              ),
            ),
          AnimatedPositioned(
            duration: const Duration(milliseconds: 360),
            curve: Curves.easeInOutCubic,
            right: rights[tab],
            top: 0,
            width: _widths[tab] * u,
            height: h,
            child: DecoratedBox(
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(h / 2),
                gradient: const LinearGradient(
                  begin: Alignment.topCenter,
                  end: Alignment.bottomCenter,
                  colors: [RateelColors.setGoldTop, RateelColors.setGoldBottom],
                ),
                boxShadow: [
                  BoxShadow(
                    color: RateelColors.gold.withValues(alpha: 0.18),
                    blurRadius: u * 1.4,
                  ),
                ],
              ),
            ),
          ),
          for (var i = 0; i < 3; i++)
            Positioned(
              right: rights[i],
              top: 0,
              width: _widths[i] * u,
              height: h,
              child: GestureDetector(
                behavior: HitTestBehavior.opaque,
                onTap: () => onTab(i),
                child: Center(
                  child: FittedBox(
                    fit: BoxFit.scaleDown,
                    child: Row(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        SvgPicture.asset(
                          _icons[i],
                          width: u * 3.6,
                          height: u * 3.6,
                          theme: SvgTheme(
                            currentColor: i == tab
                                ? RateelColors.countText
                                : _p.c(
                                    const Color(0xFFF4EAD0),
                                    RateelColors.pracLGlyph,
                                  ),
                          ),
                        ),
                        SizedBox(width: u * 1.2),
                        Transform.translate(
                          offset: Offset(0, -u * 0.45),
                          child: AnimatedDefaultTextStyle(
                            duration: const Duration(milliseconds: 300),
                            style: readex(
                              u * 3.2,
                              weight: i == tab ? 620 : 560,
                              color: i == tab ? RateelColors.countText : _ink,
                            ),
                            child: Text(_labels[i]),
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ),
            ),
        ],
      ),
    );
  }
}

class _SoonNote extends StatelessWidget {
  const _SoonNote({required this.u});
  final double u;

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Text(
            'قريبًا',
            style: readex(u * 6, weight: 600, color: RateelColors.setGoldTop),
          ),
          SizedBox(height: u * 1.2),
          Text(
            'هذه الميزة قادمة في التحديث القادم',
            style: readex(
              u * 3.0,
              weight: 400,
              color: _ink.withValues(alpha: 0.8),
            ),
          ),
        ],
      ),
    );
  }
}

enum _RowState { done, current, locked }

class _UnitList extends StatelessWidget {
  const _UnitList({required this.u, required this.course, required this.entry});
  final double u;
  final int course;
  final Animation<double> entry;

  @override
  Widget build(BuildContext context) {
    final units = course >= 0 && course < courses.length
        ? unitsOf(course)
        : const <Unit>[];
    if (units.isEmpty) return _SoonNote(u: u);
    final locked = course >= courses.length || courses[course].locked;
    final current = unitsProgressOf(course).current;
    return ScrollConfiguration(
      behavior: const DragScroll(),
      child: ListView.builder(
        physics: const BouncingScrollPhysics(),
        padding: EdgeInsets.fromLTRB(u * 3.8, u * 2.4, u * 3.8, u * 4),
        itemCount: units.length,
        itemBuilder: (context, i) {
          final unit = units[i];
          final state = locked
              ? _RowState.locked
              : i < current
              ? _RowState.done
              : i == current
              ? _RowState.current
              : _RowState.locked;
          final n = lessonsOf(unit.id).length;
          final done = state == _RowState.done ? n : lessonsDone(unit.id);
          return Padding(
            padding: EdgeInsets.only(bottom: u * 1.3), // pitch 13.7u
            child: RepaintBoundary(
              child: _UnitRow(
                u: u,
                unit: unit,
                state: state,
                lessons: n,
                done: done,
              ),
            ),
          );
        },
      ),
    );
  }
}

const _typeIcons = {
  UnitType.video: 'assets/ui/lessons/video.webp',
  UnitType.reading: 'assets/ui/lessons/read.webp',
  UnitType.practice: 'assets/ui/lessons/practice.webp',
  UnitType.test: 'assets/ui/lessons/test.webp',
};

class _UnitRow extends StatelessWidget {
  const _UnitRow({
    required this.u,
    required this.unit,
    required this.state,
    required this.lessons,
    required this.done,
  });
  final double u;
  final Unit unit;
  final _RowState state;
  final int lessons;
  final int done;

  @override
  Widget build(BuildContext context) {
    final radius = BorderRadius.circular(u * 3.6);
    final isCurrent = state == _RowState.current;
    final isLocked = state == _RowState.locked;
    final subtitle = lessons == 0 ? 'قريبًا' : '$lessons دروس';
    final light = _p.t > 0.5;
    return GestureDetector(
      behavior: HitTestBehavior.opaque,
      onTap: Haptics.tap,
      child: SizedBox(
        height: u * 12.4, // redesign-d: 4 rows visible (≈ 106 px)
        child: CustomPaint(
          foregroundPainter: isCurrent
              ? GoldRimPainter(u: u * 0.7, radius: u * 3.6, bright: true)
              : _RowRimPainter(u: u, radius: u * 3.6, light: light),
          child: DecoratedBox(
            decoration: BoxDecoration(
              borderRadius: radius,
              gradient: LinearGradient(
                begin: Alignment.topCenter,
                end: Alignment.bottomCenter,
                colors: light
                    ? const [Color(0xFFFFFAF3), RateelColors.pracLTileBottom]
                    : const [RateelColors.achCardTop, RateelColors.achCardMid],
              ),
              boxShadow: light && !isCurrent
                  ? [
                      BoxShadow(
                        color: const Color(0x1A8A5A22),
                        blurRadius: u * 1.4,
                        offset: Offset(0, u * 0.4),
                      ),
                    ]
                  : isCurrent
                  ? [
                      BoxShadow(
                        color: RateelColors.gold.withValues(alpha: 0.22),
                        blurRadius: u * 1.6,
                      ),
                    ]
                  : null,
            ),
            child: Padding(
              padding: EdgeInsets.symmetric(horizontal: u * 3.2),
              child: Row(
                children: [
                  // RTL: emblem at the right, then the texts, status at the left.
                  _UnitEmblem(u: u, type: unit.type, locked: isLocked),
                  SizedBox(width: u * 3.4),
                  Expanded(
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          unit.title,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: readex(
                            u * 3.6,
                            weight: 580,
                            color: _ink,
                          ).copyWith(shadows: light ? null : titleShadows(u)),
                        ),
                        Text(
                          subtitle,
                          maxLines: 1,
                          style: readex(
                            u * 3.0,
                            weight: 380,
                            color: _p.c(
                              RateelColors.leaderText.withValues(alpha: 0.78),
                              RateelColors.achLInkSoft,
                            ),
                          ),
                        ),
                      ],
                    ),
                  ),
                  _status(),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }

  Widget _status() {
    switch (state) {
      case _RowState.done:
        return Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            _StatusPill(u: u, text: 'مكتمل', color: _green),
            SizedBox(width: u * 1.6),
            _Disc(
              u: u,
              ring: _green,
              child: CustomPaint(painter: _TickPainter(u, _green)),
            ),
          ],
        );
      case _RowState.current:
        return Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            SizedBox(
              width: u * 14,
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Directionality(
                    textDirection: TextDirection.ltr,
                    child: Text(
                      '$done / $lessons',
                      style: readex(u * 3.3, weight: 620, color: _ink),
                    ),
                  ),
                  SizedBox(height: u * 0.5),
                  SizedBox(
                    height: u * 2.2,
                    child: BadgeProgressBar(
                      u: u * 0.62,
                      share: lessons == 0 ? 0 : done / lessons,
                      track: _p.t > 0.5 ? RateelColors.achLBarTrack : null,
                      rim: _p.t > 0.5 ? RateelColors.achLTabRim : null,
                    ),
                  ),
                ],
              ),
            ),
            SizedBox(width: u * 2),
            Container(
              width: u * 5.8,
              height: u * 5.8,
              decoration: const BoxDecoration(
                shape: BoxShape.circle,
                gradient: LinearGradient(
                  begin: Alignment.topCenter,
                  end: Alignment.bottomCenter,
                  colors: [RateelColors.setGoldTop, RateelColors.setGoldBottom],
                ),
              ),
              child: CustomPaint(painter: _PlayPainter(u)),
            ),
          ],
        );
      case _RowState.locked:
        return Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            _StatusPill(u: u, text: 'مقفل', color: _ink.withValues(alpha: 0.7)),
            SizedBox(width: u * 1.6),
            _Disc(
              u: u,
              ring: _p.c(
                RateelColors.leaderTabSeparator,
                RateelColors.achLLockedArch,
              ),
              child: SvgPicture.asset(
                'assets/ui/glyphs/lock.svg',
                theme: SvgTheme(currentColor: _ink.withValues(alpha: 0.85)),
              ),
            ),
          ],
        );
    }
  }
}

Color get _green => _p.c(RateelColors.achDoneGreen, RateelColors.achLDoneInk);

/// Light theme: one warm gold line (`redesign-d-level-light`).
class _LightRimPainter extends CustomPainter {
  _LightRimPainter({required this.u, required this.radius});
  final double u;
  final double radius;

  @override
  void paint(Canvas canvas, Size size) {
    final w = math.max(1.0, u * 0.3);
    canvas.drawRRect(
      RRect.fromRectAndRadius(
        (Offset.zero & size).deflate(w / 2),
        Radius.circular(radius - w / 2),
      ),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = w
        ..color = RateelColors.achLRimCore,
    );
  }

  @override
  bool shouldRepaint(_LightRimPainter old) =>
      old.u != u || old.radius != radius;
}

class _RowRimPainter extends CustomPainter {
  _RowRimPainter({required this.u, required this.radius, this.light = false});
  final double u;
  final double radius;
  final bool light;

  @override
  void paint(Canvas canvas, Size size) {
    final w = math.max(1.0, u * 0.24);
    canvas.drawRRect(
      RRect.fromRectAndRadius(
        (Offset.zero & size).deflate(w / 2),
        Radius.circular(radius - w / 2),
      ),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = w
        ..color = light
            ? RateelColors.pracLTileRim
            : const Color(0xFF5E9A74), // critic v2: visible dark rim
    );
  }

  @override
  bool shouldRepaint(_RowRimPainter old) =>
      old.u != u || old.radius != radius || old.light != light;
}

class _StatusPill extends StatelessWidget {
  const _StatusPill({required this.u, required this.text, required this.color});
  final double u;
  final String text;
  final Color color;

  @override
  Widget build(BuildContext context) {
    return Container(
      width: u * 15.5,
      height: u * 5.0,
      alignment: Alignment.center,
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(u * 2.8),
        border: Border.all(
          color: color.withValues(alpha: 0.65),
          width: math.max(1.0, u * 0.18),
        ),
      ),
      child: Transform.translate(
        offset: Offset(0, -u * 0.35),
        child: Text(text, style: readex(u * 3.3, weight: 540, color: color)),
      ),
    );
  }
}

class _Disc extends StatelessWidget {
  const _Disc({required this.u, required this.child, required this.ring});
  final double u;
  final Widget child;
  final Color ring;

  @override
  Widget build(BuildContext context) {
    return Container(
      width: u * 6.4,
      height: u * 6.4,
      padding: EdgeInsets.all(u * 0.9),
      decoration: BoxDecoration(
        shape: BoxShape.circle,
        border: Border.all(color: ring, width: math.max(1.0, u * 0.24)),
      ),
      child: child,
    );
  }
}

class _TickPainter extends CustomPainter {
  _TickPainter(this.u, this.color);
  final double u;
  final Color color;

  @override
  void paint(Canvas canvas, Size size) {
    final c = size.center(Offset.zero);
    canvas.drawPath(
      Path()
        ..moveTo(c.dx - u * 1.1, c.dy + u * 0.05)
        ..lineTo(c.dx - u * 0.25, c.dy + u * 0.9)
        ..lineTo(c.dx + u * 1.2, c.dy - u * 0.85),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = u * 0.55
        ..strokeCap = StrokeCap.round
        ..strokeJoin = StrokeJoin.round
        ..color = color,
    );
  }

  @override
  bool shouldRepaint(_TickPainter old) => old.u != u || old.color != color;
}

class _PlayPainter extends CustomPainter {
  _PlayPainter(this.u);
  final double u;

  @override
  void paint(Canvas canvas, Size size) {
    final c = size.center(Offset.zero);
    // Triangle pointing left (RTL: forward is to the left).
    canvas.drawPath(
      Path()
        ..moveTo(c.dx - u * 1.5, c.dy)
        ..lineTo(c.dx + u * 1.1, c.dy - u * 1.6)
        ..lineTo(c.dx + u * 1.1, c.dy + u * 1.6)
        ..close(),
      Paint()..color = RateelColors.countText,
    );
  }

  @override
  bool shouldRepaint(_PlayPainter old) => old.u != u;
}

/// Scalloped octagon (two squares) with the unit type icon, gold line.
class _UnitEmblem extends StatelessWidget {
  const _UnitEmblem({
    required this.u,
    required this.type,
    required this.locked,
  });
  final double u;
  final UnitType type;
  final bool locked;

  @override
  Widget build(BuildContext context) {
    final icon = Image.asset(
      _typeIcons[type]!,
      // Owner review 5: light = dark-brown icons, larger (`redesign-d` light).
      width: u * 6.2,
      height: u * 6.2,
      fit: BoxFit.contain,
      color: _p.t > 0.5 ? const Color(0xFF5A3510) : null,
      colorBlendMode: _p.t > 0.5 ? BlendMode.srcIn : null,
      // Critic v2: icons at full brightness also on locked rows.
    );
    // The owner's star frame (A6, critic v1), dimmed when locked.
    return SizedBox(
      width: u * 9.8,
      height: u * 9.8,
      child: Stack(
        alignment: Alignment.center,
        children: [
          Opacity(
            opacity: locked ? 0.85 : 1,
            child: Image.asset(
              'assets/ui/achievements/star8_${_p.t > 0.5 ? 'light' : 'dark'}.webp', // owner's P9/P10
              width: u * 9.8,
              height: u * 9.8,
              fit: BoxFit.contain,
              filterQuality: FilterQuality.medium,
            ),
          ),
          icon,
        ],
      ),
    );
  }
}

/// Left panel of the level page (owner review 2, critic v3): a concave «tent»
/// arch meeting the top edge at ±14u and rising 6.1u to a sharp point; neon
/// rim with an outer and an inner glow; inner mihrab line; lit fill.
class _LevelPanelPainter extends CustomPainter {
  _LevelPanelPainter({required this.u, required this.light});
  final double u;
  final bool light;

  Path _outline(Size size, {double inset = 0}) {
    final r = u * 5.3 - inset;
    final w = size.width;
    final h = size.height;
    final cx = w / 2;
    final top = inset;
    final a = u * 14 - inset;
    final rise = u * 6.1 - inset * 0.6;
    return Path()
      ..moveTo(inset + r, top)
      ..lineTo(cx - a, top)
      ..cubicTo(
        cx - a * 0.786,
        top,
        cx - a * 0.268,
        top - u * 1.1,
        cx,
        top - rise,
      )
      ..cubicTo(cx + a * 0.268, top - u * 1.1, cx + a * 0.786, top, cx + a, top)
      ..lineTo(w - inset - r, top)
      ..arcToPoint(Offset(w - inset, top + r), radius: Radius.circular(r))
      ..lineTo(w - inset, h - inset - r)
      ..arcToPoint(Offset(w - inset - r, h - inset), radius: Radius.circular(r))
      ..lineTo(inset + r, h - inset)
      ..arcToPoint(Offset(inset, h - inset - r), radius: Radius.circular(r))
      ..lineTo(inset, top + r)
      ..arcToPoint(Offset(inset + r, top), radius: Radius.circular(r))
      ..close();
  }

  @override
  void paint(Canvas canvas, Size size) {
    final path = _outline(size);
    final bounds = Rect.fromLTWH(
      0,
      -u * 6.1,
      size.width,
      size.height + u * 6.1,
    );
    final core = light ? const Color(0xFFE8B53C) : const Color(0xFFFCE249);
    // Outer glow and shadow.
    canvas.drawPath(
      path,
      Paint()
        ..color = RateelColors.gold.withValues(alpha: light ? 0.15 : 0.25)
        ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 1.0),
    );
    canvas.drawPath(
      path.shift(Offset(0, u * 0.6)),
      Paint()
        ..color = Colors.black.withValues(alpha: light ? 0.08 : 0.4)
        ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 1.1),
    );
    // Fill + halo behind the medal.
    canvas.drawPath(
      path,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: light
              ? const [RateelColors.achLPanelTop, RateelColors.achLPanelBottom]
              : const [Color(0xFF0B4A2C), Color(0xFF002D20)],
        ).createShader(bounds),
    );
    canvas.save();
    canvas.clipPath(path);
    canvas.drawCircle(
      Offset(size.width / 2, u * 13),
      u * 20,
      Paint()
        ..shader =
            RadialGradient(
              colors: light
                  ? const [Color(0x33FFFFFF), Color(0x00FFFFFF)]
                  : const [Color(0x4D1C6B3E), Color(0x001C6B3E)],
            ).createShader(
              Rect.fromCircle(
                center: Offset(size.width / 2, u * 13),
                radius: u * 20,
              ),
            ),
    );
    // Inner glow along the rim.
    canvas.drawPath(
      path,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = u * 1.6
        ..color = (light ? const Color(0xFFF3D79A) : const Color(0xFFB8C040))
            .withValues(alpha: light ? 0.35 : 0.28)
        ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 1.0),
    );
    // Inner mihrab line (`redesign-d`): from 2.4u under the outer apex it
    // falls as a wide dome, close to the sides at the medal's height.
    final cx = size.width / 2;
    final side = size.width / 2 - u * 2.4;
    Path innerHalf(double k) => Path()
      ..moveTo(cx, -u * 3.7)
      ..cubicTo(
        cx - k * u * 3,
        -u * 2.4,
        cx - k * u * 9,
        -u * 0.2,
        cx - k * u * 13,
        u * 2.6,
      )
      ..cubicTo(
        cx - k * (side - u * 1.0),
        u * 5.4,
        cx - k * side,
        u * 9,
        cx - k * side,
        u * 17,
      );
    final innerPaint = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = math.max(1.0, u * 0.22)
      ..color = light ? const Color(0xFFE5D2B5) : const Color(0xFF3A8C4E);
    canvas.drawPath(innerHalf(1), innerPaint);
    canvas.drawPath(innerHalf(-1), innerPaint);
    canvas.restore();
    // Rim.
    canvas.drawPath(
      path,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = u * 0.45
        ..strokeJoin = StrokeJoin.round
        ..color = core,
    );
    if (light) {
      canvas.drawPath(
        _outline(size, inset: u * 0.35),
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = u * 0.3
          ..color = const Color(0xCCFFFFFF),
      );
    }
  }

  @override
  bool shouldRepaint(_LevelPanelPainter old) =>
      old.u != u || old.light != light;
}

/// Reward box of the level page (critic v3): neon rim + glow, bigger coins
/// and «nK».
class _LevelReward extends StatelessWidget {
  const _LevelReward({
    required this.u,
    required this.reward,
    required this.light,
  });
  final double u;
  final String reward;
  final bool light;

  @override
  Widget build(BuildContext context) {
    final rim = light ? const Color(0xFFE8B53C) : const Color(0xFFF3DD55);
    return DecoratedBox(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(u * 3.3),
        gradient: LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: light
              ? const [RateelColors.pracLTileTop, RateelColors.pracLTileBottom]
              : const [Color(0xFF0A4A2B), Color(0xFF033520)],
        ),
        border: Border.all(color: rim, width: math.max(1.0, u * 0.3)),
        boxShadow: [
          BoxShadow(
            color: RateelColors.gold.withValues(alpha: light ? 0.15 : 0.25),
            blurRadius: u * 1.0,
          ),
        ],
      ),
      child: Stack(
        children: [
          Positioned(
            left: 0,
            right: 0,
            top: u * 1.6,
            height: u * 3.8,
            child: Center(
              child: Text(
                'مكافأة إتمام المستوى',
                style: readex(u * 3.1, weight: 560, color: _ink),
              ),
            ),
          ),
          Positioned(
            left: 0,
            right: 0,
            top: u * 5.4,
            height: u * 7,
            child: Center(
              child: Directionality(
                textDirection: TextDirection.ltr,
                child: Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Image.asset(coinAssetOf, height: u * 6.0),
                    SizedBox(width: u * 2.4),
                    Transform.translate(
                      offset: Offset(0, -u * 0.3),
                      child: Text(
                        reward,
                        style: readex(
                          u * 6.2,
                          weight: 700,
                          color: _ink,
                        ).copyWith(shadows: light ? null : titleShadows(u)),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
