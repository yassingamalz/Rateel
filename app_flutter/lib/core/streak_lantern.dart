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
        clipBehavior: Clip.none,
        children: [
          // Warm halo behind the glass (owner r8: the light must show more as
          // the days grow, same size and place): it widens and brightens with
          // the share lit; nothing on day 0.
          if (f > 0)
            Positioned(
              left: w / 2 - height * (0.35 + 0.3 * f),
              top: height * 0.58 - height * (0.35 + 0.3 * f),
              width: height * (0.7 + 0.6 * f),
              height: height * (0.7 + 0.6 * f),
              child: IgnorePointer(
                child: DecoratedBox(
                  decoration: BoxDecoration(
                    shape: BoxShape.circle,
                    gradient: RadialGradient(
                      colors: [
                        const Color(0xFFFFD66B).withValues(alpha: 0.75 * f),
                        const Color(0xFFF2B640).withValues(alpha: 0.32 * f),
                        const Color(0x00F2B640),
                      ],
                      stops: const [0.0, 0.45, 1.0],
                    ),
                  ),
                ),
              ),
            ),
          Image.asset(off, fit: BoxFit.contain),
          if (f > 0)
            ClipRect(
              clipper: _FromBottom(f),
              // Brighter glass with the days (up to +25 % light at 7).
              child: ColorFiltered(
                colorFilter: ColorFilter.matrix(_brighten(0.25 * f)),
                child: Image.asset(lit, fit: BoxFit.contain),
              ),
            ),
        ],
      ),
    );
  }
}

List<double> _brighten(double k) {
  final m = 1 + k;
  final add = 255 * k * 0.25;
  return [m, 0, 0, 0, add, 0, m, 0, 0, add, 0, 0, m, 0, 0, 0, 0, 0, 1, 0];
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

/// «n days» with the right Arabic number agreement (owner r7: «3 يوم» was
/// wrong): يوم واحد، يومان، 3–10 أيام، 11+ يومًا.
String streakDaysLabel(int n) {
  if (n == 1) return 'يوم واحد';
  if (n == 2) return 'يومان';
  if (n >= 3 && n <= 10) return '$n أيام';
  if (n > 10) return '$n يومًا';
  return '0 أيام';
}
