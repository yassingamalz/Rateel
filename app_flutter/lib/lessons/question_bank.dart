import 'dart:math' as math;

/// One question of the content bank as the app needs it to choose a test
/// (`assets/data/bank/course-<n>.json`, built by `tools/content/build_bank.py`;
/// plan `docs/content/APP-INTEGRATION-PLAN.md`, owner r3).
class BankItem {
  const BankItem({
    required this.id,
    required this.json,
    this.objective,
    this.difficulty,
    this.variantFamily,
    this.approved = false,
  });

  factory BankItem.fromJson(Map<String, dynamic> j) => BankItem(
    id: j['id'] as String,
    json: j,
    objective: j['objective'] as String?,
    difficulty: j['difficulty'] as String?,
    variantFamily: j['variantFamily'] as String?,
    approved: j['status'] == 'owner_approved',
  );

  final String id;

  /// The question in the test schema (`TestContent.parse`).
  final Map<String, dynamic> json;
  final String? objective;
  final String? difficulty;
  final String? variantFamily;

  /// Only approved questions reach the store build (owner r3 C2).
  final bool approved;
}

/// Picks [count] questions for one attempt (owner r3 C4: 10). Rules of
/// `docs/content/CONTENT-HANDOFF.md`: never two of one variant family, spread
/// over objectives and difficulties (round robin), unseen first, then the
/// least recently seen ([lastSeen]: id → attempt number); a small bank allows
/// repeats rather than a short test. Deterministic for a given [random].
List<BankItem> pickQuestions(
  List<BankItem> bank, {
  required int count,
  required Map<String, int> lastSeen,
  required math.Random random,
  bool includeDrafts = false,
}) {
  final all = [
    for (final q in bank)
      if (includeDrafts || q.approved) q,
  ];
  // Unseen questions first (spread and family rules among them); seen ones
  // only fill what is missing.
  final unseen = [
    for (final q in all)
      if (!lastSeen.containsKey(q.id)) q,
  ];
  final first = _pick(unseen, count, lastSeen, random);
  if (first.length >= count) return first;
  final taken = {for (final q in first) q.id};
  final rest = [
    for (final q in all)
      if (!taken.contains(q.id)) q,
  ];
  return [...first, ..._pick(rest, count - first.length, lastSeen, random)];
}

List<BankItem> _pick(
  List<BankItem> source,
  int count,
  Map<String, int> lastSeen,
  math.Random random,
) {
  final pool = [...source]..shuffle(random);
  if (pool.isEmpty) return const [];
  // Freshness first: unseen (−1), then older attempts.
  pool.sort((a, b) => (lastSeen[a.id] ?? -1).compareTo(lastSeen[b.id] ?? -1));
  // Buckets by objective / difficulty, each in freshness order.
  final buckets = <String, List<BankItem>>{};
  for (final q in pool) {
    buckets.putIfAbsent('${q.objective}|${q.difficulty}', () => []).add(q);
  }
  final keys = buckets.keys.toList();
  final picked = <BankItem>[];
  final families = <String>{};
  var progress = true;
  while (picked.length < count && progress) {
    progress = false;
    for (final k in keys) {
      if (picked.length >= count) break;
      final list = buckets[k]!;
      final i = list.indexWhere(
        (q) => q.variantFamily == null || !families.contains(q.variantFamily),
      );
      if (i < 0) continue;
      final q = list.removeAt(i);
      picked.add(q);
      if (q.variantFamily != null) families.add(q.variantFamily!);
      progress = true;
    }
  }
  // Too few distinct families: fill with the freshest left.
  if (picked.length < count) {
    final rest = [for (final l in buckets.values) ...l]
      ..sort((a, b) => (lastSeen[a.id] ?? -1).compareTo(lastSeen[b.id] ?? -1));
    picked.addAll(rest.take(count - picked.length));
  }
  return picked;
}

/// Seen history of the bank (saved by `ProgressStore`): question id → number
/// of the attempt that last showed it; [bankAttempts] counts the attempts.
final bankSeen = <String, int>{};
int bankAttempts = 0;

Map<String, Object> bankHistoryToJson() => {
  'attempts': bankAttempts,
  'seen': Map<String, int>.of(bankSeen),
};

void bankHistoryFromJson(Map<String, dynamic> j) {
  bankSeen.clear();
  final a = j['attempts'];
  bankAttempts = a is num ? a.toInt() : 0;
  final seen = j['seen'];
  if (seen is Map) {
    for (final e in seen.entries) {
      if (e.value is num) bankSeen['${e.key}'] = (e.value as num).toInt();
    }
  }
}

/// Settings «إعادة ضبط التقدم».
void resetBankHistory() {
  bankSeen.clear();
  bankAttempts = 0;
}
