# Notifications (23 daily reminder, 31 practice, 12 challenges): plan v1 (2026-11-30)

One branch for all the phone notifications (owner, 31 plan Q8). Priority 4 of the decision page (round 2). No new screen:
the only visible parts are the Android notification itself and the permission prompt. Questions N1–N5 for the owner are on the
decision page (round 3, db `plan/r3`); the «suggestion» of each is written here.

## Today
- `AppSettings.reminder` (on by default) and `AppSettings.reminderMinutes` (default 20:00) are **stored only** (23, `_Reminder`).
- 31: the in-app popup (`practice_reminder.dart`) after 1 day without practice, once a day, not on the first day (`PracticeStore`).
- 12: challenges saved with their day, new path at midnight (E2); no notification.

## Proposal
- Packages: `flutter_local_notifications` + `timezone` + `flutter_timezone` (local schedule, no server, no Firebase).
- Android: `POST_NOTIFICATIONS` permission (Android 13+), boot receiver so the schedule survives a restart; **inexact**
  daily alarm (`inexactAllowWhileIdle`: no «exact alarm» permission, may arrive a few minutes late).
- **N1 One notification a day at most** (suggestion), at the time of 23. Its text is picked when the app reschedules it
  (each start, each finished practice / challenge, each change in 23), by the situation:
  1. practice of today not done and a streak to keep → «لا تفقد سلسلتك: N يوم 🔥» / «تدريبك اليومي ينتظرك»;
  2. practice done, challenges of 12 left → «بقيت لك X تحديات اليوم»;
  3. everything done today → no notification today (the next one is tomorrow).
- **N2 When the permission is asked** (suggestion): at the end of onboarding 30 (after the goal page), with one line of
  explanation before the system prompt; if refused, the 23 switch shows «off» and asks again when turned on.
- **N3 Tap opens** (suggestion): the daily practice 31 (case 1), the challenges 12 (case 2).
- **N4 Texts**: Arabic, short, no guilt; three variants per case rotated (to write and show to the owner with the plan).
- **N5 Small icon**: Android needs a white silhouette; suggestion: the owner's flat book glyph (`assets/ui/glyphs/flat/book.webp`,
  already white on transparent) converted to the Android drawable, until a dedicated app silhouette exists.
- Web / review build: no notifications (the plugin is Android-only here); `?notif=` review link shows the next scheduled text.
- Tests: unit tests for the choice of the text / day (pure function on dates and progress), no plugin in tests.
- Phone check by the owner (APK): permission, a notification at a time set 2 minutes ahead, tap opens the right screen, off in 23.
