/// Review aids (E3, owner 2026-11-30): the review links (`?earn=`,
/// `?section=`, `?streak=`, …) and the long press that completes a course,
/// unit, lesson or challenge work only in **review builds**:
/// `--dart-define=RATEEL_REVIEW=true` (the review web build and the APK the
/// owner tests, `tools/flutter-review/build-apk.sh`). A build without it (the
/// release APK, `build-apk.sh --store`) ignores them.
library;

/// True in a review build. Not `const` so that the tests can turn it on.
bool reviewBuild = const bool.fromEnvironment('RATEEL_REVIEW');

/// The parameters of a review link; empty outside review builds (on the phone
/// there is no URL anyway).
Map<String, String> get reviewParams =>
    reviewBuild ? Uri.base.queryParameters : const {};
