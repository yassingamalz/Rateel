import 'package:flutter_test/flutter_test.dart';
import 'package:rateel/core/reminders.dart';

void main() {
  List<PlannedReminder> plan(
    DateTime now, {
    bool enabled = true,
    int minutes = 20 * 60,
    bool done = false,
    int streak = 0,
    int left = 7,
  }) => planReminders(
    now: now,
    enabled: enabled,
    minutes: minutes,
    practiceDoneToday: done,
    streak: streak,
    challengesLeft: left,
    challengesTotal: 7,
  );

  test(
    'two reminders today, practice at the time of 23, challenges 90 min later',
    () {
      final r = plan(DateTime(2026, 12, 1, 9));
      expect(r.map((e) => e.kind), [
        ReminderKind.practice,
        ReminderKind.challenges,
      ]);
      expect(r[0].at, DateTime(2026, 12, 1, 20));
      expect(r[1].at, DateTime(2026, 12, 1, 21, 30));
      expect(r[1].title, 'بقيت لك 7 تحديات اليوم');
    },
  );

  test('done today or time passed → tomorrow, with tomorrow\'s values', () {
    final r = plan(DateTime(2026, 12, 1, 9), done: true, streak: 3, left: 0);
    expect(r[0].at, DateTime(2026, 12, 2, 20));
    expect(r[0].title, 'حافظ على سلسلتك: 3 أيام');
    expect(r[1].at, DateTime(2026, 12, 2, 21, 30));
    expect(r[1].title, 'بقيت لك 7 تحديات اليوم');
    final late = plan(DateTime(2026, 12, 1, 23), streak: 4);
    expect(late[0].at, DateTime(2026, 12, 2, 20));
    expect(late[0].title, isNot(contains('سلسلتك'))); // streak broken
  });

  test('plurals and late times', () {
    expect(
      plan(DateTime(2026, 12, 1, 9), streak: 1)[0].title,
      'حافظ على سلسلتك: يوم واحد',
    );
    expect(
      plan(DateTime(2026, 12, 1, 9), streak: 2)[0].title,
      'حافظ على سلسلتك: يومان',
    );
    expect(
      plan(DateTime(2026, 12, 1, 9), streak: 12)[0].title,
      'حافظ على سلسلتك: 12 يومًا',
    );
    expect(
      plan(DateTime(2026, 12, 1, 9), left: 1)[1].title,
      'بقي لك تحدٍّ واحد اليوم',
    );
    expect(
      plan(DateTime(2026, 12, 1, 9), left: 2)[1].title,
      'بقي لك تحديان اليوم',
    );
    expect(challengesMinutes(21 * 60 + 30), 20 * 60);
    expect(challengesMinutes(21 * 60), 22 * 60 + 30);
    expect(plan(DateTime(2026, 12, 1, 9), enabled: false), isEmpty);
  });
}
