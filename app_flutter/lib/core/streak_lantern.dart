import 'package:material_ui/material_ui.dart';

/// «نور الاستمرار» (owner 2026-12-02): the streak of days shown as the owner's
/// lantern, which fills with light from the bottom as the days in a row grow:
/// the unlit lantern under the lit one, revealed up to [days] / [fullAt].
class StreakLantern extends StatelessWidget {
  const StreakLantern({
    super.key,
    required this.days,
    required this.height,
    this.fullAt = 7,
  });

  final int days;
  final double height;

  /// Days in a row for a fully lit lantern (one week).
  final int fullAt;

  static const off = 'assets/ui/streak/lantern_off.webp';
  static const lit = 'assets/ui/streak/lantern_lit.webp';

  /// Share of the lantern lit (0–1); a first day already shows a glow.
  static double share(int days, int fullAt) =>
      days <= 0 ? 0 : (0.15 + 0.85 * (days / fullAt)).clamp(0.0, 1.0);

  @override
  Widget build(BuildContext context) {
    final f = share(days, fullAt);
    final w = height * 262 / 512;
    return SizedBox(
      width: w,
      height: height,
      child: Stack(
        fit: StackFit.expand,
        children: [
          Image.asset(off, fit: BoxFit.contain),
          if (f > 0)
            ClipRect(
              clipper: _FromBottom(f),
              child: Image.asset(lit, fit: BoxFit.contain),
            ),
        ],
      ),
    );
  }
}

class _FromBottom extends CustomClipper<Rect> {
  _FromBottom(this.f);

  final double f;

  @override
  Rect getClip(Size size) =>
      Rect.fromLTRB(0, size.height * (1 - f), size.width, size.height);

  @override
  bool shouldReclip(_FromBottom o) => o.f != f;
}
