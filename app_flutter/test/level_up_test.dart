import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:rateel/gamification/level_up.dart';
import 'package:rateel/gamification/points.dart';

void main() {
  testWidgets('a new level is celebrated once, then not again', (
    tester,
  ) async {
    tester.view.physicalSize = const Size(1844, 853);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    userPoints.value = 0;
    LevelUpStore.seen = 1;
    late BuildContext ctx;
    await tester.pumpWidget(
      MaterialApp(
        home: Builder(
          builder: (c) {
            ctx = c;
            return const SizedBox.expand();
          },
        ),
      ),
    );
    expect(LevelUpStore.pending, isFalse);
    userPoints.value = 950; // level 4
    expect(LevelUpStore.pending, isTrue);
    showLevelUpIfAny(ctx);
    await tester.pump();
    await tester.pump(const Duration(seconds: 2));
    expect(find.text('مستوى جديد!'), findsOneWidget);
    expect(find.text('المستوى الرابع'), findsOneWidget);
    expect(LevelUpStore.pending, isFalse);
    await tester.tap(find.text('متابعة'));
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));
    expect(find.text('مستوى جديد!'), findsNothing);
    userPoints.value = 0;
  });
}
