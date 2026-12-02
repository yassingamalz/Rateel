import 'listening_data.dart';
import 'test_data.dart';

/// One part of the daily practice session (screen 31): a lesson page (22
/// listening, 10 test) runs with injected content inside the session's one
/// progress (`offset` + its own steps of `total`), skips its own end card and
/// results, and writes its outcome here.
class PracticePart {
  PracticePart({
    required this.offset,
    required this.total,
    required this.title,
    this.listen,
    this.test,
  });

  final int offset;
  final int total;

  /// Header title of the part.
  final String title;
  final ListenContent? listen;
  final TestContent? test;

  int right = 0;
  int count = 0;
  int points = 0;

  /// Question id → answered right (the placement test reads it per course).
  final results = <String, bool>{};

  /// Wrong answers go to the mistakes review of 31 (off for the placement
  /// test: its questions are of courses not studied yet).
  bool keepMistakes = true;

  /// Points, stars and streaks shown (off for the placement test, owner
  /// 2026-12-02: «non devono avere delle stelle»).
  bool scored = true;

  /// Right / wrong shown after each answer (off for the placement test,
  /// owner 2026-12-02: «non deve mostrare giusto o sbagliato finché non
  /// finisce»): the answer is kept and the next question opens.
  bool reveal = true;
}
