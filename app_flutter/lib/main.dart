import 'package:flutter/foundation.dart' show kReleaseMode;
import 'package:flutter/scheduler.dart' show timeDilation;
import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

import 'badges/badge_data.dart';
import 'badges/badges_screen.dart' show CertificatesScreen;
import 'achievements/achievement_data.dart';
import 'achievements/achievements_flow.dart';
import 'achievements/achievements_screen.dart';
import 'achievements/level_screen.dart';
import 'gamification/level_up.dart';
import 'gamification/points.dart';
import 'gamification/progress_rewards.dart';
import 'challenges/challenge_data.dart';
import 'coming_soon/coming_soon_screen.dart';
import 'core/app_settings.dart';
import 'core/phone_frame.dart';
import 'core/progress_store.dart';
import 'core/user_profile.dart';
import 'practice/practice_screen.dart';
import 'practice/mistakes_store.dart';
import 'certificates/certificate_store.dart';
import 'practice/practice_session.dart';
import 'practice/practice_store.dart';
import 'help/help_store.dart';
import 'onboarding/onboarding_screen.dart';
import 'onboarding/placement.dart';
import 'courses/course_card.dart' show courseLockLight;
import 'courses/course_data.dart';
import 'core/learn_flow.dart';
import 'nav/nav_items.dart';
import 'nav/side_nav.dart';
import 'settings/settings_screen.dart';
import 'splash/startup_screen.dart';
import 'leaderboard/leaderboard_screen.dart';
import 'screens/section_placeholder.dart';
import 'theme/rateel_theme.dart';
import 'lessons/lesson_end.dart';
import 'lessons/lesson_data.dart';
import 'lessons/lesson_page.dart';
import 'lessons/listening_lesson_page.dart';
import 'lessons/reading_lesson_page.dart';
import 'lessons/test_data.dart' show shuffleTestOptions;
import 'lessons/recitation_lesson_page.dart';
import 'lessons/recitation_recorder.dart';
import 'lessons/test_lesson_page.dart';
import 'lessons/video_lesson_page.dart';
import 'units/unit_data.dart';
import 'core/rate_prompt.dart';
import 'core/review.dart';
import 'core/reminders.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  // Review aid: `?slow=10` (web) plays every animation 10× slower.
  final slow = double.tryParse(reviewParams['slow'] ?? '');
  if (slow != null && slow > 0) timeDilation = slow;
  // Image weight study (BACKLOG): `?imgLog=1` in a profile / debug build logs
  // every painted image with its decoded and its on-screen size (pixels).
  if (!kReleaseMode && reviewParams['imgLog'] == '1') {
    debugOnPaintImage = (i) => debugPrint(
      'IMG|${i.source}|${i.imageSize.width.round()}x'
      '${i.imageSize.height.round()}|${i.displaySize.width.round()}x'
      '${i.displaySize.height.round()}',
    );
  }
  // Review aid: `?complete=0` plays the completion of course 0 on start
  // (the lesson flow sets this when screens 05–07 exist).
  courseCompleted.value = int.tryParse(
    reviewParams['complete'] ?? '',
  );
  // Review aid: `?cards=classic|green|gold|abstract|emblem` switches the card style.
  shortPathReady = () => shortPathHasVideos() || reviewParams['short'] == '1';
  // Review aids (map 03): `?coursesDone=0,15` marks courses done by their
  // keys, `?short=1` opens the short path without its videos.
  for (final k in (reviewParams['coursesDone'] ?? '').split(',')) {
    final i = courseAt(int.tryParse(k) ?? -1);
    if (i >= 0) {
      coursesProgress
        ..complete(i)
        ..bars[i] = 1;
    }
  }
  final cards = reviewParams['cards'];
  if (cards != null) cardArtSet = cards == 'classic' ? null : cards;
  // Review aids (screen 05): `?units=0` opens the units of course 0,
  // `?unit=2` makes unit 2 the one in progress, `?completeUnit=0` plays the
  // completion of unit 0 on start.
  LearnFlow.startUnits = int.tryParse(reviewParams['units'] ?? '');
  final startUnit = int.tryParse(reviewParams['unit'] ?? '');
  if (LearnFlow.startUnits != null && startUnit != null) {
    unitsProgressOf(LearnFlow.startUnits!).current = startUnit;
  }
  lockSize =
      double.tryParse(reviewParams['lock'] ?? '') ?? lockSize;
  unitCompleted.value = int.tryParse(
    reviewParams['completeUnit'] ?? '',
  );
  // Review aids (screen 06): `?lessons=0,1` opens the lessons of unit 1 of
  // course 0 (its units screen below it), `?lessonDone=2` marks 2 lessons
  // done, `?completeLesson=2` plays the completion of lesson 2 on start,
  // `?origScale=1.35` tries another card scale.
  final lp = (reviewParams['lessons'] ?? '').split(',');
  if (lp.length == 2) {
    final c = int.tryParse(lp[0]);
    final u = int.tryParse(lp[1]);
    if (c != null && u != null && u < unitsOf(c).length) {
      LearnFlow.startUnits ??= c;
      LearnFlow.startLessons = (c, u);
      final up = unitsProgressOf(c);
      if (startUnit == null) up.current = u;
      final done = int.tryParse(reviewParams['lessonDone'] ?? '');
      if (done != null) {
        final id = unitsOf(c)[u].id;
        setLessonsDone(id, done);
        if (u == up.current) up.progress[u] = unitShareFromLessons(id);
      }
    }
  }
  // Review aid (screen 02): `?steps=16` steps in the placeholder lesson.
  placeholderSteps =
      int.tryParse(reviewParams['steps'] ?? '') ?? placeholderSteps;
  startCompleteLesson = int.tryParse(
    reviewParams['completeLesson'] ?? '',
  );
  // Review aids (screen 07): `?openLesson=0` opens that lesson on start,
  // `?video=demo|none`, `?videoAt=0.37`.
  startOpenLesson = int.tryParse(reviewParams['openLesson'] ?? '');
  videoMode = reviewParams['video'];
  videoStartAt =
      double.tryParse(reviewParams['videoAt'] ?? '') ?? 0;
  lessonLockPos = reviewParams['lessonLock'] ?? lessonLockPos;
  courseLockLight = reviewParams['courseLock'] ?? courseLockLight;
  lessonLockColor =
      reviewParams['lessonLockColor'] ?? lessonLockColor;
  origScale =
      double.tryParse(reviewParams['origScale'] ?? '') ?? origScale;
  // Review aids (screen 08): `?readTheme=light`, `?verse=3`, `?rules=1`,
  // `?fontMenu=1` (with `?lessons=0,1&openLesson=0`).
  final q = reviewParams;
  readingStartLight = q['readTheme'] == 'light';
  readingStartVerse = int.tryParse(q['verse'] ?? '') ?? 0;
  readingStartRules = q['rules'] == '1';
  readingStartFontMenu = q['fontMenu'] == '1';
  // Review aids (screen 10): `?testQ=4&testPick=1&testState=ok|ko|partial|
  // streak|results|fail|details`, `?testRight=6` (with `?lessons=0,<unit>&openLesson=0`).
  testStartQuestion = int.tryParse(q['testQ'] ?? '') ?? 0;
  testStartPick = [
    for (final s in (q['testPick'] ?? '').split(','))
      if (int.tryParse(s) != null) int.parse(s),
  ];
  testStartState = q['testState'];
  testStartRight = int.tryParse(q['testRight'] ?? '');
  // Options in the authored order while a review link drives the test (r8).
  if (q.containsKey('testQ') ||
      q.containsKey('testPick') ||
      q.containsKey('testState')) {
    shuffleTestOptions = false;
  }
  // Review aids (screen 22): `?listenQ=2&listenPick=0&listenState=ok|ko`,
  // `?listenAt=0.4` (with `?lessons=2,1&openLesson=0`).
  listenStartQuestion = int.tryParse(q['listenQ'] ?? '') ?? 0;
  listenStartPick = int.tryParse(q['listenPick'] ?? '');
  listenStartState = q['listenState'];
  listenStartAt = double.tryParse(q['listenAt'] ?? '');
  listenLogAudio = q['logAudio'] == '1';
  listenPlayPos = q['playPos'] ?? listenPlayPos;
  listenLitAll = q['litAll'] == '1';
  listenWordLight = q['wordLight'] ?? listenWordLight;
  listenHeaderV = q['headerV'] ?? listenHeaderV;
  // Review aid (screen 24): `?end=3|2|1` opens the end-of-lesson card with
  // that many stars as soon as a lesson opens (with `?lessons=…&openLesson=…`).
  lessonEndReview = int.tryParse(q['end'] ?? '');
  // Review aids (screen 12): `?challenges=1` opens the daily challenges,
  // `?chalDone=3` marks 3 challenges done, `?streak=4` sets the streak.
  LearnFlow.startChallenges = q['challenges'] == '1';
  challengesDone.value = int.tryParse(q['chalDone'] ?? '') ?? 0;
  dailyStreak.value = int.tryParse(q['streak'] ?? '') ?? 0;
  // Review aid (screen 11): `?section=3` opens the leaderboard on start.
  SideNavScaffold.startSection =
      int.tryParse(reviewParams['section'] ?? '') ?? 0;
  // Review aids (screen 13): `?section=4` opens the achievements,
  // `?achTab=badges|points|collection`, `?points=950` sets the points,
  // `?pointsTo=950` sets them once open (plays the level-up), `?level=3` opens
  // the level page.
  // Review aid (E2): `?demo=1` loads the old mock (511 points and the
  // Angular ledger, 4 badges earned, M05 34/50…); a new learner starts at 0.
  if (q['demo'] == '1') {
    loadPointsDemo();
    loadBadgesDemo();
    loadAchievementsDemo();
  }
  // Review aid (level-up, 2026-12-02): `?levelUp=1` celebrates the current
  // level once on the lessons page (with `?points=950&lessons=0,0`).
  LevelUpStore.force = q['levelUp'] == '1';
  final startPoints = int.tryParse(q['points'] ?? '');
  if (startPoints != null) debugSetPoints(startPoints);
  AchievementsScreen.startTab = q['achTab'];
  AchievementsScreen.pointsTo = int.tryParse(q['pointsTo'] ?? '');
  LevelScreen.startLevel = int.tryParse(q['level'] ?? '');
  // Review aids (screen 27): `?section=4&achTab=badges` opens the badges, `?earn=5` plays
  // the celebration of badge 5 once the screen is open, `?medals=green` tries
  // the dark-green engraving of the medals.
  // Review aid (screen 29): `?profile=1` opens the profile (settings section).
  if (q['profile'] == '1') {
    SideNavScaffold.startSection = settingsSection;
    SettingsScreen.showProfile.value = true;
  }
  // Review aid (about page, 2026-12-02): `?about=1` opens it.
  if (q['about'] == '1') {
    SideNavScaffold.startSection = settingsSection;
    SettingsScreen.showAbout.value = true;
  }
  // Review aids (screen 30): `?onboarding=1` opens the first start,
  // `?step=b|c`, `?emblemL=none|green|dark` (light emblem fill).
  onboardingStartStep = q['step'];
  Placement.reviewStep = q['placement'];
  Placement.reviewKnown = int.tryParse(q['placementKnown'] ?? '') ?? 2;
  onboardingEmblemLight = q['emblemL'] ?? onboardingEmblemLight;
  onboardingCorner = q['corner'] ?? onboardingCorner;
  onboardingLightDecor = q['lightDecor'] ?? onboardingLightDecor;
  practiceStartPart = int.tryParse(q['practicePart'] ?? '') ?? 0;
  practiceSeedMistakes = int.tryParse(q['mistakes'] ?? '') ?? 0;
  // Review aid (certificates, 2026-12-02): `?section=5&certs=0,12`.
  CertificateStore.forced = {
    for (final s in (q['certs'] ?? '').split(','))
      if (int.tryParse(s) != null) int.parse(s),
  };
  // Review aids (screen 09): `?reciteVerse=2`, `?reciteState=recording|
  // recorded|denied|playing|all` (fake microphone), `?reciteAt=0.4`, with
  // `?lessons=1,3&openLesson=0`; `?fakeMic=1` records without a microphone.
  reciteStartVerse = int.tryParse(q['reciteVerse'] ?? '') ?? 0;
  reciteStartState = q['reciteState'];
  reciteStartAt = double.tryParse(q['reciteAt'] ?? '');
  if (reciteStartState != null || q['fakeMic'] == '1') {
    recitationRecorderFactory = FakeRecorder.new;
  }
  // Review aids (screen 28): `?help=1` opens the help of the lesson every
  // time (nothing saved), `?helpPage=n` on page n.
  HelpStore.force = q['help'] == '1';
  // Review aid (rate the app, 2026-12-02): `?rate=1&end=3` asks on the end card.
  RatePrompt.force = q['rate'] == '1';
  HelpStore.startPage = int.tryParse(q['helpPage'] ?? '') ?? 0;
  final earn = int.tryParse(q['earn'] ?? '');
  if (earn != null) badgeEarned.value = earn;
  badgeMedalSet = q['medals'] ?? badgeMedalSet;
  // Landscape is the main orientation (owner, 2026-11-20).
  await SystemChrome.setPreferredOrientations([
    DeviceOrientation.landscapeLeft,
    DeviceOrientation.landscapeRight,
  ]);
  await SystemChrome.setEnabledSystemUIMode(SystemUiMode.immersiveSticky);
  runApp(const RateelApp());
}

Future<void> _initialize(BuildContext context) async {
  // Warm the images used by the first course header while the logo is visible.
  // A failed decode can be retried before settings listeners are installed.
  await Future.wait([
    for (final name in ['mosque', 'corner_glow_left', 'corner_glow_right'])
      _loadHeaderImage(context, 'assets/ui/decor/$name.webp'),
  ]);
  await AppSettings.load();
  // Review aid: `?theme=light` starts in the light theme.
  if (reviewParams['theme'] == 'light') {
    AppSettings.light.value = true;
  }
  // The learner's progress saved on the device (before the courses screen).
  await ProgressStore.load();
  // The profile of the first start (screen 30): decides whether the
  // onboarding opens after the splash.
  await UserProfile.load();
  await PracticeStore.load();
  await MistakesStore.load();
  // Level-up celebration: the last level celebrated (after the points).
  await LevelUpStore.load();
  await CertificateStore.load();
  // Daily challenges of another day (or `?today=`): a new path.
  syncChallengeDay();
  // Badges and achievements follow the progress (streak loaded now).
  updateRewardsFromProgress();
  await HelpStore.load();
  await RatePrompt.load();
  // Phone reminders of the practice (31) and the challenges (12), r3.
  await Reminders.init();
  // Review aid (screen 23): `?textScale=1.2` tries the text size setting.
  final ts = double.tryParse(reviewParams['textScale'] ?? '');
  if (ts != null) AppSettings.textScale.value = ts;
}

Future<void> _loadHeaderImage(BuildContext context, String asset) async {
  Object? failure;
  await precacheImage(
    AssetImage(asset),
    context,
    onError: (error, _) => failure = error,
  );
  if (failure != null) throw StateError('Cannot load $asset: $failure');
}

class RateelApp extends StatelessWidget {
  const RateelApp({super.key, this.initialize = _initialize});

  final Future<void> Function(BuildContext) initialize;

  @override
  Widget build(BuildContext context) {
    return ValueListenableBuilder<ThemeMode>(
      valueListenable: themeMode,
      builder: (context, mode, _) => MaterialApp(
        title: 'رتّل',
        debugShowCheckedModeBanner: false,
        theme: rateelLightTheme(),
        darkTheme: rateelDarkTheme(),
        themeMode: mode,
        locale: const Locale('ar'),
        // Text keeps its designed size (in u) whatever the phone's text zoom
        // (owner, 2026-11-21): the system scale would break the proportions
        // between text and cards/ornaments. A text-size option will live in the
        // app's settings and scale the text proportionally.
        // Settings «حجم الخط» (screen 23) scales the app's own text, 90–110%.
        builder: (context, child) => ValueListenableBuilder<double>(
          valueListenable: AppSettings.textScale,
          builder: (context, scale, _) => MediaQuery(
            data: MediaQuery.of(context)
                .copyWith(textScaler: TextScaler.linear(scale)),
            child: Directionality(
              textDirection: TextDirection.rtl,
              // Tablets: the phone's shape, centred (owner r6).
              child: PhoneFrame(child: child!),
            ),
          ),
        ),
        home: StartupScreen(initialize: initialize, child: const _Root()),
      ),
    );
  }
}

/// First start (screen 30) until it is completed, then the app.
class _Root extends StatefulWidget {
  const _Root();

  @override
  State<_Root> createState() => _RootState();
}

class _RootState extends State<_Root> {
  late bool _onboarding = UserProfile.review || !UserProfile.onboarded.value;

  // Back to the front after midnight: today's challenges start again (E2).
  // Leaving or coming back plans the phone reminders again (r3).
  final _life = AppLifecycleListener(
    onResume: () {
      syncChallengeDay();
      Reminders.reschedule();
    },
    onPause: Reminders.reschedule,
  );

  @override
  void initState() {
    super.initState();
    // A notification that started the app opens its activity.
    if (!_onboarding) {
      WidgetsBinding.instance.addPostFrameCallback(
        (_) => Reminders.openPending(),
      );
    }
  }

  /// End of the first start (owner r3: the permission is asked here, after
  /// the daily goal). Refused: the reminder switch of 23 turns off.
  Future<void> _onboarded() async {
    setState(() => _onboarding = false);
    if (UserProfile.review) return;
    // Intermediate / advanced: the suggested course opens beside the path.
    final s = Placement.applied
        ? null // the placement test already opened the known courses
        : suggestedCourseFor(UserProfile.level.value);
    if (s != null && !coursesProgress.isDone(s)) {
      coursesProgress.suggested = s;
      ProgressStore.save();
    }
    if (!await Reminders.requestPermission()) {
      AppSettings.reminder.value = false;
    }
  }

  @override
  void dispose() {
    _life.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => AnimatedSwitcher(
    duration: const Duration(milliseconds: 450),
    child: _onboarding
        ? OnboardingScreen(
            key: const ValueKey('onboarding'),
            onDone: _onboarded,
          )
        : const _Home(key: ValueKey('home')),
  );
}

class _Home extends StatelessWidget {
  const _Home({super.key});

  @override
  Widget build(BuildContext context) => Scaffold(
    body: SideNavScaffold(
      builder: (context, selected) => switch (selected) {
        0 => const LearnFlow(),
        3 => const LeaderboardScreen(),
        4 => const AchievementsFlow(),
        practiceSection => const PracticeScreen(),
        // Sections not built yet: coming soon (screen 14, as Angular).
        // «الشهادات» (2026-12-02): the certificates; «القرآن» still 14.
        5 => const CertificatesScreen(),
        1 => const ComingSoonScreen(),
        settingsSection => const SettingsScreen(),
        _ => SectionPlaceholder(index: selected),
      },
    ),
  );
}
