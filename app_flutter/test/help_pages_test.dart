import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:rateel/help/lesson_help.dart';
import 'package:rateel/help/lesson_help_pages.dart';

/// Screen 28 on 07 / 10 / 22 / 31 (owner r5): on phone sizes every card
/// stays on screen and the two cards of a page never overlap each other or
/// the other tip's outline.
void main() {
  final pages = <String, HelpPages>{
    'video': videoHelpPages,
    'test': testHelpPages(10),
    'listen rule': listenHelpPages(rule: true),
    'listen quiz': listenHelpPages(),
    'practice': listenHelpPages(practice: true),
  };
  for (final size in const [Size(884, 411), Size(915, 412), Size(800, 400)]) {
    final u = size.height / 100;
    final screen = Offset.zero & size;
    pages.forEach((name, build) {
      test('$name at ${size.width.toInt()}×${size.height.toInt()}', () {
        for (final page in build(size, u)) {
          for (final tip in page) {
            expect(screen.contains(tip.card.topLeft), isTrue);
            expect(screen.contains(tip.card.bottomRight), isTrue);
          }
          for (var i = 0; i < page.length; i++) {
            for (var j = 0; j < page.length; j++) {
              if (i == j) continue;
              expect(page[i].card.overlaps(page[j].card), isFalse);
              expect(page[i].card.overlaps(page[j].target), isFalse);
            }
          }
        }
      });
    });
  }
}
