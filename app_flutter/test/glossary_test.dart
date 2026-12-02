import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/glossary/glossary_screen.dart';

/// Rules glossary (2026-12-02): the data built from the lesson scripts loads,
/// every rule has a title and a unit, the tajweed rules have their colour.
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  test('glossary loads the rules of units 1–10', () async {
    final rules = await loadGlossary();
    expect(rules.length, greaterThanOrEqualTo(50));
    expect(
      rules.every((r) => r.title.isNotEmpty && r.section.isNotEmpty),
      isTrue,
    );
    final ikhfa = rules.firstWhere((r) => r.id == 'U5.L7');
    expect(ikhfa.colour, isNotNull);
    expect(ikhfa.letters.length, 15);
    expect(ikhfa.points, isNotEmpty);
  });
}
