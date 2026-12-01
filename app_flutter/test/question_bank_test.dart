import 'dart:math' as math;

import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/lessons/question_bank.dart';

BankItem q(String id, {String? fam, String obj = 'o1', bool ok = true}) =>
    BankItem(
      id: id,
      json: {'id': id},
      objective: obj,
      variantFamily: fam,
      approved: ok,
    );

void main() {
  test('only approved unless drafts are allowed', () {
    final bank = [q('a'), q('b', ok: false)];
    final r = math.Random(1);
    expect(
      pickQuestions(bank, count: 10, lastSeen: {}, random: r).map((e) => e.id),
      ['a'],
    );
    expect(
      pickQuestions(
        bank,
        count: 10,
        lastSeen: {},
        random: r,
        includeDrafts: true,
      ).length,
      2,
    );
  });

  test('no two of one family while others are left; unseen first', () {
    final bank = [
      q('a1', fam: 'A'),
      q('a2', fam: 'A'),
      q('b1', fam: 'B'),
      q('c1', fam: 'C'),
    ];
    final pick = pickQuestions(
      bank,
      count: 3,
      lastSeen: {},
      random: math.Random(2),
    );
    expect(pick.map((e) => e.variantFamily).toSet().length, 3);
    final fresh = pickQuestions(
      [q('x'), q('y'), q('z')],
      count: 2,
      lastSeen: {'x': 5},
      random: math.Random(3),
    );
    expect(fresh.map((e) => e.id), isNot(contains('x')));
  });

  test('spread over objectives, repeats allowed in a small bank', () {
    final bank = [
      for (var i = 0; i < 6; i++) q('a$i', obj: 'A'),
      q('b0', obj: 'B'),
      q('c0', obj: 'C'),
    ];
    final pick = pickQuestions(
      bank,
      count: 3,
      lastSeen: {},
      random: math.Random(4),
    );
    expect(pick.map((e) => e.objective).toSet(), {'A', 'B', 'C'});
    expect(
      pickQuestions(
        [q('a', fam: 'F'), q('b', fam: 'F')],
        count: 2,
        lastSeen: {},
        random: math.Random(5),
      ).length,
      2,
    );
  });
}
