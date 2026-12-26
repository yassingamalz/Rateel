import 'dart:math' as math;
import 'dart:ui' show PointerDeviceKind, lerpDouble;

import 'package:flutter_svg/flutter_svg.dart';
import 'package:material_ui/material_ui.dart';

import '../challenges/daily_challenges_screen.dart';
import '../core/haptics.dart';
import '../core/progress_store.dart';
import '../core/screen_decor.dart';
import '../theme/rateel_theme.dart';
import '../units/unit_data.dart';
import '../units/units_screen.dart';
import 'course_card.dart';
import 'course_data.dart';
import 'course_map.dart';
import '../core/review.dart';

/// Screen 03, the map of the courses (docs/flutter/screens/03-courses.md):
/// two paths that part after the basics and meet again (owner, 2026-12-26,
/// after Simply Piano, in the app's own style), the three levels along the
/// way. Sizes in u = 1% of the screen height, geometry in [CourseMap].
class CoursesScreen extends StatefulWidget {
  const CoursesScreen({super.key});

  @override
  State<CoursesScreen> createState() => _CoursesScreenState();
}

class _CoursesScreenState extends State<CoursesScreen>
    with TickerProviderStateMixin {
  /// Entry choreography: header settles, cards slide in one after the other,
  /// the path line draws itself, the progress bar fills.
  late final AnimationController _entry = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 1500),
  )..forward();

  /// Shake of a locked card's lock (index in [_shaking]).
  late final AnimationController _shake = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 420),
  );
  int _shaking = -1;

  late final AnimationController _toast = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 260),
  );
  String _toastText = '';

  // Course completion (owner, 2026-11-20): when the last lesson of a course
  // ends, the lesson, unit and course screens close by themselves and land
  // here. The line between two courses has a node in the middle: the first
  // half lights up when the course reaches 50%, the second half when it is
  // completed and the light reaches the next course, whose lock pops; the
  // path glides to it. Haptics mark every step (core/haptics.dart).
  late final AnimationController _fill = AnimationController(vsync: this)
    ..addListener(_fillTicks);
  late final AnimationController _half = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 500),
  );
  late final AnimationController _flow = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 800),
  )..addListener(_flowTicks);
  late final AnimationController _unlock = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 650),
  );

  List<double> get _progress => coursesProgress.bars;
  int? _completing;
  double _fillFrom = 0;
  double _fillTo = 0;
  int _lastTick = 0;

  final _scroll = ScrollController();
  bool _placed = false;
  double _u = 0;
  double _viewW = 0;

  /// Part of the map on screen, in steps of 20u: only the cards near it are
  /// built, and a swipe inside a step rebuilds nothing.
  int _step = 0;

  @override
  void initState() {
    super.initState();
    _scroll.addListener(_onScroll);
    courseCompleted.addListener(_onCourseCompleted);
    // A completion that arrived before this screen was built.
    WidgetsBinding.instance.addPostFrameCallback((_) => _onCourseCompleted());
  }

  @override
  void dispose() {
    courseCompleted.removeListener(_onCourseCompleted);
    _entry.dispose();
    _shake.dispose();
    _toast.dispose();
    _fill.dispose();
    _half.dispose();
    _flow.dispose();
    _unlock.dispose();
    _scroll.dispose();
    super.dispose();
  }

  void _onScroll() {
    if (_u == 0) return;
    final step = (_scroll.offset / _u / 20).floor();
    if (step != _step) setState(() => _step = step);
  }

  /// Scroll offset that shows course [i]: its card with the way before it.
  /// At the fork both ways stay in sight, from the node on.
  double _offsetOf(int i) => _offsetAt(
    i == 0
        ? 0
        : i == courseAt(15) || i == courseAt(1)
        ? CourseMap.fork - 4
        : CourseMap.xOf(i) - CourseMap.cardW / 2 - 32,
  );

  double _offsetAt(double x) {
    final most = math.max(0.0, CourseMap.width * _u - _viewW);
    return (x * _u).clamp(0.0, most);
  }

  Future<void> _glideTo(double offset, int ms) async {
    if (!_scroll.hasClients || (offset - _scroll.offset).abs() < 1) return;
    await _scroll.animateTo(
      offset,
      duration: Duration(milliseconds: ms),
      curve: Curves.easeInOutCubic,
    );
  }

  void _onCourseCompleted() {
    final i = courseCompleted.value;
    // A completion that arrives during a running sequence waits for it.
    if (i == null || !mounted || _completing != null) return;
    courseCompleted.value = null;
    _complete(i).then((_) {
      if (mounted) _onCourseCompleted();
    });
  }

  /// One tick every 10% while the bar fills.
  void _fillTicks() {
    final p = lerpDouble(_fillFrom, _fillTo, _fill.value)!;
    final step = (p * 10).floor();
    if (step != _lastTick) {
      _lastTick = step;
      Haptics.tick();
    }
  }

  /// Ticks as the light passes a third and two thirds of the second half.
  void _flowTicks() {
    final step = (_flow.value * 3).floor();
    if (step != _lastTick && step < 3) {
      _lastTick = step;
      if (step > 0) Haptics.tick();
    }
  }

  /// Fills course [i]'s bar from its stored progress to [to].
  Future<void> _fillBar(int i, double to) async {
    final from = _progress[i];
    if (to <= from) return;
    setState(() {
      _fillFrom = from;
      _fillTo = to;
      _lastTick = (from * 10).floor();
    });
    _fill.duration = Duration(milliseconds: (1400 * (to - from)).round());
    await _fill.forward(from: 0);
    _progress[i] = to;
    ProgressStore.save();
  }

  /// Completion sequence for course [i]: bar to 50%, first half of the way
  /// lights up; bar to 100%; the light runs to the next course, its lock
  /// pops, the map glides to it.
  Future<void> _complete(int i) async {
    if (i < 0 || i >= courses.length || coursesProgress.isDone(i)) return;
    setState(() => _completing = i);
    if (_entry.isAnimating) await _entry.forward();
    await _glideTo(_offsetOf(i), 500);
    if (_progress[i] < 0.5) {
      await _fillBar(i, 0.5);
      Haptics.milestone();
      await _half.forward(from: 0);
    }
    await _fillBar(i, 1);
    if (!mounted) return;
    Haptics.milestone();
    // What this course opens (the short path opens beside the complete one).
    final before = {
      for (var c = 0; c < courses.length; c++)
        if (coursesProgress.isOpen(c)) c,
    };
    coursesProgress.complete(i);
    ProgressStore.save();
    final opened = {
      for (var c = 0; c < courses.length; c++)
        if (coursesProgress.isOpen(c) && !before.contains(c)) c,
    };
    final all = [
      for (var c = 0; c < courses.length; c++)
        if (courses[c].lane != CourseLane.short && !coursesProgress.isDone(c))
          c,
    ].isEmpty;
    setState(() => _opening = opened);
    await Future<void>.delayed(const Duration(milliseconds: 150));
    _lastTick = 0;
    await _flow.forward(from: 0);
    if (opened.isNotEmpty) {
      Haptics.unlock();
      await _unlock.forward(from: 0);
    }
    if (!mounted) return;
    setState(() {
      _completing = null;
      _opening = const {};
    });
    _fill.value = 0;
    _half.value = 0;
    _flow.value = 0;
    _unlock.value = 0;
    if (all) {
      Haptics.success();
      _showToast('أتممت جميع المسارات');
      return;
    }
    final back = i == lastTajweedCourse && coursesProgress.skipped.isNotEmpty;
    final next = coursesProgress.current;
    await _glideTo(_offsetOf(next), back ? 1600 : 750);
    Haptics.success();
    if (back) _showToast('أتممت الأحكام! بقيت دروس تخطيتها، ابدأ من هنا');
  }

  /// Courses opened by the running completion.
  Set<int> _opening = const {};

  /// Back from the units screen: the course bar catches up with its units
  /// (shared progress, owner 2026-11-22), with the same light and haptics as
  /// the completion (first half of the way at 50%). 100% is played by the
  /// course completion itself.
  Future<void> _syncProgress(int i) async {
    if (!mounted || _completing != null || coursesProgress.isDone(i)) return;
    final target = math.min(courseProgressFromUnits(i), 0.999);
    if (target <= _progress[i] + 0.001) return;
    setState(() => _completing = i);
    await Future<void>.delayed(const Duration(milliseconds: 350));
    if (_progress[i] < 0.5 && target >= 0.5) {
      await _fillBar(i, 0.5);
      Haptics.milestone();
      await _half.forward(from: 0);
    }
    await _fillBar(i, target);
    if (!mounted) return;
    setState(() => _completing = null);
    _fill.value = 0;
    _half.value = 0;
  }

  Future<void> _showToast(String text) async {
    setState(() => _toastText = text);
    await _toast.forward();
    await Future<void>.delayed(const Duration(milliseconds: 1800));
    if (mounted && _toastText == text) await _toast.reverse();
  }

  /// Why course [i] is still closed.
  String _lockedText(int i) {
    if (courses[i].lane == CourseLane.short && !shortPathReady()) {
      return 'المسار المختصر قريبًا، حين تكتمل دروسه المصورة';
    }
    if (i == meetingCourse) return 'أكمل أحد المسارين أولًا لفتح هذه الدورة';
    final skipped = coursesProgress.skipped;
    if (i > lastTajweedCourse &&
        coursesProgress.isDone(lastTajweedCourse) &&
        skipped.isNotEmpty) {
      return 'أكمل أولًا الدروس التي تخطيتها: «${courses[skipped.first].title}»';
    }
    final before = courses[i].lane == CourseLane.short ? 0 : i - 1;
    return 'أكمل «${courses[before].title}» أولًا لفتح هذه الدورة';
  }

  void _tapCourse(int i) {
    if (_completing != null) return;
    if (!coursesProgress.isOpen(i)) {
      Haptics.denied();
      setState(() => _shaking = i);
      _shake.forward(from: 0);
      _showToast(_lockedText(i));
    } else {
      Haptics.tap();
      if (!coursesProgress.isDone(i)) {
        coursesProgress.last = courses[i].data;
        ProgressStore.save();
      }
      Navigator.of(context).push(unitsRoute(i)).then((_) => _syncProgress(i));
    }
  }

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, box) {
        final u = box.maxHeight / 100;
        if (u != _u || box.maxWidth != _viewW) {
          final at = _u == 0 || !_scroll.hasClients
              ? null
              : _scroll.offset / _u;
          _u = u;
          _viewW = box.maxWidth;
          final to = at == null
              ? _offsetOf(coursesProgress.current)
              : _offsetAt(at);
          _step = (to / u / 20).floor();
          WidgetsBinding.instance.addPostFrameCallback((_) {
            if (!mounted || !_scroll.hasClients) return;
            _scroll.jumpTo(to);
            if (!_placed) setState(() => _placed = true);
          });
        }
        return Stack(
          fit: StackFit.expand,
          clipBehavior: Clip.none,
          children: [
            const _Background(),
            _oasis(u, appPal(context).light),
            _corners(u),
            Positioned.fill(
              // The map starts at the right in any app language.
              child: Directionality(
                textDirection: TextDirection.rtl,
                child: Opacity(
                  opacity: _placed ? 1 : 0,
                  // Mouse drag too (web review captures, desktop).
                  child: ScrollConfiguration(
                    behavior: const _DragEverywhere(),
                    child: SingleChildScrollView(
                      controller: _scroll,
                      scrollDirection: Axis.horizontal,
                      physics: _completing != null
                          ? const NeverScrollableScrollPhysics()
                          : const BouncingScrollPhysics(),
                      child: SizedBox(
                        width: CourseMap.width * u,
                        height: box.maxHeight,
                        child: AnimatedBuilder(
                          animation: Listenable.merge([
                            _entry,
                            _shake,
                            _fill,
                            _half,
                            _flow,
                            _unlock,
                          ]),
                          builder: (context, _) => _map(u),
                        ),
                      ),
                    ),
                  ),
                ),
              ),
            ),
            _levels(u),
            // Streak chip → daily challenges (screen 12, owner Q1 = B).
            _streakChip(u),
            _toastLayer(u),
          ],
        );
      },
    );
  }

  bool _near(double from, double to) {
    final a = _step * 20.0 - 30;
    final b = a + _viewW / _u + 80;
    return to >= a && from <= b;
  }

  /// Light on the way from course [a] to course [b]: half at 50% of the
  /// course, whole when it is done; the way into the closed short path stays
  /// dim.
  double _lightOf(int a, int b) {
    if (courses[b].lane == CourseLane.short && !shortPathReady()) return 0;
    if (a == _completing) {
      if (coursesProgress.isDone(a)) return 0.5 + 0.5 * _flow.value;
      if (_half.isAnimating) return 0.5 * _half.value;
    }
    if (coursesProgress.isDone(a)) return 1;
    return _progress[a] >= 0.5 && (a != _completing || _half.value == 1)
        ? 0.5
        : 0;
  }

  Widget _map(double u) {
    final e = _entry.value;
    final p = appPal(context);
    return Stack(
      clipBehavior: Clip.none,
      children: [
        for (final r in CourseMap.crescents)
          if (_near(r.left, r.right))
            _ornament(
              u,
              r,
              0.8,
              SvgPicture.asset(
                'assets/ui/decor/crescent_star.svg',
                fit: BoxFit.fill,
                colorFilter: p.light
                    ? const ColorFilter.mode(
                        RateelColors.readLCrescent,
                        BlendMode.srcIn,
                      )
                    : null,
              ),
            ),
        Positioned.fill(
          child: RepaintBoundary(
            child: CustomPaint(
              painter: CourseMapPainter(
                u: u,
                draw: Curves.easeInOutCubic.transform(_interval(e, 0.35, 0.9)),
                lightOf: _lightOf,
                light: p.t,
                stamp: Object.hash(
                  _completing,
                  _half.value,
                  _flow.value,
                  coursesProgress.done.length,
                  Object.hashAll(_progress),
                ),
              ),
            ),
          ),
        ),
        if (_near(CourseMap.fork, 120)) ..._laneTitles(u, p),
        for (final (x, level) in [
          (CourseMap.gateIntermediate, CourseLevel.intermediate),
          (CourseMap.gateAdvanced, CourseLevel.advanced),
        ])
          if (_near(x - 13, x + 13)) _gate(u, p, x, level),
        if (_near(CourseMap.shortEnd - 16, CourseMap.shortEnd + 16))
          _flag(u, p, CourseMap.shortEnd, 'ختام المسار المختصر', 'flag', null),
        if (_near(CourseMap.tajweedEnd - 16, CourseMap.tajweedEnd + 16))
          _tajweedEnd(u, p),
        for (var i = 0; i < courses.length; i++)
          if (_near(CourseMap.xOf(i) - 25, CourseMap.xOf(i) + 25)) _card(u, i),
      ],
    );
  }

  Widget _ornament(double u, Rect r, double opacity, Widget child) =>
      Positioned(
        right: r.left * u,
        top: r.top * u,
        width: r.width * u,
        height: r.height * u,
        child: IgnorePointer(
          child: Opacity(opacity: opacity * _settle, child: child),
        ),
      );

  Widget _card(double u, int i) {
    final course = courses[i];
    final e = _entry.value;
    // Cards slide in one after the other, from the focused one.
    final order = ((CourseMap.xOf(i) - _step * 20) / 58).round().clamp(0, 4);
    final appear = Curves.easeOutCubic.transform(
      _interval(e, 0.1 + 0.08 * order, 0.5 + 0.08 * order),
    );
    final shake = _shaking == i
        ? math.sin(_shake.value * math.pi * 5) * (1 - _shake.value)
        : 0.0;
    final done = coursesProgress.isDone(i);
    var progress =
        _progress[i] * Curves.easeOutCubic.transform(_interval(e, 0.6, 1));
    if (done) progress = 1;
    if (i == _completing && _fill.isAnimating) {
      progress = lerpDouble(
        _fillFrom,
        _fillTo,
        Curves.easeInOutCubic.transform(_fill.value),
      )!;
    }
    final unlock = _opening.contains(i)
        ? _unlock.value
        : coursesProgress.isOpen(i)
        ? 1.0
        : 0.0;
    return Positioned(
      key: ValueKey('course-${course.data}'),
      right: (CourseMap.xOf(i) - CourseMap.cardW / 2) * u,
      top: (CourseMap.yOf(i) - CourseMap.cardH / 2) * u,
      width: CourseMap.cardW * u,
      height: CourseMap.cardH * u,
      child: Opacity(
        opacity: appear,
        child: Transform.translate(
          offset: Offset(-u * 10 * (1 - appear), 0),
          // Each card paints in its own layer: a swipe only moves the layers
          // (PERFORMANCE.md, cause 4).
          child: RepaintBoundary(
            child: CourseCard(
              course: course,
              u: u * CourseMap.cardScale,
              unlock: unlock,
              breath: 0,
              progress: progress,
              lockShake: shake,
              onTap: () => _tapCourse(i),
              pill: done
                  ? 'مكتمل'
                  : i == coursesProgress.suggested
                  ? 'مقترح لك'
                  : course.level.label,
              artSet: cardArtSet ?? 'glow',
              subtitle: course.lessons,
              // The glow set is named by the key of the course.
              number: cardArtSet == null ? course.data : course.art,
              widthU: CourseMap.cardW / CourseMap.cardScale,
              heightU: CourseMap.cardH / CourseMap.cardScale,
              // Review aid (E3): a long press plays the completion.
              onLongPress: !reviewBuild
                  ? null
                  : () {
                      if (_completing == null) courseCompleted.value = i;
                    },
            ),
          ),
        ),
      ),
    );
  }

  double get _settle =>
      Curves.easeOutCubic.transform(_interval(_entry.value, 0, 0.35));

  List<Widget> _laneTitles(double u, AppPal p) {
    Widget title(double y, String name, String text, Color color) => Positioned(
      right: CourseMap.laneTitle * u,
      width: 45 * u,
      top: (y - 9) * u,
      child: Opacity(
        opacity: _settle,
        child: Directionality(
          textDirection: TextDirection.rtl,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                name,
                maxLines: 1,
                softWrap: false,
                style: readex(
                  u * 5,
                  weight: 600,
                  color: color,
                ).copyWith(height: 1.3),
              ),
              Text(
                text,
                style: readex(
                  u * 3,
                  weight: 380,
                  color: p.c(RateelColors.cream, RateelLight.inkSoft),
                ).copyWith(height: 1.45),
              ),
            ],
          ),
        ),
      ),
    );
    return [
      title(
        CourseMap.high,
        'المسار الكامل',
        'الحروف ومخارجها\nوصفاتها أولًا',
        p.c(titleCream, RateelLight.ink),
      ),
      title(
        CourseMap.low,
        'المسار المختصر',
        shortPathReady() ? 'إلى الأحكام مباشرة' : 'إلى الأحكام مباشرة، قريبًا',
        p.c(RateelColors.goldHighlight, RateelLight.titleDeep),
      ),
    ];
  }

  /// The door of a level, on the way.
  Widget _gate(double u, AppPal p, double x, CourseLevel level) {
    final first = courses.indexWhere((c) => c.level == level);
    final open = coursesProgress.isOpen(first) && !_opening.contains(first);
    return Positioned(
      right: (x - 13) * u,
      width: 26 * u,
      top: (CourseMap.mid - 21) * u,
      height: 28.5 * u,
      child: Opacity(
        opacity: _settle,
        child: Column(
          mainAxisAlignment: MainAxisAlignment.end,
          children: [
            Text(
              'المستوى',
              style: readex(
                u * 2.6,
                weight: 380,
                color: p.c(RateelColors.cream, RateelLight.inkSoft),
              ).copyWith(height: 1.2),
            ),
            Text(
              level.label,
              style: readex(
                u * 4.2,
                weight: 600,
                color: open
                    ? p.c(RateelColors.goldHighlight, RateelLight.titleDeep)
                    : p.c(titleCream, RateelLight.ink),
              ).copyWith(height: 1.25),
            ),
            SizedBox(height: u * 0.4),
            Opacity(
              opacity: open ? 1 : 0.7,
              child: Image.asset(
                'assets/ui/course_map/level_'
                '${open ? level.index + 1 : 'closed'}.webp',
                width: u * 15,
                height: u * 15,
                gaplessPlayback: true,
              ),
            ),
          ],
        ),
      ),
    );
  }

  /// A small flag above the way: the end of a stretch.
  Widget _flag(
    double u,
    AppPal p,
    double x,
    String text,
    String art,
    VoidCallback? onTap,
  ) {
    final color = p.c(RateelColors.goldHighlight, RateelLight.titleDeep);
    return Positioned(
      right: (x - 16) * u,
      width: 32 * u,
      top: (CourseMap.mid - 19) * u,
      height: 15.5 * u,
      child: Opacity(
        opacity: _settle,
        child: GestureDetector(
          behavior: HitTestBehavior.opaque,
          onTap: onTap,
          child: Column(
            mainAxisAlignment: MainAxisAlignment.end,
            children: [
              Image.asset(
                'assets/ui/course_map/$art.webp',
                width: u * 8,
                height: u * 8,
              ),
              Text(
                text,
                textAlign: TextAlign.center,
                textDirection: TextDirection.rtl,
                style: readex(
                  u * 2.8,
                  weight: 480,
                  color: color,
                ).copyWith(height: 1.3),
              ),
            ],
          ),
        ),
      ),
    );
  }

  /// End of the tajweed itself: the lessons passed over come back here
  /// (owner, 2026-12-26); a tap goes to the first of them.
  Widget _tajweedEnd(double u, AppPal p) {
    final skipped = coursesProgress.skipped;
    // Only for who left something behind: a course further on is done.
    final passed =
        skipped.isNotEmpty &&
        [
          for (var i = skipped.first; i <= lastTajweedCourse; i++)
            if (coursesProgress.isDone(i)) i,
        ].isNotEmpty;
    if (!passed) {
      return _flag(
        u,
        p,
        CourseMap.tajweedEnd,
        'ختام أحكام التجويد',
        'tajweed_end',
        null,
      );
    }
    return _flag(
      u,
      p,
      CourseMap.tajweedEnd,
      'ما تخطيته\nمن الدروس',
      'skipped',
      () {
        Haptics.tap();
        _glideTo(_offsetOf(skipped.first), 1400);
      },
    );
  }

  /// The oasis (Codex, owner's choice 2026-12-26), one picture for each screen
  /// height, every second one mirrored; it passes more slowly than the cards.
  Widget _oasis(double u, bool light) {
    const slow = 0.25;
    final width = _viewW + math.max(0.0, CourseMap.width * u - _viewW) * slow;
    final picture = Image.asset(
      'assets/ui/course_map/oasis_${light ? 'light' : 'dark'}.webp',
      fit: BoxFit.fill,
      gaplessPlayback: true,
    );
    return AnimatedBuilder(
      animation: _scroll,
      builder: (context, child) => Positioned(
        right: -(_scroll.hasClients ? math.max(0, _scroll.offset) : 0) * slow,
        top: 0,
        bottom: 0,
        width: width,
        child: child!,
      ),
      child: RepaintBoundary(
        child: Stack(
          children: [
            for (var i = 0; i * 149.8 * u < width; i++)
              Positioned(
                right: i * 149.8 * u,
                top: 0,
                width: 150 * u,
                height: 100 * u,
                child: Transform.flip(flipX: i.isOdd, child: picture),
              ),
          ],
        ),
      ),
    );
  }

  /// The lattice corners stay still behind the map.
  Widget _corners(double u) {
    Widget corner(bool left) => Positioned(
      left: left ? -u * 2.6 : null,
      right: left ? null : -u * 5.75,
      top: -u * 2.7,
      width: u * (left ? 30 : 32),
      height: u * 26.7,
      child: Opacity(
        opacity: 0.75,
        child: ShaderMask(
          blendMode: BlendMode.dstIn,
          shaderCallback: (r) => RadialGradient(
            center: left ? Alignment.topLeft : Alignment.topRight,
            radius: 1.25,
            stops: const [0, 0.45, 1],
            colors: const [
              Color(0xFF000000),
              Color(0xCC000000),
              Color(0x00000000),
            ],
          ).createShader(r),
          child: Image.asset(
            'assets/ui/decor/corner_glow_${left ? 'left' : 'right'}.webp',
          ),
        ),
      ),
    );
    return Positioned.fill(
      child: IgnorePointer(
        child: Stack(
          clipBehavior: Clip.hardEdge,
          children: [corner(true), corner(false)],
        ),
      ),
    );
  }

  /// Level the map is gliding to after a tap: the levels in between do not
  /// light up on the way.
  CourseLevel? _levelTo;

  Future<void> _goToLevel(CourseLevel l) async {
    if (_completing != null) return;
    Haptics.tap();
    setState(() => _levelTo = l);
    await _glideTo(_offsetAt(CourseMap.levelStart(l)), 900);
    if (mounted && _levelTo == l) setState(() => _levelTo = null);
  }

  /// The three levels, always in sight: one gold pill slides under the level
  /// on screen; a tap goes to its start. The names keep clear of the edges at
  /// every text size (owner, 2026-12-26).
  Widget _levels(double u) {
    final p = appPal(context);
    const slide = Duration(milliseconds: 260);
    const w = 25.0;
    const h = 7.0;
    return Positioned(
      top: 1.1 * u,
      left: 0,
      right: 0,
      child: Center(
        child: Container(
          decoration: BoxDecoration(
            color: p.c(
              RateelColors.cardMid.withValues(alpha: 0.94),
              RateelLight.cardMid,
            ),
            borderRadius: BorderRadius.circular(u * 4.4),
            border: Border.all(
              color: p.c(RateelColors.cardRim, RateelLight.cardRim),
              width: u * 0.22,
            ),
          ),
          padding: EdgeInsets.all(u * 0.6),
          child: SizedBox(
            width: w * 3 * u,
            height: h * u,
            child: AnimatedBuilder(
              animation: _scroll,
              builder: (context, _) {
                final offset = _scroll.hasClients ? _scroll.offset : 0.0;
                final here =
                    _levelTo ?? CourseMap.levelAt((offset + _viewW * 0.45) / u);
                return Stack(
                  children: [
                    AnimatedPositioned(
                      duration: slide,
                      curve: Curves.easeOutCubic,
                      right: here.index * w * u,
                      top: 0,
                      bottom: 0,
                      width: w * u,
                      child: DecoratedBox(
                        decoration: BoxDecoration(
                          borderRadius: BorderRadius.circular(u * h / 2),
                          color: RateelColors.gold,
                        ),
                      ),
                    ),
                    for (final l in CourseLevel.values)
                      Positioned(
                        right: l.index * w * u,
                        top: 0,
                        bottom: 0,
                        width: w * u,
                        child: Semantics(
                          button: true,
                          selected: l == here,
                          child: GestureDetector(
                            behavior: HitTestBehavior.opaque,
                            onTap: () => _goToLevel(l),
                            child: Padding(
                              // The tails of the letters go below the line:
                              // a little more room there.
                              padding: EdgeInsets.fromLTRB(
                                u * 2.5,
                                u * 0.35,
                                u * 2.5,
                                u * 1.65,
                              ),
                              child: FittedBox(
                                fit: BoxFit.scaleDown,
                                child: AnimatedDefaultTextStyle(
                                  duration: slide,
                                  style: readex(
                                    u * 3.1,
                                    weight: 540,
                                    color: l == here
                                        ? RateelColors.badgeText
                                        : p.c(
                                            RateelColors.cream,
                                            RateelLight.inkSoft,
                                          ),
                                  ).copyWith(height: 1.5),
                                  child: Text(l.label, maxLines: 1),
                                ),
                              ),
                            ),
                          ),
                        ),
                      ),
                  ],
                );
              },
            ),
          ),
        ),
      ),
    );
  }

  /// Streak pill, top left beside the levels: it covers no card (owner's
  /// shape d2, 2026-11-26).
  Widget _streakChip(double u) => Positioned(
    left: u * 2,
    top: u * 0.6,
    child: StreakChip(
      u: u,
      scale: 0.88,
      label: true,
      onTap: () => Navigator.of(context).push(dailyChallengesRoute()),
    ),
  );

  Widget _toastLayer(double u) {
    return Positioned(
      left: 0,
      right: 0,
      bottom: u * 2.5,
      child: IgnorePointer(
        child: AnimatedBuilder(
          animation: _toast,
          builder: (context, _) {
            final t = Curves.easeOutCubic.transform(_toast.value);
            if (t == 0) return const SizedBox.shrink();
            return Opacity(
              opacity: t,
              child: Transform.translate(
                offset: Offset(0, u * 2 * (1 - t)),
                child: Center(
                  child: Container(
                    padding: EdgeInsets.symmetric(
                      horizontal: u * 3,
                      vertical: u * 1.4,
                    ),
                    decoration: BoxDecoration(
                      color: appPal(context).c(
                        RateelColors.cardMid.withValues(alpha: 0.95),
                        RateelLight.cardMid,
                      ),
                      borderRadius: BorderRadius.circular(u * 3),
                      border: Border.all(
                        color: appPal(context)
                            .c(RateelColors.cardRim, RateelLight.cardRim),
                        width: u * 0.23,
                      ),
                      boxShadow: [
                        BoxShadow(
                          color: appPal(context).c(
                            Colors.black.withValues(alpha: 0.35),
                            RateelLight.railShade.withValues(alpha: 0.15),
                          ),
                          blurRadius: u * 2,
                          offset: Offset(0, u * 0.5),
                        ),
                      ],
                    ),
                    child: Text(
                      _toastText,
                      textDirection: TextDirection.rtl,
                      style: readex(
                        u * 3,
                        weight: 400,
                        color: appPal(context)
                            .c(RateelColors.label, RateelLight.ink),
                      ),
                    ),
                  ),
                ),
              ),
            );
          },
        ),
      ),
    );
  }
}

class _DragEverywhere extends MaterialScrollBehavior {
  const _DragEverywhere();

  @override
  Set<PointerDeviceKind> get dragDevices => PointerDeviceKind.values.toSet();
}

double _interval(double t, double a, double b) =>
    ((t - a) / (b - a)).clamp(0.0, 1.0);

/// Same as the shared [ScreenBackground] (one style, dark and light).
class _Background extends StatelessWidget {
  const _Background();

  @override
  Widget build(BuildContext context) => const ScreenBackground();
}
