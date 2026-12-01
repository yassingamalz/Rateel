import 'package:material_ui/material_ui.dart';

import '../theme/rateel_theme.dart';

/// Tablets (owner, decision page r6, 2026-12-01): every screen is drawn for
/// a landscape phone (sizes in u = 1 % of the height; checked from 16:9 to
/// 21:9). On a screen narrower than that (4:3, 16:10 tablets) the app gets
/// the phone's shape: as wide as the screen, [ratio] high, centred, with the
/// app's background above and below. Phones are not touched.
class PhoneFrame extends StatelessWidget {
  const PhoneFrame({super.key, required this.child});

  final Widget child;

  /// Narrowest phone shape the screens were checked on (640×360).
  static const ratio = 16 / 9;

  /// Below this the frame is used (a little under [ratio], so a 16:9 phone
  /// with its system bars stays full screen).
  static const minRatio = 1.7;

  @override
  Widget build(BuildContext context) {
    final mq = MediaQuery.of(context);
    final size = mq.size;
    if (size.height <= 0 || size.width / size.height >= minRatio) {
      return child;
    }
    final h = size.width / ratio;
    final band = Theme.of(context).brightness == Brightness.light
        ? RateelLight.bgEdge
        : RateelColors.bgBottom;
    return ColoredBox(
      color: band,
      child: Center(
        child: SizedBox(
          width: size.width,
          height: h,
          child: ClipRect(
            child: MediaQuery(
              // The bands hold the system bars: the app sees a phone screen.
              data: mq.copyWith(
                size: Size(size.width, h),
                padding: mq.padding.copyWith(top: 0, bottom: 0),
                viewPadding: mq.viewPadding.copyWith(top: 0, bottom: 0),
              ),
              child: child,
            ),
          ),
        ),
      ),
    );
  }
}
