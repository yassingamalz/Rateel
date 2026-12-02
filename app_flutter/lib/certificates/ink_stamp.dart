import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';

import '../theme/rateel_theme.dart';

/// A rubber-stamp mark for the certificate (owner 2026-12-02: «un timbro
/// proprio»): double ring, «تطبيق رتّل» over the top and «لتعليم التجويد»
/// under the bottom, «رتّل» and «شهادة معتمدة» in the middle, in one ink colour,
/// slightly turned, with the uneven ink of a real stamp (a fixed pattern of
/// small gaps, so every certificate looks the same).
class InkStamp extends StatelessWidget {
  const InkStamp({
    super.key,
    this.ink = const Color(0xFF14572E),
    this.size = 260,
  });

  final Color ink;
  final double size;

  @override
  Widget build(BuildContext context) => Transform.rotate(
    angle: -0.2,
    child: Opacity(
      opacity: 0.9,
      child: SizedBox.square(
        dimension: size,
        child: CustomPaint(painter: _StampPainter(ink)),
      ),
    ),
  );
}

class _StampPainter extends CustomPainter {
  const _StampPainter(this.ink);

  final Color ink;

  TextPainter _tp(String s, double size, {double weight = 700}) => TextPainter(
    text: TextSpan(
      text: s,
      style: readex(size, weight: weight, color: ink).copyWith(height: 1.0),
    ),
    textDirection: TextDirection.rtl,
  )..layout();

  @override
  void paint(Canvas canvas, Size size) {
    final k = size.width / 260;
    canvas.scale(k);
    const c = Offset(130, 130);
    canvas.saveLayer(const Rect.fromLTWH(0, 0, 260, 260), Paint());
    final line = Paint()
      ..style = PaintingStyle.stroke
      ..color = ink;
    canvas.drawCircle(c, 121, line..strokeWidth = 7);
    canvas.drawCircle(c, 106, line..strokeWidth = 2.4);
    canvas.drawCircle(c, 70, line..strokeWidth = 3);
    // «تطبيق رتّل» over the top and «لتعليم التجويد» under the bottom, both
    // upright and read right to left; a small star at each side.
    const r = 88.0;
    void arc(List<String> words, {required bool top}) {
      final tps = [for (final w in words) _tp(w, 23)];
      const gap = 8.0;
      final total =
          tps.fold<double>(0, (s, t) => s + t.width) + gap * (tps.length - 1);
      final span = total / r;
      // Top: from the right (start) to the left, the angle decreasing from
      // −π/2 + span/2. Bottom: from the right, the angle growing from
      // π/2 − span/2.
      var a = top ? -math.pi / 2 + span / 2 : math.pi / 2 - span / 2;
      for (final t in tps) {
        final s = t.width / r;
        final mid = top ? a - s / 2 : a + s / 2;
        final rr = top ? r : r + 1;
        canvas.save();
        canvas.translate(c.dx + rr * math.cos(mid), c.dy + rr * math.sin(mid));
        canvas.rotate(top ? mid + math.pi / 2 : mid - math.pi / 2);
        t.paint(canvas, Offset(-t.width / 2, -t.height / 2));
        canvas.restore();
        final step = (t.width + gap) / r;
        a = top ? a - step : a + step;
      }
    }

    arc(const ['تطبيق', 'رتّل'], top: true);
    arc(const ['لتعليم', 'التجويد'], top: false);
    for (final side in const [0.0, math.pi]) {
      _star(canvas, c + Offset(math.cos(side), math.sin(side)) * r, 7);
    }
    // Middle: the name and «شهادة معتمدة».
    final name = _tp('رتّل', 50, weight: 800);
    name.paint(canvas, Offset(130 - name.width / 2, 112 - name.height / 2));
    final sub = _tp('شهادة معتمدة', 15, weight: 600);
    sub.paint(canvas, Offset(130 - sub.width / 2, 158 - sub.height / 2));
    // Uneven ink: small gaps and two light streaks (fixed seed).
    final rnd = math.Random(7);
    final cut = Paint()..blendMode = BlendMode.dstOut;
    for (var i = 0; i < 520; i++) {
      final t = rnd.nextDouble() * 2 * math.pi;
      final d = math.sqrt(rnd.nextDouble()) * 126;
      final p = c + Offset(math.cos(t), math.sin(t)) * d;
      cut.color = Color.fromRGBO(0, 0, 0, 0.35 + rnd.nextDouble() * 0.6);
      canvas.drawCircle(p, 0.6 + rnd.nextDouble() * 1.8, cut);
    }
    for (final (y, w) in const [(64.0, 0.18), (190.0, 0.12)]) {
      canvas.drawRect(
        Rect.fromLTWH(0, y, 260, 9),
        Paint()
          ..blendMode = BlendMode.dstOut
          ..color = Color.fromRGBO(0, 0, 0, w),
      );
    }
    canvas.restore();
  }

  /// A small four-pointed star in the ink.
  void _star(Canvas canvas, Offset c, double r) {
    final p = Path();
    for (var i = 0; i < 8; i++) {
      final t = i * math.pi / 4 - math.pi / 2;
      final rr = i.isEven ? r : r * 0.38;
      final pt = c + Offset(math.cos(t), math.sin(t)) * rr;
      i == 0 ? p.moveTo(pt.dx, pt.dy) : p.lineTo(pt.dx, pt.dy);
    }
    canvas.drawPath(p..close(), Paint()..color = ink);
  }

  @override
  bool shouldRepaint(_StampPainter old) => old.ink != ink;
}
