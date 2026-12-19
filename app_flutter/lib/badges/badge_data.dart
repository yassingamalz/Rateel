/// Badges data (screen 27, الأوسمة). **MOCK** (owner, 2026-11-27: «Claude
/// decides» the list): there is no backend yet; logged in
/// docs/flutter/SCREENS.md, «Screens running on mock data». Plan and the
/// requirements of every badge: docs/flutter/screens/27-badges.md.
library;

import 'package:flutter/foundation.dart';

import '../gamification/points.dart';

enum BadgeFilter { all, earned, locked }

/// Rank of a medal, as the old app's bronze → diamond (owner, 2026-12-19:
/// «medaglie … oro, bronzo, argento … come il vecchio applicativo»). Each tier
/// has its own metal and shape (`docs/design-assets/badges/tiers/`).
enum BadgeTier {
  bronze('وسام برونزي', 0xFFCD7F32, 0xFF8B4F1E),
  silver('وسام فضي', 0xFFC9CED6, 0xFF5E6673),
  gold('وسام ذهبي', 0xFFF7BC15, 0xFF9A6B00),
  platinum('وسام بلاتيني', 0xFFE5E4E2, 0xFF6E6487),
  diamond('وسام ماسي', 0xFF9FE8FF, 0xFF1F7FA3);

  const BadgeTier(this.label, this.colour, this.colourLight);

  final String label;

  /// Label colour on the dark theme, and on the light (cream) theme.
  final int colour;
  final int colourLight;
}

class BadgeDef {
  const BadgeDef({
    required this.id,
    required this.name,
    required this.description,
    required this.reward,
    required this.total,
    required this.demo,
    required this.tier,
  });

  /// Metal and shape of the medal.
  final BadgeTier tier;

  /// 1…12: medal `assets/ui/badges/m<nn>.webp`.
  final int id;
  final String name;
  final String description;

  /// Points added when the badge is earned, as shown. The owner's choice of
  /// 2026-11-30: the old «5K» and «1K» became 500 (a real 5000 would jump
  /// from level 3 to 8).
  final String reward;

  /// Target of the requirement, and the old mock progress (review aid
  /// `?demo=1`; a new learner starts from 0).
  final int total;
  final int demo;

  int get rewardPoints => int.tryParse(reward) ?? 0;

  String get code => 'm${id.toString().padLeft(2, '0')}';
}

const badges = <BadgeDef>[
  BadgeDef(
    id: 1,
    name: 'بداية الرحلة',
    description: 'أكمل أول 5 دروس',
    reward: '50',
    total: 5,
    demo: 5,
    tier: BadgeTier.bronze,
  ),
  BadgeDef(
    id: 2,
    name: 'خاتم الوحدة',
    description: 'أكمل وحدة كاملة من أي مقرر',
    reward: '100',
    total: 1,
    demo: 1,
    tier: BadgeTier.bronze,
  ),
  BadgeDef(
    id: 3,
    name: 'إتقان التلاوة',
    description: 'أكمل 10 دروس استماع',
    reward: '200',
    total: 10,
    demo: 10,
    tier: BadgeTier.silver,
  ),
  BadgeDef(
    id: 4,
    name: 'خبير المخارج',
    description: 'أكمل مقرر مخارج الحروف',
    reward: '500',
    total: 1,
    demo: 1,
    tier: BadgeTier.gold,
  ),
  BadgeDef(
    id: 5,
    name: 'قارئ متقدم',
    description: 'أتمم 50 درسًا في أساسيات التجويد',
    reward: '500',
    total: 50,
    demo: 34,
    tier: BadgeTier.platinum,
  ),
  BadgeDef(
    id: 6,
    name: 'المواظب',
    description: 'تعلّم 7 أيام متتالية',
    reward: '300',
    total: 7,
    demo: 4,
    tier: BadgeTier.silver,
  ),
  BadgeDef(
    id: 7,
    name: 'متقن الغنة',
    description: 'أجب إجابة صحيحة عن 20 سؤالًا في الغنة',
    reward: '300',
    total: 20,
    demo: 6,
    tier: BadgeTier.silver,
  ),
  BadgeDef(
    id: 8,
    name: 'محترف الأحكام',
    description: 'أكمل مقرر أحكام النون والميم',
    reward: '500',
    total: 1,
    demo: 0,
    tier: BadgeTier.gold,
  ),
  BadgeDef(
    id: 9,
    name: 'صوت جميل',
    description: 'سجّل 10 تلاوات',
    reward: '500',
    total: 10,
    demo: 0,
    tier: BadgeTier.gold,
  ),
  BadgeDef(
    id: 10,
    name: 'متميز في المراجعة',
    description: 'أعد 10 دروس مكتملة',
    reward: '300',
    total: 10,
    demo: 2,
    tier: BadgeTier.silver,
  ),
  BadgeDef(
    id: 11,
    name: 'المتفوق',
    description: 'احصل على علامة كاملة في 5 اختبارات',
    reward: '300',
    total: 5,
    demo: 1,
    tier: BadgeTier.silver,
  ),
  BadgeDef(
    id: 12,
    name: 'سيد التجويد',
    description: 'أكمل جميع المقررات',
    reward: '500',
    total: 12,
    demo: 0,
    tier: BadgeTier.diamond,
  ),
];

/// Progress of every badge by id (0 for a new learner, owner 2026-11-30).
/// Saved with the progress (`ProgressStore`); change it with
/// [setBadgeProgress] so that the reward, the earned count and the saving
/// follow.
final Map<int, int> badgeProgress = {for (final b in badges) b.id: 0};

bool isEarned(BadgeDef b) => (badgeProgress[b.id] ?? 0) >= b.total;

double shareOf(BadgeDef b) =>
    ((badgeProgress[b.id] ?? 0) / b.total).clamp(0.0, 1.0);

/// Number of earned badges: the count bubble of «الإنجازات» in the side rail
/// (E1, owner 2026-11-30).
final earnedBadgeCount = ValueNotifier<int>(0);

/// Called after every change of a badge (the progress store saves).
VoidCallback? onBadgesChanged;

void _recount() => earnedBadgeCount.value = badges.where(isEarned).length;

/// Sets the progress of badge [id]; the first time it reaches its target the
/// reward is added to the points (E2).
void setBadgeProgress(int id, int value) {
  final b = badges.where((e) => e.id == id).firstOrNull;
  if (b == null) return;
  final was = isEarned(b);
  final before = shareOf(b);
  badgeProgress[id] = value.clamp(0, b.total);
  if (!was && isEarned(b)) {
    awardPoints(b.rewardPoints, 'وسام ${b.name}', kind: PointsKind.bonus);
    // Earned away from screen 27: its celebration plays when 27 opens (or at
    // once if it is open), from the progress it had.
    if (!celebrating) {
      badgeCelebrations[id] = before;
      badgeEarned.value = id;
    }
  }
  _recount();
  onBadgesChanged?.call();
}

/// True while screen 27 itself completes a badge (its own celebration).
bool celebrating = false;

/// Badges earned but not celebrated yet on screen 27: id → the share the
/// medal had before (where its fill starts). Saved with the progress.
final Map<int, double> badgeCelebrations = {};

/// Saved form: `{id: progress}`.
Map<String, int> badgesToJson() => {
  for (final e in badgeProgress.entries)
    if (e.value > 0) '${e.key}': e.value,
};

/// Saved form of [badgeCelebrations].
Map<String, double> celebrationsToJson() => {
  for (final e in badgeCelebrations.entries) '${e.key}': e.value,
};

void celebrationsFromJson(Map<String, dynamic> j) {
  badgeCelebrations.clear();
  j.forEach((k, v) {
    final id = int.tryParse(k);
    if (id != null && v is num) badgeCelebrations[id] = v.toDouble();
  });
  if (badgeCelebrations.isNotEmpty) {
    badgeEarned.value = badgeCelebrations.keys.first;
  }
}

void badgesFromJson(Map<String, dynamic> j) {
  for (final b in badges) {
    final v = j['${b.id}'];
    badgeProgress[b.id] = v is num ? v.toInt().clamp(0, b.total) : 0;
  }
  _recount();
}

/// Back to a new learner (settings «إعادة ضبط التقدم»).
void resetBadges() {
  badgesFromJson(const {});
  badgeCelebrations.clear();
  badgeEarned.value = null;
}

/// Review aid `?demo=1`: the old mock progress (4 earned, M05 34/50…).
void loadBadgesDemo() {
  for (final b in badges) {
    badgeProgress[b.id] = b.demo;
  }
  _recount();
}

/// The badge the app has just given (id), played once by the screen: the
/// celebration of the first time. The lessons / tests will set it when the
/// requirement is reached; review aid `?earn=5`.
final ValueNotifier<int?> badgeEarned = ValueNotifier<int?>(null);

/// Medal engravings (owner, 2026-11-27): the medal WITHOUT green in the middle
/// (brown engraving, `std`) is the one to fill, the one WITH the green middle
/// (`green`) is what it becomes: the fill is the green one rising over the
/// brown one. Earned badges show the green one. Review aid `?medals=std` shows
/// the brown one as the finished medal.
String badgeMedalSet = 'green';

/// The finished medal (earned, and the colour of the fill).
String medalAsset(BadgeDef b) => _asset(b, badgeMedalSet == 'green');

/// The medal to fill: the other engraving, as it is before the progress.
String medalStart(BadgeDef b) => _asset(b, badgeMedalSet != 'green');

String _asset(BadgeDef b, bool green) =>
    'assets/ui/badges/${green ? 'green/' : ''}${b.code}.webp';

/// Progress-fill kit (owner, 2026-11-27), trimmed to the medals' box:
/// the padlock closed / open (same box, so the body does not move), and the
/// owner's empty medals and locked medal, kept in the library for later.
const kitPadlock = 'assets/ui/badges/padlock.webp';
const kitPadlockOpen = 'assets/ui/badges/padlock_open.webp';

/// Order of the grid: earned first, then by progress (highest first), then
/// the list order (stable).
///
/// [holdLocked]: a badge being celebrated counts as still locked until the
/// effect ends, so its tile glides to the earned group only then.
List<BadgeDef> orderedBadges(BadgeFilter filter, {int? holdLocked}) {
  bool earned(BadgeDef b) => b.id != holdLocked && isEarned(b);
  final list = [
    for (final b in badges)
      if (filter == BadgeFilter.all ||
          (filter == BadgeFilter.earned) == earned(b))
        b,
  ];
  int rank(BadgeDef b) => earned(b) ? 0 : 1;
  final indexOf = {for (var i = 0; i < badges.length; i++) badges[i].id: i};
  list.sort((a, b) {
    final r = rank(a) - rank(b);
    if (r != 0) return r;
    final s = shareOf(b).compareTo(shareOf(a));
    if (s != 0) return s;
    return indexOf[a.id]! - indexOf[b.id]!;
  });
  return list;
}

/// First badge in progress (the one selected when the screen opens), else the
/// first of the list.
BadgeDef firstInProgress() {
  final all = orderedBadges(BadgeFilter.all);
  return all.firstWhere((b) => !isEarned(b), orElse: () => all.first);
}
