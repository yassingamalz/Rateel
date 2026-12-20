import 'package:flutter/widgets.dart';

/// Flat one-colour UI icons generated with Codex (2026-12-20,
/// `docs/design-assets/icons-codex/`): white silhouettes on transparent,
/// 256×256, tinted here. They replace the Material icons of settings, test
/// and practice so every small icon is from the app's own family
/// (`icons_white/`, as the stopwatch and headphones).
abstract final class UiIcons {
  static const _dir = 'assets/ui/icons_white/ui';
  static const person = '$_dir/person.webp';
  static const moon = '$_dir/moon.webp';
  static const speaker = '$_dir/speaker.webp';
  static const vibration = '$_dir/vibration.webp';
  static const mic = '$_dir/mic.webp';
  static const bell = '$_dir/bell.webp';
  static const info = '$_dir/info.webp';
  static const reset = '$_dir/reset.webp';
  static const book = '$_dir/book.webp';
  static const sparkle = '$_dir/sparkle.webp';
  static const mail = '$_dir/mail.webp';
  static const star = '$_dir/star.webp';
  static const shield = '$_dir/shield.webp';
  static const bulb = '$_dir/bulb.webp';
  static const retry = '$_dir/retry.webp';
}

/// One [UiIcons] icon in a [size] square box, as an `Icon` of that size (the
/// glyph fills about 85 % of the box, like Material's).
class UiIcon extends StatelessWidget {
  const UiIcon(this.asset, {super.key, required this.size, this.color});

  final String asset;
  final double size;
  final Color? color;

  @override
  Widget build(BuildContext context) => SizedBox.square(
    dimension: size,
    child: Center(
      child: Image.asset(
        asset,
        width: size * 0.86,
        height: size * 0.86,
        color: color,
        filterQuality: FilterQuality.medium,
      ),
    ),
  );
}
