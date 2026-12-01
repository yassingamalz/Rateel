import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/core/rate_prompt.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// «Rate the app» (2026-12-02): asked once, on the third end card.
void main() {
  test('asks on the third end card, then never again', () async {
    SharedPreferences.setMockInitialValues({});
    await RatePrompt.load();
    expect(RatePrompt.countEnd(), isFalse);
    expect(RatePrompt.countEnd(), isFalse);
    expect(RatePrompt.countEnd(), isTrue);
    RatePrompt.markAsked();
    expect(RatePrompt.countEnd(), isFalse);
    await RatePrompt.load();
    expect(RatePrompt.countEnd(), isFalse);
  });
}
