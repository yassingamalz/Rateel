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
import 'package:rateel/core/learn_flow.dart';
import 'package:rateel/core/app_settings.dart';
import 'package:rateel/settings/settings_screen.dart';
import 'package:rateel/core/review.dart';
import 'package:rateel/core/user_profile.dart';
import 'package:rateel/main.dart';
import 'package:rateel/nav/side_nav.dart';
import 'package:rateel/practice/practice_store.dart';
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
    // The week panel of 31 shows «today»: fixed to the goldens' day.
    PracticeStore.debugToday = DateTime(2026, 12, 1);
  });

  // Sections of the side rail (04): courses 03, coming soon 14, practice
  // 31, leaderboard 11, achievements 13, settings 23; then 27 (13's badges
  // tab), 29 (from 23) and 12.
  final cases = <String, Future<void> Function(WidgetTester)>{
    '03-courses': (_) async {},
    for (final MapEntry(key: section, value: name) in const {
      1: '14-coming-soon',
      2: '31-practice',
      3: '11-leaderboard',
      4: '13-achievements',
      6: '23-settings',
    }.entries)
      name: (_) async => SideNavScaffold.goTo.value = section,
    '27-badges': (tester) async {
      // As the learner: 13, then its «الأوسمة» tab.
      SideNavScaffold.goTo.value = 4;
      await tester.pump();
      await _settleImages(tester);
      await tester.tap(find.text('الأوسمة').first);
    },
    '29-profile': (_) async {
      SettingsScreen.showProfile.value = true;
      SideNavScaffold.goTo.value = 6;
    },
    '12-challenges': (_) async => LearnFlow.openChallenges.value++,
    // Lessons (07 / 08 / 10 / 22): their content loads unevenly in the
    // test binding (BACKLOG), not golden-tested yet.
  };
  const sizes = {'phone': Size(884, 411), 'tablet': Size(1024, 768)};
  for (final MapEntry(key: sizeName, value: size) in sizes.entries) {
    for (final light in sizeName == 'phone' ? [false, true] : [false]) {
      final theme = light ? 'light' : 'dark';
      for (final MapEntry(key: name, value: open) in cases.entries) {
        testWidgets('$name $sizeName $theme', (tester) async {
          await _open(tester, size, light: light);
          await open(tester);
          await tester.pump();
          // Lesson data and pages load from the bundle (real IO).
          await tester.runAsync(
            () => Future<void>.delayed(const Duration(seconds: 2)),
          );
          await _settleImages(tester);
          await expectLater(
            find.byType(RateelApp),
            matchesGoldenFile('goldens/${name}_${sizeName}_$theme.png'),
          );
          SettingsScreen.showProfile.value = false;
          AppSettings.light.value = false;
          themeMode.value = ThemeMode.dark;
        });
      }
    }
  }
}
