// Golden images of the approved screens (owner, 2026-11-29 plan; r5 / r6
// 2026-12-01): a change that alters an approved screen fails `flutter test`
// before the APK goes to the owner. Real fonts and images, host renderer
// (not the phone's): regenerate after an approved visual change with
//   flutter test --update-goldens test/golden
// Sizes: the owner's phone (884×411) dark + light, and a 4:3 tablet
// (1024×768, the phone frame of r6) dark.
import 'dart:io';

import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:rateel/core/app_settings.dart';
import 'package:rateel/core/review.dart';
import 'package:rateel/core/user_profile.dart';
import 'package:rateel/main.dart';
import 'package:rateel/nav/side_nav.dart';
import 'package:rateel/theme/rateel_theme.dart';

Future<void> _loadFonts() async {
  final sdk = Platform.environment['FLUTTER_ROOT'] ?? '';
  for (final (family, file) in [
    ('ReadexPro', 'assets/fonts/ReadexPro.ttf'),
    ('Cairo', 'assets/fonts/Cairo.ttf'),
    ('AmiriQuran', 'assets/fonts/AmiriQuran.ttf'),
    // Material icons of the SDK (settings 23, a few glyphs elsewhere).
    (
      'MaterialIcons',
      '$sdk/bin/cache/artifacts/material_fonts/MaterialIcons-Regular.otf',
    ),
  ]) {
    if (!File(file).existsSync()) continue;
    final bytes = File(file).readAsBytesSync();
    await (FontLoader(
      family,
    )..addFont(Future.value(ByteData.sublistView(bytes)))).load();
  }
}

/// Lets every image of the tree load and decode, then settles.
Future<void> _settleImages(WidgetTester tester) async {
  for (var round = 0; round < 3; round++) {
    await tester.runAsync(() async {
      final providers = <ImageProvider>{
        for (final e in find.byType(Image).evaluate())
          (e.widget as Image).image,
      };
      for (final p in providers) {
        final ctx = tester.element(find.byType(Image).first);
        await precacheImage(p, ctx);
      }
      await Future<void>.delayed(const Duration(milliseconds: 300));
    });
    for (var i = 0; i < 12; i++) {
      await tester.pump(const Duration(milliseconds: 250));
    }
  }
}

Future<void> _open(WidgetTester tester, Size size, {bool light = false}) async {
  tester.view.physicalSize = size;
  tester.view.devicePixelRatio = 1;
  addTearDown(tester.view.reset);
  UserProfile.onboarded.value = true;
  AppSettings.light.value = light;
  themeMode.value = light ? ThemeMode.light : ThemeMode.dark;
  await tester.pumpWidget(RateelApp(initialize: (_) async {}));
  await tester.pump();
  await tester.pump(const Duration(milliseconds: 1500));
  await _settleImages(tester);
}

void main() {
  setUpAll(_loadFonts);
  setUp(() {
    reviewBuild = false;
    AppSettings.resetProgress();
  });

  // Sections of the side rail (04): courses 03, practice 31, leaderboard 11,
  // achievements 13, settings 23.
  const sections = {
    0: '03-courses',
    1: '14-coming-soon',
    2: '31-practice',
    3: '11-leaderboard',
    4: '13-achievements',
    6: '23-settings',
  };
  const sizes = {'phone': Size(884, 411), 'tablet': Size(1024, 768)};
  for (final MapEntry(key: sizeName, value: size) in sizes.entries) {
    for (final light in sizeName == 'phone' ? [false, true] : [false]) {
      final theme = light ? 'light' : 'dark';
      for (final MapEntry(key: section, value: name) in sections.entries) {
        testWidgets('$name $sizeName $theme', (tester) async {
          await _open(tester, size, light: light);
          if (section != 0) {
            SideNavScaffold.goTo.value = section;
            await tester.pump();
            await _settleImages(tester);
          }
          await expectLater(
            find.byType(RateelApp),
            matchesGoldenFile('goldens/${name}_${sizeName}_$theme.png'),
          );
          AppSettings.light.value = false;
          themeMode.value = ThemeMode.dark;
        });
      }
    }
  }
}
