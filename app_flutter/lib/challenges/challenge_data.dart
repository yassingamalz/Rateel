import 'package:material_ui/material_ui.dart';

import '../gamification/points.dart';
import '../practice/practice_store.dart' show PracticeStore;

/// Screen 12, daily challenges: **mock data** (logged in docs/flutter/SCREENS.md,
/// «Screens running on mock data»), the list of the Angular original
/// (`daily-challenges.service.ts`): seven challenges done in order, the last
/// one (the trophy) worth 100 and acting as the final bonus (owner Q4).
///
/// Saved on the device with the day they belong to (E2, owner 2026-11-30):
/// the path starts again at midnight ([syncChallengeDay]); a completed
/// challenge adds its points. The streak is the daily practice's
/// (`PracticeStore`, owner 2026-11-28). Still to wire (owner, 2026-11-25,
/// Q3): the lesson and recitation challenges completed by their activity.
enum ChallengeKind { lesson, practice, recitation, trophy }

class Challenge {
  const Challenge(this.kind, this.points);

  final ChallengeKind kind;
  final int points;

  /// Cream glyph of the tile (owner's icon collection, green-line variants;
  /// microphone and trophy from the shared library).
  String get icon => switch (kind) {
    ChallengeKind.lesson => 'assets/ui/icons/document_01.webp',
    ChallengeKind.practice => 'assets/ui/coming_soon/glyph_headphones.webp',
    ChallengeKind.recitation => 'assets/ui/icons/quran_rehal_01.webp',
    ChallengeKind.trophy => 'assets/ui/icons/trophy_cream_01.webp',
  };
}

const dailyChallenges = <Challenge>[
  Challenge(ChallengeKind.lesson, 50),
  Challenge(ChallengeKind.practice, 50),
  Challenge(ChallengeKind.recitation, 50),
  Challenge(ChallengeKind.lesson, 50),
  Challenge(ChallengeKind.practice, 50),
  Challenge(ChallengeKind.recitation, 50),
  Challenge(ChallengeKind.trophy, 100),
];

/// Challenges completed today, in order (0 = only the first one is open).
final challengesDone = ValueNotifier<int>(0);

/// Day of [challengesDone] (`yyyy-mm-dd`); another day means a new path.
String? challengesDay;

/// Called after every change of the challenges (the progress store saves).
VoidCallback? onChallengesChanged;

/// The app's streak: days in a row with a completed daily practice (owner,
/// 2026-11-28: one streak for the whole app). Set by `PracticeStore`.
final dailyStreak = ValueNotifier<int>(0);

/// Starts a new path when the day has changed (midnight, or the app opened on
/// another day). Called at start, when screen 12 opens, when the app comes
/// back to the front and before a challenge is completed.
void syncChallengeDay() {
  final today = PracticeStore.key(PracticeStore.today);
  if (challengesDay == today) return;
  final reset = challengesDay != null && challengesDone.value != 0;
  challengesDay = today;
  if (reset) challengesDone.value = 0;
  onChallengesChanged?.call();
}

/// Points of a challenge in the ledger (26).
const challengeTitle = 'إكمال تحدٍّ يومي';
const challengesAllTitle = 'إتمام تحديات اليوم';

/// Marks the open challenge as completed and adds its points.
void completeOpenChallenge() {
  syncChallengeDay();
  final i = challengesDone.value;
  if (i >= dailyChallenges.length) return;
  challengesDone.value = i + 1;
  final c = dailyChallenges[i];
  awardPoints(
    c.points,
    c.kind == ChallengeKind.trophy ? challengesAllTitle : challengeTitle,
    source: ActivitySource.challenge,
  );
  onChallengesChanged?.call();
}

Map<String, Object?> challengesToJson() => {
  'day': challengesDay,
  'done': challengesDone.value,
};

void challengesFromJson(Map<String, dynamic> j) {
  final d = j['day'];
  final n = j['done'];
  challengesDay = d is String && DateTime.tryParse(d) != null ? d : null;
  challengesDone.value = n is num
      ? n.toInt().clamp(0, dailyChallenges.length)
      : 0;
  syncChallengeDay();
}

/// Back to a new learner (settings «إعادة ضبط التقدم»).
void resetChallenges() {
  challengesDone.value = 0;
  challengesDay = null;
}
