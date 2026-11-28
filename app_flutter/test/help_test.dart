import 'package:material_ui/material_ui.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/help/help_store.dart';
import 'package:rateel/help/lesson_help.dart';
import 'package:rateel/help/reading_help.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  test('help store: shown once per lesson type, saved (screen 28)', () async {
    SharedPreferences.setMockInitialValues({});
    expect(HelpStore.shouldShow('reading'), isFalse); // not loaded yet
    await HelpStore.load();
    expect(HelpStore.shouldShow('reading'), isTrue);
    HelpStore.markSeen('reading');
    expect(HelpStore.shouldShow('reading'), isFalse);
    expect(HelpStore.shouldShow('test'), isTrue);
    final prefs = await SharedPreferences.getInstance();
    expect(prefs.getStringList('help.seen.v1'), ['reading']);
    await HelpStore.clear();
    expect(HelpStore.shouldShow('reading'), isTrue);
  });

  test('reading help: 3 pages of 2 tips, outlines inside the screen', () {
    const size = Size(1844, 853);
    final pages = readingHelpPages(size, size.height / 100);
    expect(pages.length, 3);
    for (final page in pages) {
      expect(page.length, 2);
      for (final t in page) {
        final screen = Offset.zero & size;
        expect(screen.contains(t.card.topLeft), isTrue, reason: t.title);
        expect(screen.contains(t.card.bottomRight), isTrue, reason: t.title);
        expect(t.card.overlaps(t.target), isFalse, reason: t.title);
      }
    }
  });

  testWidgets('help overlay: next through the pages, then closes', (
    tester,
  ) async {
    tester.view.physicalSize = const Size(1844, 853);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    var closed = false;
    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          body: LessonHelpOverlay(
            pages: readingHelpPages,
            onClose: () => closed = true,
          ),
        ),
      ),
    );
    await tester.pumpAndSettle();
    expect(find.text('كيف تستخدم الدرس؟'), findsOneWidget);
    expect(find.text('تابع تقدمك'), findsOneWidget);
    await tester.tap(find.text('التالي'));
    await tester.pumpAndSettle();
    expect(find.text('قواعد التجويد'), findsOneWidget);
    await tester.tap(find.text('التالي'));
    await tester.pumpAndSettle();
    expect(find.text('إيقاف الدرس'), findsOneWidget);
    await tester.tap(find.text('تم'));
    await tester.pumpAndSettle();
    expect(closed, isTrue);
  });

  testWidgets('help overlay: ✕ closes at once', (tester) async {
    tester.view.physicalSize = const Size(1844, 853);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    var closed = false;
    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          body: LessonHelpOverlay(
            pages: readingHelpPages,
            onClose: () => closed = true,
          ),
        ),
      ),
    );
    await tester.pumpAndSettle();
    await tester.tap(find.bySemanticsLabel('إغلاق'));
    await tester.pumpAndSettle();
    expect(closed, isTrue);
  });
}
