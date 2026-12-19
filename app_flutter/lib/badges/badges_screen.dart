import 'dart:math' as math;
import 'dart:ui' as ui;
import 'dart:ui' show PointerDeviceKind, lerpDouble;

import 'package:flutter/rendering.dart' show RenderRepaintBoundary;
import 'package:material_ui/material_ui.dart';
import 'package:share_plus/share_plus.dart';

import '../core/haptics.dart';
import '../core/page_header.dart';
import '../core/sounds.dart';
import '../leaderboard/leaderboard_screen.dart'
    show GoldRimPainter, LeaderPal, coinAssets;
import '../theme/rateel_theme.dart';
import '../certificates/certificate_art.dart';
import '../certificates/certificate_store.dart';
import '../core/user_profile.dart';
import '../courses/course_data.dart';
import '../gamification/progress_rewards.dart' show lessonsDoneIn;
import '../lessons/lesson_data.dart' show lessonsOf;
import '../lessons/lesson_decor.dart' show LessonPal;
import '../lessons/test_lesson_page.dart'
    show LessonButton, LessonBtnGlyph, LessonTone;
import '../units/unit_data.dart' show unitsOf, courseProgressFromUnits;
import 'badge_data.dart';

part 'certificates_screen.dart';

/// Screen 27, badges (الأوسمة). Reference:
/// docs/flutter/screens/27-badges/reference.webp (1843×853), plan in
/// docs/flutter/screens/27-badges.md. Header, lattice, gold rims and coins are
/// the ones of screen 11 (one style for the whole app). Geometry in
/// u = 1% of the height, measured on the reference (u = 8.53 px).
class BadgesScreen extends StatefulWidget {
  const BadgesScreen({super.key});

  @override
  State<BadgesScreen> createState() => _BadgesScreenState();
}

class _M {
  _M(this.size) : u = size.height / 100;
  final Size size;
  final double u;

  double get panelTop => u * 23.4; // reference panels' rim at y 200
  double get panelBottom => size.height - u * 5.3;
  double get left => u * 4.2;
  double get leftW => u * 57.6;
  double get gap => u * 3.4;
  double get right => size.width - u * 3.6;
  Rect get leftPanel =>
      Rect.fromLTRB(left, panelTop, left + leftW, panelBottom);
  Rect get rightPanel =>
      Rect.fromLTRB(left + leftW + gap, panelTop, right, panelBottom);

  // Grid (inside the right panel): 4 columns, tiles 27.7u × 24.7u.
  double get gridPad => u * 3.8;
  double get tileGap => u * 3.6;
  double get tileH => u * 24.7;
  double get rowGap => u * 3.0;
  double get tileRadius => u * 3.2;
  double get tabsTop => u * 2.3;
  double get tabsH => u * 6.1;
  double get gridViewTop => u * 9.2;
  double get gridFirstTop => u * 3.1; // tiles start at 12.3u in the panel
  double get gridBottomPad => u * 5.4;
}

class _BadgesScreenState extends State<BadgesScreen>
    with TickerProviderStateMixin {
  _BadgePal get _k => _BadgePal.of(context);

  late final AnimationController _entry = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 1500),
  );
  late final AnimationController _fx = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 2000),
  );
  final _scroll = ScrollController();
  BadgeFilter _filter = BadgeFilter.all;
  late int _selected = firstInProgress().id;
  bool _precached = false;

  /// Badge being celebrated: kept «locked» for the order until the end.
  int? _fxId;

  /// Progress share the celebration of [_fxId] starts from.
  double _fxShare0 = 0;

  /// Last top-left of every tile, so a tile that leaves the filter fades out
  /// where it was.
  final Map<int, Offset> _lastPos = {};

  @override
  void initState() {
    super.initState();
    badgeEarned.addListener(_onEarned);
  }

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_precached) return;
    _precached = true;
    final assets = <String>{
      ...PageHeader.assets(appPal(context).light),
      coinAssets[0],
      kitPadlock,
      kitPadlockOpen,
      for (final b in badges) ...[medalAsset(b), medalStart(b)],
    };
    Future.wait([for (final a in assets) precacheImage(AssetImage(a), context)])
        .timeout(const Duration(seconds: 2), onTimeout: () => [])
        .whenComplete(() {
          if (!mounted) return;
          _entry.forward().whenComplete(() {
            // The celebration of a badge given before the screen opened.
            if (mounted && badgeEarned.value != null) {
              Future<void>.delayed(const Duration(milliseconds: 500), () {
                if (mounted) _onEarned();
              });
            }
          });
        });
  }

  @override
  void dispose() {
    badgeEarned.removeListener(_onEarned);
    _entry.dispose();
    _fx.dispose();
    _scroll.dispose();
    super.dispose();
  }

  double _iv(double begin, double end, [Curve curve = Curves.easeOutCubic]) =>
      curve.transform(((_entry.value - begin) / (end - begin)).clamp(0.0, 1.0));

  BadgeDef _def(int id) => badges.firstWhere((b) => b.id == id);

  List<BadgeDef> get _list => orderedBadges(_filter, holdLocked: _fxId);

  void _setFilter(BadgeFilter f) {
    if (f == _filter) return;
    Haptics.tap();
    setState(() {
      _filter = f;
      final list = _list;
      if (list.isNotEmpty && !list.any((b) => b.id == _selected)) {
        _selected = list.first.id;
      }
    });
    if (_scroll.hasClients) {
      _scroll.animateTo(
        0,
        duration: const Duration(milliseconds: 350),
        curve: Curves.easeOutCubic,
      );
    }
  }

  void _pick(BadgeDef b) {
    if (b.id == _selected) return;
    Haptics.tap();
    setState(() => _selected = b.id);
  }

  /// The first time a badge is earned: the locked medal turns gold, a short
  /// gold burst, the check ring pops (plan, «Motion»). One-shot, no endless
  /// animation (PERFORMANCE.md).
  Future<void> _onEarned() async {
    final id = badgeEarned.value;
    if (id == null || _fxId != null || !mounted) return;
    badgeEarned.value = null;
    final b = _def(id);
    // Earned elsewhere (lessons, tests, streak): played once here.
    final from = badgeCelebrations.remove(id);
    if (from == null && isEarned(b)) return;
    onBadgesChanged?.call();
    setState(() {
      _fxId = id;
      _filter = BadgeFilter.all;
      _selected = id;
    });
    // Scroll the tile into view.
    final list = _list;
    final i = list.indexWhere((e) => e.id == id);
    if (i >= 0 && _scroll.hasClients) {
      final m = _M(context.size ?? Size.zero);
      final row = i ~/ 4;
      final top = row * (m.tileH + m.rowGap);
      _scroll.animateTo(
        top.clamp(0.0, _scroll.position.maxScrollExtent),
        duration: const Duration(milliseconds: 400),
        curve: Curves.easeOutCubic,
      );
    }
    _fxShare0 = from ?? shareOf(b);
    _fx.forward(from: 0);
    // The padlock opens at 45–65% of the effect: the badge counts as earned
    // (sound, haptics) at 50%.
    await Future<void>.delayed(Duration(milliseconds: 1000));
    if (!mounted) return;
    celebrating = true;
    setBadgeProgress(id, b.total); // reward added to the points (E2)
    celebrating = false;
    Sounds.passed();
    Haptics.success();
    setState(() {});
    await _fx.forward();
    if (!mounted) return;
    setState(() => _fxId = null); // the tile glides to the earned group
    // Another badge earned meanwhile: its turn.
    if (badgeCelebrations.isNotEmpty) {
      badgeEarned.value = badgeCelebrations.keys.first;
    }
  }

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, box) {
        final m = _M(box.biggest);
        final u = m.u;
        final light = _k.p.light;
        return ColoredBox(
          color: _k.leaderBg, // under the background image while it loads
          child: AnimatedBuilder(
            animation: _entry,
            builder: (context, _) => Stack(
              clipBehavior: Clip.none,
              children: [
                // Top part as the 13 level page (owner 2026-11-30).
                Positioned.fill(
                  key: const ValueKey('header'),
                  child: PageHeader(
                    u: u,
                    light: light,
                    entry: _entry.value,
                    title: 'الأوسمة',
                    titleLift: 0.6,
                    titleSag: 1.2, // owner 2026-11-30: variant «6»
                    subtitle: 'مجموعة الأوسمة التي تحصل عليها في رحلتك في تعلم التجويد',
                    subtitleColor: light ? RateelColors.pracLInk : null,
                  ),
                ),
                Positioned.fromRect(
                  key: const ValueKey('detail'),
                  // The arch rises above the panel's top edge.
                  rect: m.leftPanel.translate(0, u * 1.2 * (1 - _iv(0.1, 0.4))),
                  child: Opacity(
                    opacity: _iv(0.1, 0.4),
                    child: _detailPanel(m),
                  ),
                ),
                Positioned.fromRect(
                  key: const ValueKey('grid-panel'),
                  rect: m.rightPanel.translate(
                    0,
                    u * 1.2 * (1 - _iv(0.15, 0.45)),
                  ),
                  child: Opacity(
                    opacity: _iv(0.15, 0.45),
                    child: _gridPanel(m),
                  ),
                ),
              ],
            ),
          ),
        );
      },
    );
  }

  // ------------------------------------------------------------------ left

  Widget _detailPanel(_M m) {
    final u = m.u;
    final b = _def(_selected);
    final earned = isEarned(b);
    return RepaintBoundary(
      child: CustomPaint(
        painter: ArchPanelPainter(pal: appPal(context), u: u),
        child: AnimatedSwitcher(
          duration: const Duration(milliseconds: 280),
          switchInCurve: Curves.easeOut,
          layoutBuilder: (current, previous) =>
              Stack(clipBehavior: Clip.none, children: [...previous, ?current]),
          child: _Detail(
            key: ValueKey('${b.id}-${earned && _fxId != b.id}'),
            u: u,
            badge: b,
            earned: earned,
            fx: _fxId == b.id ? _fx : null,
            fxShare: _fxShare0,
          ),
        ),
      ),
    );
  }

  // ----------------------------------------------------------------- right

  Widget _gridPanel(_M m) {
    final u = m.u;
    final radius = BorderRadius.circular(u * 5.3);
    return RepaintBoundary(
      child: DecoratedBox(
        decoration: BoxDecoration(
          borderRadius: radius,
          boxShadow: [
            BoxShadow(
              color: RateelColors.gold.withValues(alpha: 0.15),
              blurRadius: u * 2,
            ),
            BoxShadow(
              color: appPal(context).c(
                Colors.black.withValues(alpha: 0.4),
                RateelLight.railShade.withValues(alpha: 0.14),
              ),
              blurRadius: u * 2.2,
              offset: Offset(0, u * 0.6),
            ),
          ],
        ),
        child: CustomPaint(
          foregroundPainter: GoldRimPainter(
            k: LeaderPal.of(context),
            u: u,
            radius: u * 5.3,
          ),
          child: ClipRRect(
            borderRadius: radius,
            child: ColoredBox(
              color: _k.leaderBg,
              child: LayoutBuilder(
                builder: (context, box) {
                  return Stack(
                    clipBehavior: Clip.none,
                    children: [
                      Positioned(
                        key: const ValueKey('grid'),
                        left: 0,
                        right: 0,
                        top: m.gridViewTop,
                        bottom: 0,
                        child: _grid(m, box.maxWidth),
                      ),
                      Positioned(
                        key: const ValueKey('tabs'),
                        right: u * 4.9,
                        top: m.tabsTop,
                        height: m.tabsH,
                        width: box.maxWidth,
                        child: _FilterTabs(
                          u: u,
                          filter: _filter,
                          onPick: _setFilter,
                        ),
                      ),
                    ],
                  );
                },
              ),
            ),
          ),
        ),
      ),
    );
  }

  Widget _grid(_M m, double panelW) {
    final u = m.u;
    final list = _list;
    final index = {for (var i = 0; i < list.length; i++) list[i].id: i};
    final tileW = (panelW - m.gridPad * 2 - m.tileGap * 3) / 4;
    Offset posOf(int i) {
      final col = i % 4;
      final row = i ~/ 4;
      return Offset(
        panelW - m.gridPad - (col + 1) * tileW - col * m.tileGap,
        m.gridFirstTop + row * (m.tileH + m.rowGap),
      );
    }

    final rows = (list.length / 4).ceil();
    final height =
        m.gridFirstTop +
        rows * m.tileH +
        math.max(0, rows - 1) * m.rowGap +
        m.gridBottomPad;
    final children = <Widget>[];
    for (final b in badges) {
      final i = index[b.id];
      final pos = i == null ? (_lastPos[b.id] ?? Offset.zero) : posOf(i);
      _lastPos[b.id] = pos;
      // Entry: tiles pop in staggered (40 ms apart, plan «Motion»).
      final k = i == null ? 1.0 : _iv(0.3 + i * 0.027, 0.55 + i * 0.027);
      final fxOn = _fxId == b.id;
      children.add(
        AnimatedPositioned(
          key: ValueKey('tile-${b.id}'),
          duration: const Duration(milliseconds: 420),
          curve: Curves.easeInOutCubic,
          left: pos.dx,
          top: pos.dy + u * 1.0 * (1 - k),
          width: tileW,
          height: m.tileH,
          child: IgnorePointer(
            ignoring: i == null,
            child: AnimatedOpacity(
              duration: const Duration(milliseconds: 300),
              opacity: i == null ? 0 : k,
              child: GestureDetector(
                behavior: HitTestBehavior.opaque,
                onTap: () => _pick(b),
                child: RepaintBoundary(
                  child: fxOn
                      ? AnimatedBuilder(
                          animation: _fx,
                          builder: (context, _) => _BadgeTile(
                            u: u,
                            badge: b,
                            radius: m.tileRadius,
                            pop: k,
                            fx: _fx.value,
                            fxShare: _fxShare0,
                          ),
                        )
                      : _BadgeTile(
                          u: u,
                          badge: b,
                          radius: m.tileRadius,
                          pop: k,
                        ),
                ),
              ),
            ),
          ),
        ),
      );
    }
    // Selection rim and glow: one overlay that glides between the tiles.
    final si = index[_selected];
    final sp = si == null ? (_lastPos[-1] ?? Offset.zero) : posOf(si);
    if (si != null) _lastPos[-1] = sp;
    children.add(
      AnimatedPositioned(
        key: const ValueKey('rim'),
        duration: const Duration(milliseconds: 360),
        curve: Curves.easeInOutCubic,
        left: sp.dx,
        top: sp.dy,
        width: tileW,
        height: m.tileH,
        child: IgnorePointer(
          child: AnimatedOpacity(
            duration: const Duration(milliseconds: 250),
            opacity: si == null ? 0 : _iv(0.5, 0.75),
            child: _SelectionRim(u: u, radius: m.tileRadius),
          ),
        ),
      ),
    );
    return ScrollConfiguration(
      behavior: const DragScroll(),
      child: SingleChildScrollView(
        controller: _scroll,
        physics: const BouncingScrollPhysics(),
        child: SizedBox(
          height: height,
          child: Stack(clipBehavior: Clip.none, children: children),
        ),
      ),
    );
  }
}

class DragScroll extends ScrollBehavior {
  const DragScroll();

  @override
  Set<PointerDeviceKind> get dragDevices => {
    PointerDeviceKind.touch,
    PointerDeviceKind.mouse,
    PointerDeviceKind.trackpad,
  };

  @override
  Widget buildScrollbar(context, child, details) => child;
}

// ---------------------------------------------------------------- subtitle

class GoldSubtitle extends StatelessWidget {
  const GoldSubtitle({
    super.key,
    required this.u,
    this.text = 'مجموعة الأوسمة التي تحصل عليها في رحلتك في تعلم التجويد',
    this.color,
  });
  final double u;
  final String text;

  /// Optional text colour (screen 13 light theme); null = the 27 cream.
  final Color? color;

  @override
  Widget build(BuildContext context) {
    final ck = _BadgePal.of(context);
    Widget line(bool fadeLeft) => SizedBox(
      width: u * 11.5,
      height: math.max(1.0, u * 0.16),
      child: DecoratedBox(
        decoration: BoxDecoration(
          gradient: LinearGradient(
            colors: [ck.dividerEndClear, ck.dividerMid],
            begin: fadeLeft ? Alignment.centerLeft : Alignment.centerRight,
            end: fadeLeft ? Alignment.centerRight : Alignment.centerLeft,
          ),
        ),
      ),
    );
    Widget diamond() => Transform.rotate(
      angle: math.pi / 4,
      child: Container(
        width: u * 1.05,
        height: u * 1.05,
        decoration: BoxDecoration(
          border: Border.all(
            color: ck.dividerPeak,
            width: math.max(1.0, u * 0.18),
          ),
        ),
      ),
    );
    return Directionality(
      textDirection: TextDirection.ltr,
      child: Row(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          line(true),
          SizedBox(width: u * 0.5),
          diamond(),
          SizedBox(width: u * 2.6),
          Flexible(
            child: FittedBox(
              fit: BoxFit.scaleDown,
              child: Directionality(
                textDirection: TextDirection.rtl,
                child: Text(
                  text,
                  maxLines: 1,
                  style:
                      readex(
                        u * 3.15,
                        weight: 380,
                        color: color ?? ck.leaderText.withValues(alpha: 0.92),
                      ).copyWith(
                        shadows: color == null && !appPal(context).light
                            ? titleShadows(u)
                            : null,
                      ),
                ),
              ),
            ),
          ),
          SizedBox(width: u * 2.6),
          diamond(),
          SizedBox(width: u * 0.5),
          line(false),
        ],
      ),
    );
  }
}

// ----------------------------------------------------------- filter tabs

class _FilterTabs extends StatelessWidget {
  const _FilterTabs({
    required this.u,
    required this.filter,
    required this.onPick,
  });
  final double u;
  final BadgeFilter filter;
  final ValueChanged<BadgeFilter> onPick;

  static const _labels = ['الكل', 'مكتسبة', 'غير مكتسبة'];
  // Reference pill widths (172 / 197 / 214 px at u = 8.53).
  static const _widths = [20.2, 23.1, 25.1];
  static const _gap = 2.6;

  @override
  Widget build(BuildContext context) {
    final ck = _BadgePal.of(context);
    final lefts = <double>[]; // from the right edge, RTL order
    var x = 0.0;
    for (final w in _widths) {
      lefts.add(x);
      x += (w + _gap) * u;
    }
    final sel = filter.index;
    final h = u * 6.1;
    final lineW = math.max(1.0, u * 0.2);
    return Stack(
      clipBehavior: Clip.none,
      children: [
        for (var i = 0; i < 3; i++)
          Positioned(
            right: lefts[i],
            top: 0,
            width: _widths[i] * u,
            height: h,
            child: DecoratedBox(
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(h / 2),
                border: Border.all(color: ck.rowRim, width: lineW),
              ),
            ),
          ),
        // The gold pill glides to the chosen filter.
        AnimatedPositioned(
          duration: const Duration(milliseconds: 360),
          curve: Curves.easeInOutCubic,
          right: lefts[sel],
          top: 0,
          width: _widths[sel] * u,
          height: h,
          child: DecoratedBox(
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(h / 2),
              gradient: LinearGradient(
                begin: Alignment.topCenter,
                end: Alignment.bottomCenter,
                // Light (critic v1-a, 27 redesign light): brighter gold.
                colors: appPal(context).light
                    ? const [Color(0xFFFFE65A), Color(0xFFFFCD21)]
                    : const [
                        RateelColors.setGoldTop,
                        RateelColors.setGoldBottom,
                      ],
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
            right: lefts[i],
            top: 0,
            width: _widths[i] * u,
            height: h,
            child: GestureDetector(
              behavior: HitTestBehavior.opaque,
              onTap: () => onPick(BadgeFilter.values[i]),
              child: Center(
                // Readex sets Arabic low: lift it 0.45u (LESSONS-LEARNED).
                child: Transform.translate(
                  offset: Offset(0, -u * 0.45),
                  child: AnimatedDefaultTextStyle(
                    duration: const Duration(milliseconds: 300),
                    style: readex(
                      u * 3.0,
                      weight: i == sel ? 560 : 420,
                      color: i == sel ? RateelColors.countText : ck.leaderText,
                    ),
                    child: Text(_labels[i]),
                  ),
                ),
              ),
            ),
          ),
      ],
    );
  }
}

// ------------------------------------------------------------------ tile

class _BadgeTile extends StatelessWidget {
  const _BadgeTile({
    required this.u,
    required this.badge,
    required this.radius,
    required this.pop,
    this.fx,
    this.fxShare = 0,
  });
  final double u;
  final BadgeDef badge;
  final double radius;
  final double pop;

  /// Progress share the celebration starts from.
  final double fxShare;

  /// 0…1 while this tile's badge is being earned.
  final double? fx;

  @override
  Widget build(BuildContext context) {
    final ck = _BadgePal.of(context);
    final fxv = fx;
    final earned = isEarned(badge);
    final medalH = u * 16.4;
    final k = fxv == null ? null : _Unlock(fxv, fxShare);
    final checkK = k == null
        ? (earned ? 1.0 : 0.0)
        : Curves.easeOutBack.transform(((fxv! - 0.7) / 0.2).clamp(0.0, 1.0));
    return Transform.scale(
      scale: lerpDouble(0.85, 1, pop.clamp(0.0, 1.0))!,
      child: DecoratedBox(
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(radius),
          // `?earnedTint=1` (owner comparing): earned tiles pale green with a
          // green rim, as the 27 light redesign (13 light «done» colours).
          color: ck.p.light && earned && reviewParam('earnedTint', '1') == '1'
              ? const Color(0xFFF3F9E7)
              : ck.badgeTileFill,
          border: Border.all(
            color: ck.p.light && earned && reviewParam('earnedTint', '1') == '1'
                ? const Color(0xFF86B85D)
                : ck.tileRim,
            width: math.max(1.0, u * 0.24),
          ),
        ),
        child: Stack(
          clipBehavior: Clip.none,
          children: [
            Positioned(
              left: 0,
              right: 0,
              top: u * 2.1,
              height: medalH,
              child: Center(
                child: earned && k == null
                    ? Image.asset(
                        medalAsset(badge),
                        height: medalH,
                        filterQuality: FilterQuality.medium,
                      )
                    : _BadgeMedal(
                        badge: badge,
                        height: medalH,
                        unlock: k ?? _Unlock.idle(shareOf(badge)),
                      ),
              ),
            ),
            Positioned(
              left: u * 0.8,
              right: u * 0.8,
              top: u * 17.9,
              height: u * 5.2,
              child: Center(
                child: FittedBox(
                  fit: BoxFit.scaleDown,
                  child: Text(
                    badge.name,
                    maxLines: 1,
                    style: readex(u * 2.9, weight: 500, color: ck.leaderText)
                        .copyWith(
                          shadows: appPal(context).light
                              ? null
                              : titleShadows(u),
                        ),
                  ),
                ),
              ),
            ),
            // Check ring, top right (reference): 5.2u, centre 4.1u / 3.6u from
            // the corner.
            Positioned(
              right: u * 1.5,
              top: u * 1.0,
              width: u * 5.2,
              height: u * 5.2,
              child: Transform.scale(
                scale: checkK,
                child: Opacity(
                  opacity: checkK.clamp(0.0, 1.0),
                  child: CustomPaint(
                    painter: _CheckRingPainter(k: _BadgePal.of(context), u: u),
                  ),
                ),
              ),
            ),
            if (fxv != null && fxv > 0.5 && fxv < 1)
              Positioned.fill(
                child: IgnorePointer(
                  child: CustomPaint(
                    painter: _BurstPainter(
                      k: _BadgePal.of(context),
                      u: u,
                      t: ((fxv - 0.5) / 0.5).clamp(0.0, 1.0),
                      centre: Offset(0, u * 2.1 + medalH * 0.45),
                    ),
                  ),
                ),
              ),
          ],
        ),
      ),
    );
  }
}

/// Timeline of an unearned medal (owner, 2026-11-27). Progress: the brown
/// medal (no green in the middle) is filled from the bottom by the green one,
/// in proportion to the progress, the padlock on top. At 100% (celebration,
/// t 0…1): the fill completes (0–0.3), the closed padlock shakes (0.3–0.5),
/// opens and flies off (0.5–0.75).
class _Unlock {
  _Unlock(double t, double share0)
    : fill = lerpDouble(
        share0,
        1,
        Curves.easeOut.transform((t / 0.3).clamp(0.0, 1.0)),
      )!,
      shake = ((t - 0.3) / 0.2).clamp(0.0, 1.0),
      fly = Curves.easeIn.transform(((t - 0.5) / 0.25).clamp(0.0, 1.0)),
      opened = t >= 0.5;

  /// A badge in progress: only the fill.
  _Unlock.idle(double share) : fill = share, shake = 0, fly = 0, opened = false;

  final double fill;
  final double shake;
  final double fly;

  /// The open padlock replaces the closed one (at the click, t 0.5).
  final bool opened;
}

/// The unearned medal: brown medal, green one rising over it (same box, so
/// they line up), padlock on top (where it is on the owner's locked medal:
/// rect measured by tools/assets/badge_assets.py; the open padlock has the
/// same box, the body stays still).
class _BadgeMedal extends StatelessWidget {
  const _BadgeMedal({
    required this.badge,
    required this.height,
    required this.unlock,
  });
  final BadgeDef badge;
  final double height;
  final _Unlock unlock;

  // Padlock (union box of closed and open) on the medal, as fractions.
  static const _padLeft = 0.3660, _padTop = 0.2633;
  static const _padW = 0.2610, _padH = 0.3153;

  @override
  Widget build(BuildContext context) {
    final w = height * 487 / 512;
    final f = unlock.fill.clamp(0.0, 1.0);
    Widget img(String a, {BoxFit fit = BoxFit.fill}) => Image.asset(
      a,
      width: w,
      height: height,
      fit: fit,
      filterQuality: FilterQuality.medium,
    );
    // Soft 6% edge on the fill line.
    final top = (1 - f).clamp(0.0, 1.0);
    final soft = (top + 0.06).clamp(0.0, 1.0);
    // Shake: three quick tilts, dying out; then it opens: lifts, grows, fades.
    final angle =
        math.sin(unlock.shake * math.pi * 6) * 0.16 * (1 - unlock.shake);
    final fly = unlock.fly;
    final padW = w * _padW;
    final padH = height * _padH;
    return SizedBox(
      width: w,
      height: height,
      child: Stack(
        clipBehavior: Clip.none,
        children: [
          // Locked look (owner: «un po' scuro come era prima»): the part not
          // yet filled is dimmed and desaturated, the fill is in full colour.
          ColorFiltered(
            colorFilter: const ColorFilter.matrix(<double>[
              // saturation 0.35, brightness 0.6
              0.327, 0.230, 0.043, 0, 0,
              0.117, 0.440, 0.043, 0, 0,
              0.117, 0.230, 0.253, 0, 0,
              0, 0, 0, 1, 0,
            ]),
            child: img(medalStart(badge)),
          ),
          if (f > 0)
            ShaderMask(
              blendMode: BlendMode.dstIn,
              shaderCallback: (r) => LinearGradient(
                begin: Alignment.topCenter,
                end: Alignment.bottomCenter,
                colors: [
                  Color(0x00FFFFFF),
                  Color(0x00FFFFFF),
                  Color(0xFFFFFFFF),
                  Color(0xFFFFFFFF),
                ],
                stops: [0, top, soft, 1],
              ).createShader(r),
              child: img(medalAsset(badge)),
            ),
          if (fly < 1)
            Positioned(
              left: w * _padLeft,
              top: height * _padTop,
              width: padW,
              height: padH,
              child: Opacity(
                opacity: 1 - fly,
                child: Transform.translate(
                  offset: Offset(0, -height * 0.14 * fly),
                  child: Transform.rotate(
                    angle: unlock.opened ? -0.35 * fly : angle,
                    child: Transform.scale(
                      scale:
                          1 +
                          0.3 * fly +
                          0.05 * math.sin(unlock.shake * math.pi),
                      child: Image.asset(
                        unlock.opened ? kitPadlockOpen : kitPadlock,
                        fit: BoxFit.fill,
                      ),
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

/// Thin gold ring with a check, as the reference (dark inside, light check).
class _CheckRingPainter extends CustomPainter {
  /// Colours of the theme (LIGHT-THEME.md).
  final _BadgePal k;

  _CheckRingPainter({this.k = const _BadgePal(AppPal(0)), required this.u});
  final double u;

  @override
  void paint(Canvas canvas, Size size) {
    final c = size.center(Offset.zero);
    final r = size.width / 2;
    canvas.drawCircle(
      c,
      r - u * 0.14,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = u * 0.28
        ..color = Color.lerp(
          RateelColors.leaderRing,
          RateelLight.doneInk,
          k.p.t,
        )!,
    );
    final p = Path()
      ..moveTo(c.dx - u * 1.55, c.dy + u * 0.05)
      ..lineTo(c.dx - u * 0.45, c.dy + u * 1.15)
      ..lineTo(c.dx + u * 1.6, c.dy - u * 1.1);
    canvas.drawPath(
      p,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = u * 0.42
        ..strokeCap = StrokeCap.round
        ..strokeJoin = StrokeJoin.round
        ..color = Color.lerp(k.leaderRimCore, RateelLight.doneInk, k.p.t)!,
    );
  }

  @override
  bool shouldRepaint(_CheckRingPainter old) => old.u != u;
}

/// One expanding gold ring and eight sparks that fly out and fade (t 0…1).
/// [centre].dx is ignored: the burst is centred horizontally in the tile.
class _BurstPainter extends CustomPainter {
  /// Colours of the theme (LIGHT-THEME.md).
  final _BadgePal k;

  _BurstPainter({
    this.k = const _BadgePal(AppPal(0)),
    required this.u,
    required this.t,
    required this.centre,
  });
  final double u;
  final double t;
  final Offset centre;

  @override
  void paint(Canvas canvas, Size size) {
    final c = Offset(size.width / 2, centre.dy);
    final e = Curves.easeOutCubic.transform(t);
    final fade = (1 - t).clamp(0.0, 1.0);
    canvas.drawCircle(
      c,
      u * (5 + 11 * e),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = u * (1.0 - 0.7 * t)
        ..color = RateelColors.goldHighlight.withValues(alpha: 0.85 * fade),
    );
    for (var i = 0; i < 8; i++) {
      final a = i * math.pi / 4 + 0.3;
      final d = u * (7 + 9 * e);
      final p = c + Offset(math.cos(a), math.sin(a)) * d;
      final s = u * (0.8 - 0.5 * t);
      canvas.drawPath(
        Path()
          ..moveTo(p.dx, p.dy - s * 1.6)
          ..lineTo(p.dx + s, p.dy)
          ..lineTo(p.dx, p.dy + s * 1.6)
          ..lineTo(p.dx - s, p.dy)
          ..close(),
        Paint()..color = k.leaderRimCore.withValues(alpha: fade),
      );
    }
  }

  @override
  bool shouldRepaint(_BurstPainter old) => old.t != t || old.u != u;
}

/// Soft gold halo outside the selected tile and an olive-gold glow just inside
/// the rim (reference: #3F561C at the rim, fading to the tile fill by ≈ 2.5u).
/// Clipped, so the tile's own fill is never covered.
class _SelectionGlowPainter extends CustomPainter {
  /// Colours of the theme (LIGHT-THEME.md).
  final _BadgePal k;

  _SelectionGlowPainter({
    this.k = const _BadgePal(AppPal(0)),
    required this.u,
    required this.radius,
    this.halo,
    this.inner,
    this.haloScale = 1,
  });
  final double u;
  final double radius;

  /// Light theme: halo outside the rim and glow inside (null = the gold).
  final Color? halo;
  final Color? inner;

  /// Light theme: strength of the halo and inner glow (owner r11: softer).
  final double haloScale;

  @override
  void paint(Canvas canvas, Size size) {
    final haloC = halo ?? RateelColors.gold;
    final rr = RRect.fromRectAndRadius(
      Offset.zero & size,
      Radius.circular(radius),
    );
    canvas.save();
    canvas.clipPath(
      Path()
        ..fillType = PathFillType.evenOdd
        ..addRect((Offset.zero & size).inflate(u * 6))
        ..addRRect(rr),
    );
    canvas.drawRRect(
      rr,
      Paint()
        ..color = haloC.withValues(
          alpha: halo == null ? 0.34 : 0.45 * haloScale,
        )
        ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 1.0),
    );
    canvas.drawRRect(
      rr.inflate(u * 0.6),
      Paint()
        ..color = haloC.withValues(
          alpha: halo == null ? 0.14 : 0.22 * haloScale,
        )
        ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 2.2),
    );
    canvas.restore();
    canvas.save();
    canvas.clipRRect(rr);
    canvas.drawRRect(
      rr.deflate(u * 0.3),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = u * 1.6
        ..color = (inner ?? k.badgeTileGlow).withValues(
          alpha: 0.85 * (inner == null ? 1 : haloScale),
        )
        ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 1.2),
    );
    canvas.restore();
  }

  @override
  bool shouldRepaint(_SelectionGlowPainter old) =>
      old.u != u ||
      old.radius != radius ||
      old.halo != halo ||
      old.haloScale != haloScale;
}

/// Gold rim and glow of the selected tile (reference: ≈ 4 px bright rim, soft
/// halo). Drawn above the tiles, one instance that glides.
class _SelectionRim extends StatelessWidget {
  const _SelectionRim({required this.u, required this.radius});
  final double u;
  final double radius;

  @override
  Widget build(BuildContext context) {
    // Light theme (owner r10, BACKLOG «Selector colour in the light theme»):
    // the pale gold rim faded on cream, so the selected tile gets a warm
    // copper rim with an amber halo. Owner r11: «troppo forte… meno spesso» →
    // default `soft` (thin, lighter copper, faint halo); `?selRim=thin` thin
    // with the r11 colours, `strong` the r11 rim, `gold` the old gold rim.
    final mode = reviewParam('selRim', 'soft');
    if (appPal(context).light && mode != 'gold') {
      final strong = mode == 'strong';
      final soft = mode == 'soft';
      return CustomPaint(
        painter: _SelectionGlowPainter(
          k: _BadgePal.of(context),
          u: u,
          radius: radius,
          halo: RateelLight.selHalo,
          inner: RateelLight.selInner,
          haloScale: strong ? 1 : (soft ? 0.5 : 0.7),
        ),
        foregroundPainter: _LightSelectionRimPainter(
          u: u,
          radius: radius,
          width: strong ? 0.5 : 0.3,
          colors: soft
              ? const [
                  RateelLight.selSoftEdge,
                  RateelLight.selSoftCore,
                  RateelLight.selRimLight,
                ]
              : const [
                  RateelLight.selRimEdge,
                  RateelLight.selRimCore,
                  RateelLight.selRimLight,
                ],
        ),
      );
    }
    return CustomPaint(
      painter: _SelectionGlowPainter(
        k: _BadgePal.of(context),
        u: u,
        radius: radius,
      ),
      foregroundPainter: GoldRimPainter(
        k: LeaderPal.of(context),
        u: u,
        radius: radius,
        bright: true,
      ),
    );
  }
}

/// Copper rim of the selected tile in the light theme: dark brown edge, warm
/// copper core and a thin amber light, the same three strokes as the gold rim.
class _LightSelectionRimPainter extends CustomPainter {
  _LightSelectionRimPainter({
    required this.u,
    required this.radius,
    required this.width,
    required this.colors,
  });
  final double u;
  final double radius;

  /// Rim width in u (r11: 0.5; soft / thin: 0.3).
  final double width;

  /// Edge, core and light strokes.
  final List<Color> colors;

  @override
  void paint(Canvas canvas, Size size) {
    final w = u * width;
    final r1 = RRect.fromRectAndRadius(
      (Offset.zero & size).deflate(w / 2),
      Radius.circular(radius - w / 2),
    );
    Paint stroke(double width, Color c) => Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = width
      ..color = c;
    canvas.drawRRect(r1, stroke(w, colors[0]));
    canvas.drawRRect(r1, stroke(w * 0.62, colors[1]));
    canvas.drawRRect(r1, stroke(w * 0.22, colors[2]));
  }

  @override
  bool shouldRepaint(_LightSelectionRimPainter old) =>
      old.u != u || old.radius != radius || old.width != width;
}

// ------------------------------------------------------------ left panel

/// Arch-topped panel of the reference: gold rim all around, the top edge
/// rises in a pointed ogee at the centre, and a faint second arch runs inside.
class ArchPanelPainter extends CustomPainter {
  ArchPanelPainter({
    required this.u,
    this.pal = const AppPal(0),
    this.radiusU = 5.3,
    this.archHalfU = 6.6,
    this.archRiseU = 3.5,
    this.innerArch = true,
    this.dome = false,
    this.onion = false,
    this.fill,
    this.rim,
    this.glowAlpha = 0.15,
    this.shadowAlpha = 0.4,
  });

  /// Theme of the default colours (LIGHT-THEME.md); 13 passes its own
  /// [fill] / [rim] in light.
  final AppPal pal;
  _BadgePal get _k => _BadgePal(pal);
  final double u;

  /// Screen 13 redesign: ogee with a flared base and a pointed top.
  final bool onion;

  /// Optional colours (screen 13 light theme): fill top / mid / bottom and the
  /// three rim strokes (edge, core, light). Null = the 27 / 11 tokens.
  final List<Color>? fill;
  final List<Color>? rim;
  final double glowAlpha;
  final double shadowAlpha;

  /// Corner radius, half width and rise of the apex, in u (screen 13 reuses
  /// the painter with a wide, low arch for its header).
  final double radiusU;
  final double archHalfU;
  final double archRiseU;
  final bool innerArch;

  /// Rounded mihrab dome instead of the pointed ogee (screen 13 header).
  final bool dome;

  Path _outline(Size size) {
    final r = u * radiusU;
    final cx = size.width / 2;
    final a = u * archHalfU; // half width of the arch at the rim
    final h = u * archRiseU; // rise of the apex above the rim
    final top = Path()
      ..moveTo(r, 0)
      ..lineTo(cx - a, 0);
    if (onion) {
      top
        ..cubicTo(
          cx - a * 0.9,
          0,
          cx - a * 0.86,
          -h * 0.34,
          cx - a * 0.74,
          -h * 0.5,
        )
        ..cubicTo(cx - a * 0.58, -h * 0.72, cx - a * 0.16, -h * 0.74, cx, -h)
        ..cubicTo(
          cx + a * 0.16,
          -h * 0.74,
          cx + a * 0.58,
          -h * 0.72,
          cx + a * 0.74,
          -h * 0.5,
        )
        ..cubicTo(cx + a * 0.86, -h * 0.34, cx + a * 0.9, 0, cx + a, 0);
      return _rest(top, size, r);
    }
    return _rest(
      top
        ..cubicTo(
          cx - a * (dome ? 0.98 : 0.5),
          dome ? -h * 0.75 : 0,
          cx - a * (dome ? 0.55 : 0.22),
          -h * (dome ? 1.0 : 0.5),
          cx,
          -h,
        )
        ..cubicTo(
          cx + a * (dome ? 0.55 : 0.22),
          -h * (dome ? 1.0 : 0.5),
          cx + a * (dome ? 0.98 : 0.5),
          dome ? -h * 0.75 : 0,
          cx + a,
          0,
        ),
      size,
      r,
    );
  }

  Path _rest(Path p, Size size, double r) {
    return p
      ..lineTo(size.width - r, 0)
      ..arcToPoint(Offset(size.width, r), radius: Radius.circular(r))
      ..lineTo(size.width, size.height - r)
      ..arcToPoint(
        Offset(size.width - r, size.height),
        radius: Radius.circular(r),
      )
      ..lineTo(r, size.height)
      ..arcToPoint(Offset(0, size.height - r), radius: Radius.circular(r))
      ..lineTo(0, r)
      ..arcToPoint(Offset(r, 0), radius: Radius.circular(r))
      ..close();
  }

  @override
  void paint(Canvas canvas, Size size) {
    final path = _outline(size);
    // Glow and shadow as the screen-11 panel.
    canvas.drawPath(
      path,
      Paint()
        ..color = RateelColors.gold.withValues(alpha: glowAlpha)
        ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 1.0),
    );
    canvas.drawPath(
      path.shift(Offset(0, u * 0.6)),
      Paint()
        ..color = Color.lerp(
          Colors.black.withValues(alpha: shadowAlpha),
          RateelLight.railShade.withValues(alpha: 0.14),
          _k.p.t,
        )!
        ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 1.1),
    );
    final bounds = Rect.fromLTWH(
      0,
      -u * archRiseU,
      size.width,
      size.height + u * archRiseU,
    );
    canvas.drawPath(
      path,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors:
              fill ?? [_k.badgePanelTop, _k.badgePanelMid, _k.badgePanelBottom],
          stops: const [0, 0.5, 1],
        ).createShader(bounds),
    );
    // Screen 13 (owner review 5): dark shading inside the onion arch, deepest
    // along its rim (`redesign-b` dark). Not on 27.
    if (onion && fill == null) {
      canvas.save();
      canvas.clipPath(path);
      canvas.drawPath(
        path,
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = u * 3.2
          ..color = Colors.black.withValues(alpha: 0.38)
          ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 1.6),
      );
      canvas.restore();
    }
    // Faint inner arch (the mihrab line of the reference).
    final cx = size.width / 2;
    final inner = Path()
      ..moveTo(u * 0.9, u * 17.5)
      ..cubicTo(u * 1.6, u * 12.5, u * 6.5, u * 8.3, u * 13, u * 7.4)
      ..cubicTo(u * 19, u * 6.6, u * 24, u * 2.6, cx, -u * 2.6)
      ..cubicTo(
        size.width - u * 24,
        u * 2.6,
        size.width - u * 19,
        u * 6.6,
        size.width - u * 13,
        u * 7.4,
      )
      ..cubicTo(
        size.width - u * 6.5,
        u * 8.3,
        size.width - u * 1.6,
        u * 12.5,
        size.width - u * 0.9,
        u * 17.5,
      );
    if (innerArch) {
      canvas.drawPath(
        inner,
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = math.max(1.0, u * 0.14)
          ..color = _k.badgeArchLine.withValues(alpha: 0.28),
      );
    }
    // Gold rim: the three strokes of GoldRimPainter (K1) along the outline.
    final w = u * 0.45;
    Paint stroke(double width, Color c) => Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = width
      ..strokeJoin = StrokeJoin.round
      ..color = c;
    final rc = rim ?? [_k.leaderRimEdge, _k.leaderRimCore, _k.leaderRimLight];
    canvas.drawPath(path, stroke(w, rc[0]));
    canvas.drawPath(path, stroke(w * 0.62, rc[1]));
    canvas.drawPath(path, stroke(w * 0.25, rc[2]));
  }

  @override
  bool shouldRepaint(ArchPanelPainter old) =>
      old.u != u ||
      old.radiusU != radiusU ||
      old.archHalfU != archHalfU ||
      old.archRiseU != archRiseU ||
      old.innerArch != innerArch ||
      old.dome != dome ||
      old.onion != onion ||
      old.fill != fill ||
      old.rim != rim ||
      old.pal.t != pal.t;
}

class _Detail extends StatelessWidget {
  const _Detail({
    super.key,
    required this.u,
    required this.badge,
    required this.earned,
    this.fx,
    this.fxShare = 0,
  });
  final double u;
  final BadgeDef badge;
  final bool earned;

  /// The celebration of this badge (null otherwise) and its start share.
  final Animation<double>? fx;
  final double fxShare;

  @override
  Widget build(BuildContext context) {
    final ck = _BadgePal.of(context);
    final current = (badgeProgress[badge.id] ?? 0).clamp(0, badge.total);
    final share = current / badge.total;
    const inset = 4.6; // reference: bar and reward box 4.6u from the sides
    return Stack(
      clipBehavior: Clip.none,
      children: [
        // Medal: 25.4u high, its top 2.9u under the rim.
        Positioned(
          left: 0,
          right: 0,
          top: u * 2.9,
          height: u * 25.4,
          child: Center(
            child: fx != null
                ? AnimatedBuilder(
                    animation: fx!,
                    builder: (context, _) => _BadgeMedal(
                      badge: badge,
                      height: u * 25.4,
                      unlock: _Unlock(fx!.value, fxShare),
                    ),
                  )
                : earned
                ? Image.asset(
                    medalAsset(badge),
                    height: u * 25.4,
                    filterQuality: FilterQuality.medium,
                  )
                : TweenAnimationBuilder<double>(
                    tween: Tween(begin: 0, end: share),
                    duration: const Duration(milliseconds: 750),
                    curve: Curves.easeOutCubic,
                    builder: (context, v, _) => _BadgeMedal(
                      badge: badge,
                      height: u * 25.4,
                      unlock: _Unlock.idle(v),
                    ),
                  ),
          ),
        ),
        Positioned(
          left: u * 2,
          right: u * 2,
          top: u * 28.8,
          height: u * 6.0,
          child: Center(
            child: FittedBox(
              fit: BoxFit.scaleDown,
              child: Text(
                badge.name,
                maxLines: 1,
                style: readex(u * 5.2, weight: 600, color: ck.leaderText)
                    .copyWith(
                      shadows: appPal(context).light ? null : titleShadows(u),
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
            child: Text.rich(
              TextSpan(
                children: [
                  TextSpan(
                    text: '${badge.tier.label}\n',
                    style: readex(
                      u * 2.7,
                      weight: 600,
                      color: Color(
                        appPal(context).light
                            ? badge.tier.colourLight
                            : badge.tier.colour,
                      ),
                    ),
                  ),
                  TextSpan(text: badge.description),
                ],
              ),
              textAlign: TextAlign.center,
              style: readex(
                u * 3.0,
                weight: 380,
                color: ck.leaderText.withValues(alpha: 0.92),
              ).copyWith(height: 1.35),
            ),
          ),
        ),
        // «34 / 50» left, bar right (RTL: the bar fills from the right).
        Positioned(
          left: u * 4.9,
          top: u * 45.2,
          height: u * 3.5,
          child: Center(
            child: Directionality(
              textDirection: TextDirection.ltr,
              child: Text(
                '$current\u2009/\u2009${badge.total}',
                style: readex(u * 3.4, weight: 600, color: ck.leaderText),
              ),
            ),
          ),
        ),
        Positioned(
          right: u * inset,
          top: u * 45.2,
          width: u * 35.4,
          height: u * 3.5,
          child: BadgeProgressBar(u: u, share: share),
        ),
        Positioned(
          left: u * inset,
          right: u * inset,
          top: u * 52.3,
          height: u * 1.2,
          child: GoldDivider(u: u),
        ),
        Positioned(
          left: u * inset,
          right: u * inset,
          top: u * 56.0,
          height: u * 11.7,
          child: RewardBox(u: u, reward: badge.reward),
        ),
      ],
    );
  }
}

class BadgeProgressBar extends StatelessWidget {
  const BadgeProgressBar({
    super.key,
    required this.u,
    required this.share,
    this.track,
    this.rim,
  });
  final double u;
  final double share;

  /// Optional colours (screen 13 light theme); null = the 27 tokens.
  final Color? track;
  final Color? rim;

  @override
  Widget build(BuildContext context) {
    final ck = _BadgePal.of(context);
    final rimW = math.max(1.0, u * 0.14);
    return DecoratedBox(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(u * 1.75),
        color: track ?? ck.badgeBarTrack,
        border: Border.all(
          color: rim ?? ck.badgeBarRim.withValues(alpha: 0.7),
          width: rimW,
        ),
      ),
      child: Padding(
        padding: EdgeInsets.all(u * 0.32),
        child: LayoutBuilder(
          builder: (context, box) => Align(
            alignment: Alignment.centerRight,
            child: TweenAnimationBuilder<double>(
              tween: Tween(begin: 0, end: share),
              duration: const Duration(milliseconds: 750),
              curve: Curves.easeOutCubic,
              builder: (context, v, _) => Container(
                width: box.maxWidth * v,
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(u * 1.4),
                  gradient: LinearGradient(
                    begin: Alignment.topCenter,
                    end: Alignment.bottomCenter,
                    colors: appPal(context).light
                        ? const [Color(0xFFFFDF46), Color(0xFFF7C21E)]
                        : const [
                            RateelColors.setGoldTop,
                            RateelColors.setGoldBottom,
                          ],
                  ),
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}

class GoldDivider extends StatelessWidget {
  const GoldDivider({super.key, required this.u});
  final double u;

  @override
  Widget build(BuildContext context) {
    final ck = _BadgePal.of(context);
    final t = math.max(1.0, u * 0.16);
    Widget line(bool toRight) => Expanded(
      child: Container(
        height: t,
        decoration: BoxDecoration(
          gradient: LinearGradient(
            begin: toRight ? Alignment.centerLeft : Alignment.centerRight,
            end: toRight ? Alignment.centerRight : Alignment.centerLeft,
            colors: [ck.dividerEndClear, ck.dividerMid],
          ),
        ),
      ),
    );
    return Directionality(
      textDirection: TextDirection.ltr,
      child: Row(
        children: [
          line(true),
          SizedBox(width: u * 0.7),
          Transform.rotate(
            angle: math.pi / 4,
            child: Container(
              width: u * 1.05,
              height: u * 1.05,
              decoration: BoxDecoration(
                border: Border.all(color: ck.dividerPeak, width: t),
              ),
            ),
          ),
          SizedBox(width: u * 0.7),
          line(false),
        ],
      ),
    );
  }
}

class RewardBox extends StatelessWidget {
  const RewardBox({
    super.key,
    required this.u,
    required this.reward,
    this.label = 'المكافأة',
    this.fill,
    this.rim,
    this.ink,
  });
  final double u;
  final String reward;
  final String label;

  /// Optional colours (screen 13 light theme); null = the 27 tokens.
  final List<Color>? fill;
  final Color? rim;
  final Color? ink;

  @override
  Widget build(BuildContext context) {
    final ck = _BadgePal.of(context);
    return DecoratedBox(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(u * 3.3),
        gradient: LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: fill ?? [ck.badgeRewardTop, ck.badgeRewardBottom],
        ),
        border: Border.all(
          color: rim ?? ck.badgeRewardRim.withValues(alpha: 0.75),
          width: math.max(1.0, u * 0.16),
        ),
      ),
      child: Stack(
        children: [
          Positioned(
            left: 0,
            right: 0,
            top: u * 1.0,
            height: u * 3.4,
            child: Center(
              child: Text(
                label,
                style: readex(
                  u * 2.9,
                  weight: 520,
                  color: ink ?? ck.leaderText,
                ),
              ),
            ),
          ),
          Positioned(
            left: 0,
            right: 0,
            top: u * 4.6,
            height: u * 6,
            child: Center(
              child: Directionality(
                textDirection: TextDirection.ltr,
                child: Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Image.asset(coinAssets[0], height: u * 5.6),
                    SizedBox(width: u * 1.0),
                    Text(
                      reward,
                      style:
                          readex(
                            u * 4.2,
                            weight: 700,
                            color: ink ?? ck.leaderText,
                          ).copyWith(
                            shadows: ink == null && !appPal(context).light
                                ? titleShadows(u)
                                : null,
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

/// Colours of this screen in the two themes (LIGHT-THEME.md).
class _BadgePal {
  const _BadgePal(this.p);

  factory _BadgePal.of(BuildContext context) => _BadgePal(appPal(context));

  final AppPal p;

  Color get leaderText => p.c(RateelColors.leaderText, RateelLight.ink);
  Color get leaderRimCore => p.c(
    RateelColors.leaderRimCore,
    RateelLight.tanRims ? RateelLight.cardRim : RateelLight.rimGoldCore,
  );
  Color get leaderRimLight => p.c(
    RateelColors.leaderRimLight,
    RateelLight.tanRims ? RateelLight.cardRim : RateelLight.rimGoldLight,
  );
  Color get leaderRimEdge => p.c(
    RateelColors.leaderRimEdge,
    RateelLight.tanRims ? RateelLight.cardRim : RateelLight.rimGoldEdge,
  );
  Color get leaderBg => p.c(RateelColors.leaderBg, RateelLight.railPanel);
  Color get leaderBgCentre =>
      p.c(RateelColors.leaderBgCentre, RateelLight.bgEdge);
  Color get dividerPeak => p.c(RateelColors.dividerPeak, RateelLight.title);
  Color get dividerMid => p.c(RateelColors.dividerMid, RateelLight.copper);
  Color get dividerEndClear =>
      p.c(RateelColors.dividerEndClear, const Color(0x00C99561));
  Color get tileRim => p.c(RateelColors.tileRim, RateelLight.cardRim);
  Color get rowRim => p.c(RateelColors.rowRim, RateelLight.cardRim);
  Color get badgeTileGlow =>
      p.c(RateelColors.badgeTileGlow, RateelLight.railActiveEdge);
  Color get badgeTileFill =>
      p.c(RateelColors.badgeTileFill, const Color(0xFFFFF8EF));
  Color get badgeRewardTop =>
      p.c(RateelColors.badgeRewardTop, RateelLight.cardTop);
  Color get badgeRewardBottom =>
      p.c(RateelColors.badgeRewardBottom, RateelLight.cardBottom);
  Color get badgeRewardRim =>
      p.c(RateelColors.badgeRewardRim, RateelLight.cardRim);
  Color get badgePanelTop =>
      p.c(RateelColors.badgePanelTop, const Color(0xFFFFFBF5));
  Color get badgePanelMid =>
      p.c(RateelColors.badgePanelMid, const Color(0xFFFEF7EE));
  Color get badgePanelBottom =>
      p.c(RateelColors.badgePanelBottom, const Color(0xFFFDF3E6));
  Color get badgeBarTrack =>
      p.c(RateelColors.badgeBarTrack, const Color(0xFFFEF5E6));
  Color get badgeBarRim => p.c(RateelColors.badgeBarRim, RateelLight.cardRim);
  Color get badgeArchLine =>
      p.c(RateelColors.badgeArchLine, RateelLight.copper);
}
