import 'package:flutter/foundation.dart';
import 'package:flutter_local_notifications/flutter_local_notifications.dart';
import 'package:flutter_timezone/flutter_timezone.dart';
import 'package:timezone/data/latest_all.dart' as tzdata;
import 'package:timezone/timezone.dart' as tz;

import '../challenges/challenge_data.dart';
import '../nav/nav_items.dart';
import '../nav/side_nav.dart';
import '../practice/practice_store.dart';
import 'app_settings.dart';
import 'learn_flow.dart';

/// Phone notifications (plan `docs/flutter/screens/notifications.md`, owner's
/// answers on the decision page r3, 2026-11-30): **two** daily reminders,
/// one for the daily practice (31) at the time of the settings (23), one for
/// the challenges of 12 later the same evening; each is skipped on a day its
/// activity is already done. Tapping opens the activity it talks about. Local
/// schedule only (no server); Android only (not on the web, not in tests).
enum ReminderKind { practice, challenges }

/// One planned notification.
@immutable
class PlannedReminder {
  const PlannedReminder(this.kind, this.at, this.title, this.body);

  final ReminderKind kind;
  final DateTime at;
  final String title;
  final String body;

  @override
  String toString() => '$kind $at «$title» «$body»';
}

/// Minutes after midnight of the challenges reminder: 90 minutes after the
/// practice one, at the latest 22:30; a late practice time (after 21:00) puts
/// it 90 minutes before instead.
int challengesMinutes(int practiceMinutes) => practiceMinutes > 21 * 60
    ? practiceMinutes - 90
    : (practiceMinutes + 90).clamp(0, 22 * 60 + 30);

/// The next practice and challenges reminders after [now] (pure, tested).
/// A reminder whose activity is done today, or whose time today has passed,
/// goes to tomorrow (when the activity is open again).
List<PlannedReminder> planReminders({
  required DateTime now,
  required bool enabled,
  required int minutes,
  required bool practiceDoneToday,
  required int streak,
  required int challengesLeft,
  required int challengesTotal,
}) {
  if (!enabled) return const [];
  final today = DateTime(now.year, now.month, now.day);
  DateTime at(int m, bool doneToday) {
    final t = today.add(Duration(minutes: m));
    return (doneToday || !t.isAfter(now)) ? t.add(const Duration(days: 1)) : t;
  }

  final p = at(minutes, practiceDoneToday);
  // Tomorrow the streak counts today's practice (or is broken without it).
  final keep = p.day == now.day ? streak : (practiceDoneToday ? streak : 0);
  final c = at(challengesMinutes(minutes), challengesLeft == 0);
  final left = c.day == now.day ? challengesLeft : challengesTotal;
  final (pt, pb) = _practiceText(keep, p);
  final (ct, cb) = _challengesText(left, c);
  return [
    PlannedReminder(ReminderKind.practice, p, pt, pb),
    PlannedReminder(ReminderKind.challenges, c, ct, cb),
  ];
}

// Texts (owner r3: Claude writes them, shown on the decision page before
// they are final). Rotated by day so they do not repeat every evening.
(String, String) _practiceText(int streak, DateTime day) {
  if (streak > 0) {
    final days = switch (streak) {
      1 => 'يوم واحد',
      2 => 'يومان',
      <= 10 => '$streak أيام',
      _ => '$streak يومًا',
    };
    return ('حافظ على سلسلتك: $days', 'تدريب اليوم يأخذ خمس دقائق فقط.');
  }
  const texts = [
    ('تدريبك اليومي ينتظرك', 'راجع ما تعلمته في دقائق قليلة.'),
    ('وقت التلاوة', 'خطوة صغيرة كل يوم تصنع فرقًا كبيرًا.'),
    ('لنراجع معًا', 'بضع دقائق مع أحكام التجويد اليوم.'),
  ];
  return texts[day.day % texts.length];
}

(String, String) _challengesText(int left, DateTime day) {
  final title = switch (left) {
    1 => 'بقي لك تحدٍّ واحد اليوم',
    2 => 'بقي لك تحديان اليوم',
    >= 3 && <= 10 => 'بقيت لك $left تحديات اليوم',
    _ => 'بقي لك $left تحديًا اليوم',
  };
  const bodies = [
    'أكملها قبل منتصف الليل لتحصل على المكافآت.',
    'كل تحدٍّ يقرّبك من الكأس.',
  ];
  return (title, bodies[day.day % bodies.length]);
}

class Reminders {
  Reminders._();

  static final _plugin = FlutterLocalNotificationsPlugin();
  static bool _ready = false;
  static const _channel = AndroidNotificationDetails(
    'daily_reminders',
    'التذكير اليومي',
    channelDescription: 'تذكير التدريب اليومي والتحديات',
    icon: 'ic_notification',
    importance: Importance.defaultImportance,
    priority: Priority.defaultPriority,
  );

  static bool get supported =>
      !kIsWeb && defaultTargetPlatform == TargetPlatform.android;

  /// Startup (after the stores): plugin, time zone, tap handling, schedule.
  static Future<void> init() async {
    if (!supported) return;
    try {
      tzdata.initializeTimeZones();
      final zone = await FlutterTimezone.getLocalTimezone();
      tz.setLocalLocation(tz.getLocation(zone.identifier));
      await _plugin.initialize(
        settings: const InitializationSettings(
          android: AndroidInitializationSettings('ic_notification'),
        ),
        onDidReceiveNotificationResponse: (r) => _open(r.payload),
      );
      _ready = true;
      final launch = await _plugin.getNotificationAppLaunchDetails();
      if (launch?.didNotificationLaunchApp ?? false) {
        _pendingPayload = launch!.notificationResponse?.payload;
      }
      // The switch of 23 turned on: ask the permission; refused → off.
      AppSettings.reminder.addListener(() async {
        if (AppSettings.reminder.value && !await requestPermission()) {
          AppSettings.reminder.value = false;
        }
      });
      for (final l in <Listenable>[
        AppSettings.reminder,
        AppSettings.reminderMinutes,
        PracticeStore.days,
        challengesDone,
      ]) {
        l.addListener(reschedule);
      }
      await reschedule();
    } catch (_) {
      _ready = false;
    }
  }

  static String? _pendingPayload;

  /// Called once the main screen is up: a notification that started the app
  /// opens its activity now.
  static void openPending() {
    final p = _pendingPayload;
    _pendingPayload = null;
    if (p != null) _open(p);
  }

  static void _open(String? payload) {
    if (payload == ReminderKind.practice.name) {
      SideNavScaffold.goTo.value = practiceSection;
    } else if (payload == ReminderKind.challenges.name) {
      SideNavScaffold.goTo.value = 0;
      LearnFlow.openChallenges.value++;
    }
  }

  /// Android 13+: the system prompt (end of onboarding 30, or the switch of
  /// 23). Returns false when refused; the switch of 23 then turns off.
  static Future<bool> requestPermission() async {
    if (!supported || !_ready) return true;
    try {
      final android = _plugin
          .resolvePlatformSpecificImplementation<
            AndroidFlutterLocalNotificationsPlugin
          >();
      return await android?.requestNotificationsPermission() ?? true;
    } catch (_) {
      return true;
    }
  }

  /// Cancels and plans again both reminders from the current progress.
  static Future<void> reschedule() async {
    if (!_ready) return;
    try {
      await _plugin.cancelAll();
      final plan = planReminders(
        now: DateTime.now(),
        enabled: AppSettings.reminder.value,
        minutes: AppSettings.reminderMinutes.value,
        practiceDoneToday: PracticeStore.doneToday,
        streak: PracticeStore.streak,
        challengesLeft: dailyChallenges.length - challengesDone.value,
        challengesTotal: dailyChallenges.length,
      );
      for (final r in plan) {
        await _plugin.zonedSchedule(
          id: r.kind.index,
          title: r.title,
          body: r.body,
          scheduledDate: tz.TZDateTime.from(r.at, tz.local),
          notificationDetails: const NotificationDetails(android: _channel),
          androidScheduleMode: AndroidScheduleMode.inexactAllowWhileIdle,
          payload: r.kind.name,
        );
      }
    } catch (_) {}
  }
}
