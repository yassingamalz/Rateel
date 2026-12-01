import 'dart:math' as math;

import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/lessons/test_data.dart';

// Owner, decision page r8: the choices come in a new order each attempt,
// the right answer is still marked by its id.
void main() {
  Map<String, dynamic> data() => {
    'questions': [
      {
        'id': 'q1',
        'type': 'singleChoice',
        'text': 'س',
        'options': [
          for (var i = 1; i <= 4; i++) {'id': '$i', 'text': 'خيار $i'},
        ],
        'correctAnswer': '1',
      },
      {'id': 'q2', 'type': 'trueFalse', 'text': 'ص', 'correctAnswer': true},
    ],
  };

  test('options keep the authored order without a random', () {
    final t = TestContent.parse(data())!;
    expect(
      [for (final o in t.questions[0].options) o.id],
      ['1', '2', '3', '4'],
    );
  });

  test('options are shuffled with a random, ids and answer kept', () {
    final orders = <String>{};
    for (var seed = 0; seed < 20; seed++) {
      final t = TestContent.parse(data(), shuffle: math.Random(seed))!;
      final ids = [for (final o in t.questions[0].options) o.id];
      expect(ids.toSet(), {'1', '2', '3', '4'});
      expect(t.questions[0].correct, ['1']);
      orders.add(ids.join());
      // True / false stays «صحيح» then «خطأ».
      expect([for (final o in t.questions[1].options) o.id], ['true', 'false']);
    }
    expect(orders.length, greaterThan(5));
  });
}
