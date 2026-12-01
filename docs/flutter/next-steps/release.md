# Next steps: publication (waiting; the owner works on the screens first)

Everything the app needs, technically, before it goes to the Play Store (and later the App Store). From `BACKLOG.md` and the
technical review of 2026-12-01.

1. **Signing key** kept outside the repo (GitHub Secrets), APK / AAB built by GitHub Actions (owner r2). The Angular key in the
   repo history was a test key (r7) and is never used for Flutter.
2. **Application id**: today `com.novavista.rateel.rateel` (`android/app/build.gradle.kts`); confirm before the first upload,
   it cannot change later. App name, icon, version scheme.
3. **Store build** (`build-apk.sh --store`, no `RATEEL_REVIEW`): never tried on a phone. Check no review link, long press or
   «مسودة» question is reachable.
4. **Privacy policy and Play «data safety»**: notifications, microphone (09), data stays on the device (no account).
5. **Crash reports and basic analytics**: none today (no Crashlytics / Sentry). Choose one; opt-in where needed.
6. **CI**: no `.github/workflows` today. Add: `flutter analyze`, `flutter test` (goldens), build on every PR.
7. **Offline behaviour** of every screen (see `screens.md` E) and audio / video download errors.
8. **Data on the device only**: Android auto-backup of `shared_preferences` as a minimum; accounts and sync only with a backend
   (decision: v1 without accounts, leaderboard 11 hidden or local?).
9. **Final check from the APK itself**: `integration_test` screenshots on a real phone or Firebase Test Lab; frame times measured.
10. **iOS**: the folder exists, never built or tested (needs a Mac or a CI macOS runner and an Apple developer account).
11. Mock data still in the app (`SCREENS.md` «Screens running on mock data»): 11 list, 29 rank, 22 lessons, 07 sections.
