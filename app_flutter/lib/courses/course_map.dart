import 'dart:math' as math;
import 'dart:ui' show PathMetric;

import 'package:material_ui/material_ui.dart';

import '../theme/rateel_theme.dart';
import 'course_data.dart';

/// Geometry of the map of the courses (owner, 2026-12-26; proposal in
/// `docs/flutter/proposals/course-map/`). Everything is in u (1% of the
/// height); x grows from the right edge of the map (RTL start) to the left.
class CourseMap {
  CourseMap._();

  static const cardW = 49.0;
  static const cardH = 33.2;

  /// The cards are drawn at this scale of the screen's u (62u × 42u cards).
  static const cardScale = 0.79;

  /// Centre lines: complete path, short path, common way.
  static const high = 29.0;
  static const low = 76.0;
  static const mid = 52.5;

  static const gap = 9.0;
  static const _pitch = cardW + gap;

  static const fork = 60.0;
  static const meeting = 356.0;
  static const gateIntermediate = 374.0;
  static const shortEnd = 568.0;
  static const gateAdvanced = 707.0;
  static const tajweedEnd = 962.0;

  /// Right edge of the lane titles.
  static const laneTitle = 74.0;

  /// Card centres by course key.
  static const Map<int, double> _x = {
    0: 30,
    15: 142,
    2: 142 + _pitch,
    16: 142 + 2 * _pitch,
    17: 142 + 3 * _pitch,
    1: 229,
    3: 412,
    4: 412 + _pitch,
    5: 412 + 2 * _pitch,
    6: 608,
    7: 608 + _pitch,
    18: 748,
    19: 748 + _pitch,
    20: 748 + 2 * _pitch,
    21: 748 + 3 * _pitch,
    13: 1002,
    14: 1002 + _pitch,
  };

  static double xOf(int i) => _x[courses[i].data]!;

  static double yOf(int i) => switch (courses[i].lane) {
    CourseLane.common => mid,
    CourseLane.complete => high,
    CourseLane.short => low,
  };

  /// Decorations: mosques on the ground and crescents above, only where the
  /// map has no card and no text (owner, 2026-12-26: they never go under a
  /// name). Rects with `left` = distance from the right edge.
  static final mosques = [
    for (final (x, w) in const [
      (5.0, 50.0),
      (124.0, 74.0),
      (258.0, 74.0),
      (400.0, 50.0),
      (520.0, 50.0),
      (640.0, 50.0),
      (760.0, 50.0),
      (880.0, 50.0),
      (1000.0, 50.0),
    ])
      Rect.fromLTWH(x, (w > 60 ? 59 : 70.5), w, w * 542 / 900),
  ];
  static final crescents = [
    for (final x in const [42.0, 500.0, 860.0])
      Rect.fromLTWH(x, 13, 10.65, 9.75),
  ];

  /// Where the names of the two paths are written.
  static const titles = [
    Rect.fromLTWH(laneTitle, high - 9, 45, 18),
    Rect.fromLTWH(laneTitle, low - 9, 45, 13),
  ];

  /// Width of the whole map.
  static const width = 1002 + _pitch + cardW / 2 + 6;

  /// Where each level starts.
  static double levelStart(CourseLevel l) => switch (l) {
    CourseLevel.beginner => 0,
    CourseLevel.intermediate => gateIntermediate - 24,
    CourseLevel.advanced => gateAdvanced - 24,
  };

  static CourseLevel levelAt(double x) => x >= gateAdvanced
      ? CourseLevel.advanced
      : x >= gateIntermediate
      ? CourseLevel.intermediate
      : CourseLevel.beginner;

  /// The lines of the map: from course → to course.
  static final edges = <(int, int)>[
    (0, courseAt(15)),
    (0, courseAt(1)),
    for (var i = 1; i < courses.length - 1; i++)
      if (courses[i].lane != CourseLane.short && i + 1 != courseAt(1))
        (i, i + 1),
    (courseAt(17), meetingCourse),
    (courseAt(1), meetingCourse),
  ];
}

/// Light of one line: [from] 0..1 along the way.
typedef EdgeLight = double Function(int from, int to);

/// Draws the ways between the cards: dim track, gold light on the part
/// reached, a node on every way, larger where the paths part and meet.
class CourseMapPainter extends CustomPainter {
  CourseMapPainter({
    required this.u,
    required this.draw,
    required this.lightOf,
    required this.light,
    required this.stamp,
  });

  final double u;

  /// 0..1: the entry, the ways draw themselves from the right.
  final double draw;
  final EdgeLight lightOf;

  /// Theme position (0 dark, 1 light).
  final double light;

  /// Changes with the light (for [shouldRepaint]).
  final Object stamp;

  Color get _track =>
      Color.lerp(RateelColors.progressTrack, RateelLight.track, light)!;

  Path _way(Size size, int from, int to) {
    double x(double v) => size.width - v * u;
    const m = CourseMap.mid;
    const half = CourseMap.cardW / 2;
    final x0 = CourseMap.xOf(from) + half;
    final x1 = CourseMap.xOf(to) - half;
    final p = Path()..moveTo(x(x0), CourseMap.yOf(from) * u);
    void line(double to, double y) => p.lineTo(x(to), y * u);
    void bend(double a, double ya, double b, double yb) {
      final c = (a + b) / 2;
      p.cubicTo(x(c), ya * u, x(c), yb * u, x(b), yb * u);
    }

    final laneFrom = courses[from].lane;
    final laneTo = courses[to].lane;
    if (from == 0) {
      // The way runs under the title of its lane into the first card.
      final y = laneTo == CourseLane.short
          ? CourseMap.low + 9
          : CourseMap.high + 12;
      line(CourseMap.fork, m);
      bend(CourseMap.fork, m, CourseMap.fork + 16, y);
      line(x1, y);
    } else if (laneFrom != CourseLane.common && laneTo == CourseLane.common) {
      final y = CourseMap.yOf(from);
      const b = CourseMap.meeting - 16;
      if (x0 < b) line(b, y);
      bend(math.max(x0, b), y, CourseMap.meeting, m);
      line(x1, m);
    } else {
      line(x1, CourseMap.yOf(to));
    }
    return p;
  }

  @override
  void paint(Canvas canvas, Size size) {
    if (draw == 0) return;
    double x(double v) => size.width - v * u;
    final clip = canvas.getLocalClipBounds();
    final ways = <(Path, double)>[
      for (final (a, b) in CourseMap.edges)
        if (_way(size, a, b) case final p
            when p.getBounds().inflate(u * 3).overlaps(clip))
          (p, lightOf(a, b)),
    ];
    final trackPaint = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = u * 0.5
      ..color = _track;
    PathMetric metric(Path p) => p.computeMetrics().first;
    for (final (p, _) in ways) {
      final m = metric(p);
      canvas.drawPath(m.extractPath(0, m.length * draw), trackPaint);
    }
    for (final (p, l) in ways) {
      final v = math.min(l, draw);
      if (v <= 0) continue;
      final m = metric(p);
      final lit = m.extractPath(0, m.length * v);
      canvas
        ..drawPath(
          lit,
          Paint()
            ..style = PaintingStyle.stroke
            ..strokeWidth = u * 1.2
            ..color = RateelColors.gold.withValues(alpha: 0.4)
            ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 0.7),
        )
        ..drawPath(
          lit,
          Paint()
            ..style = PaintingStyle.stroke
            ..strokeWidth = u * 0.5
            ..color = RateelColors.pathLine,
        );
      if (l < 1 && l != 0.5 && draw == 1) {
        // The head of the light while it runs.
        final head = m.getTangentForOffset(m.length * v)!.position;
        canvas
          ..drawCircle(
            head,
            u * 1.6,
            Paint()
              ..color = RateelColors.goldHighlight.withValues(alpha: 0.7)
              ..maskFilter = MaskFilter.blur(BlurStyle.normal, u),
          )
          ..drawCircle(head, u * 0.5, Paint()..color = RateelColors.label);
      }
    }
    // Nodes.
    void node(Offset at, bool lit, double r) {
      if (!clip.inflate(u * 3).contains(at)) return;
      if (lit) {
        canvas.drawCircle(
          at,
          u * 2.6,
          Paint()
            ..color = RateelColors.gold.withValues(alpha: 0.32 * draw)
            ..maskFilter = MaskFilter.blur(BlurStyle.normal, u * 1.2),
        );
      }
      canvas.drawCircle(
        at,
        u * r * draw,
        Paint()..color = lit ? RateelColors.pathNode : _track,
      );
    }

    for (final (a, b) in CourseMap.edges) {
      final straight =
          a != 0 &&
          CourseMap.yOf(a) == CourseMap.yOf(b) &&
          CourseMap.xOf(b) - CourseMap.xOf(a) < CourseMap._pitch + 1;
      if (!straight) continue;
      final mid = (CourseMap.xOf(a) + CourseMap.xOf(b)) / 2;
      node(Offset(x(mid), CourseMap.yOf(a) * u), lightOf(a, b) >= 0.5, 1.1);
    }
    final way = courseAt(15);
    final short = courseAt(1);
    const m = CourseMap.mid;
    node(
      Offset(x(CourseMap.fork), m * u),
      math.max(lightOf(0, way), lightOf(0, short)) > 0,
      2,
    );
    node(
      Offset(x(CourseMap.meeting), m * u),
      math.max(
            lightOf(courseAt(17), meetingCourse),
            lightOf(short, meetingCourse),
          ) >=
          1,
      2,
    );
    for (final (v, key) in [
      (CourseMap.shortEnd, 5),
      (CourseMap.tajweedEnd, 21),
    ]) {
      final i = courseAt(key);
      node(Offset(x(v), m * u), lightOf(i, i + 1) >= 0.5, 2);
    }
  }

  @override
  bool shouldRepaint(CourseMapPainter old) =>
      old.stamp != stamp ||
      old.draw != draw ||
      old.light != light ||
      old.u != u;
}
