import 'dart:async';
import 'dart:math' as math;

import 'package:audioplayers/audioplayers.dart';
import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:material_ui/material_ui.dart';

import '../core/reciter_audio.dart';
import '../core/haptics.dart';
import '../core/sounds.dart';
import '../gamification/points.dart';
import '../gamification/progress_rewards.dart' show countRecording;
import '../help/help_store.dart';
import '../help/lesson_help.dart';
import '../help/recitation_help.dart';
import '../theme/rateel_theme.dart';
import 'lesson_data.dart';
import 'lesson_decor.dart';
import 'lesson_end.dart';
import 'lesson_shell.dart';
import 'lesson_widgets.dart';
import 'listening_data.dart';
import 'listening_lesson_page.dart' show HarakatDots;
import 'reading_data.dart' show readingLight, TajweedColors;
import 'reading_lesson_page.dart' show readingStartLight, ReadMetrics;
import 'recitation_data.dart';
import 'recitation_recorder.dart';

/// Review aids (screen 09), with `?lessons=1,3&openLesson=0`:
/// `?reciteVerse=2` opens ayah 2 (0-based); `?reciteState=recording|
/// recorded|denied|playing|all` shows that state with a fake microphone
/// (`all` = every ayah recorded, on the last one); `?reciteAt=0.4` lights the
/// word recited at 40% of the ayah (no audio).
int reciteStartVerse = 0;
String? reciteStartState;
double? reciteStartAt;

/// Microphone used by new pages (tests and review links inject a fake one).
RecitationRecorder Function() recitationRecorderFactory = MicRecorder.new;

/// Geometry of screen 09 in u (1% of the screen height), measured on
/// `screens/09-recitation/reference-dark.webp` (1842×854, u = 8.54 px).
/// x from the screen edges; the header is the 08/22 header (book emblem,
/// title, line with the diamond, as 22 «g»), so the card starts 2.5u lower
/// than in the reference (which has no title).
class ReciteMetrics {
  ReciteMetrics._();
  static HeaderSpec get header => HeaderSpec(
    archW: ReadMetrics.archW,
    archH: ReadMetrics.archH,
    archTop: ReadMetrics.archTop,
    archClipDx: ReadMetrics.archClipDx,
    mosqueDx: ReadMetrics.mosqueDx,
    mosqueTop: ReadMetrics.mosqueTop,
    mosqueW: ReadMetrics.mosqueW,
    crescentDx: ReadMetrics.crescentDx,
    crescentTop: ReadMetrics.crescentTop,
    crescentH: ReadMetrics.crescentH,
    starDx: ReadMetrics.starDx,
    starTop: ReadMetrics.starTop,
    starH: ReadMetrics.starH,
    titleCentre: 17.0,
    titleSize: 6.6,
    dividerTop: 24.9,
    dividerW: 56.0,
    dividerDiamond: 1.3,
    book: true,
    // 08 book (critic v1: the 11.4u book read too small next to the reference).
    bookW: ReadMetrics.bookW,
    bookH: ReadMetrics.bookH,
    bookTop: ReadMetrics.bookTop,
  );

  // Verse card: reference x 190–1673 px (left 22.2u, right 19.8u).
  static const cardLeft = 22.2;
  static const cardRight = 19.8;
  static const cardTop = 27.6;
  static const cardBottom = 58.4;
  static const cardRadius = 3.6;
  static const bandTop = 17.0; // lattice band, from the card top
  // Badge: reference lobed star 140×121 px around (1579, 300).
  static const badgeRight = 11.4; // card right edge → badge centre
  static const badgeCy = 10.0; // from the card top
  static const badgeH = 12.4;
  static const verseCy = 11.0; // from the card top
  static const verseSize = 9.2;
  static const verseSide = 17.0;
  static const dotsCy = 24.2; // from the card top (reference 0.75 of the card; clear of the underlines)
  static const dot = 2.8;
  static const dotPitch = 5.4;

  // Side tab «٢ ‹» (next ayah): reference x 0–123, y 243–481 px.
  static const tabW = 14.4;
  static const tabInset = 1.0; // card top → tab top
  static const tabH = 28.0;
  static const tabRadius = 3.4;
  static const tabBadge = 9.4;
  static const tabBadgeCy = 8.6; // from the tab top
  static const tabChevCy = 19.6;

  // Instruction / audio cards: reference y 529–653 px, gap 37 px.
  static const boxTop = 61.9;
  static const boxH = 14.5;
  static const boxGap = 4.3;
  static const discD = 10.4; // reference Ø 90 px
  static const discRight = 10.8; // card right edge → disc centre
  static const textRight = 18.8; // card right edge → text
  static const text = 3.6;

  // Bottom row: «ابدأ القراءة» 722–1104 × 700–792 px; lines at y 746.
  static const pillW = 44.7;
  static const pillH = 10.8;
  static const pillCy = 87.3;
  static const pillText = 4.4;
  static const lineGap = 3.4; // pill edge → line
  static const lineLen = 23.8;
  static const lineDiamond = 8.4; // line inner end → diamond centre
  // Moon: centre (89, 738) px, Ø 82 px.
  static const moonCx = 10.4;
  static const moonCy = 86.4;
  static const moonD = 9.6;
  // «التالي» of the help (28), bottom right: clear of the main pill.
  static const helpNextRight = 7.0;
}

Route<bool> recitationLessonRoute(
  Lesson lesson,
  int index,
  int count, {
  bool completed = false,
}) => lessonRoute<bool>(
  (context) => RecitationLessonPage(lesson: lesson, completed: completed),
);

/// What the audio cards are doing.
enum _Audio { none, reciter, mine, compare }

/// State of the microphone card on the current ayah.
enum _Mic { idle, starting, recording, denied, error }

/// Screen 09, practice lesson «recitation» (owner, 2026-11-28): the student
/// reads each ayah aloud and records it, listens to the reciter (الحصري, the
/// audio of 22) and to their own take, and compares the two. No automatic
/// evaluation in v1 (proposal 🟡): the lesson counts the ayat recited.
class RecitationLessonPage extends StatefulWidget {
  const RecitationLessonPage({
    super.key,
    required this.lesson,
    this.completed = false,
  });

  final Lesson lesson;
  final bool completed;

  @override
  State<RecitationLessonPage> createState() => _RecitationLessonPageState();
}

class _RecitationLessonPageState extends State<RecitationLessonPage>
    with TickerProviderStateMixin {
  final _shell = GlobalKey<LessonShellState>();
  late final _entry = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 900),
  );
  late final _theme = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 450),
    value: readingLight.value ? 1 : 0,
  );
  // Ayah change: verse, badge and cards slide (RTL: next from the left).
  late final _swap = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 360),
    value: 1,
  );
  // Breathing glow of the «إيقاف» pill, only while recording.
  late final _rec = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 1400),
  );
  // Two soft pulses of the side tab after a take (the way forward).
  late final _nudge = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 1600),
  );

  late final RecitationRecorder _mic = recitationRecorderFactory();
  // Players are made at the first playback (not every visit plays audio).
  AudioPlayer? _reciterP;
  AudioPlayer? _mineP;
  AudioPlayer get _reciter => _reciterP ??= _makeReciter();
  AudioPlayer get _mine => _mineP ??= _makeMine();
  final _subs = <StreamSubscription<Object?>>[];
  StreamSubscription<double>? _levelSub;
  Completer<void>? _reciterDone;
  Completer<void>? _mineDone;
  Timer? _tick;
  Timer? _fakeMine;

  /// Microphone level 0–1 and seconds of the take: only the level bars and
  /// the timer follow them.
  final _level = ValueNotifier<double>(0);
  final _seconds = ValueNotifier<int>(0);
  final _lit = ValueNotifier<int>(-1);

  /// Position of the reciter's audio (ms): drives the harakat dots over the
  /// rule letter (owner, 2026-12-02: the 22 dots here too, to follow the
  /// length of the ghunna / madd while الحصري recites). Back to 0 when the
  /// reciter starts again or the ayah changes; the dots stay lit in between.
  final _reciterPos = ValueNotifier<int>(0);
  final _audio = ValueNotifier<_Audio>(_Audio.none);
  final _watch = Stopwatch();

  RecitationContent? _content;
  bool _loaded = false;
  int _index = 0;
  int _dir = 1;
  _Mic _micState = _Mic.idle;

  /// Takes per ayah (path or blob URL) and their length in seconds.
  final _takes = <int, String>{};
  final _takeSecs = <int, int>{};
  int _points = 0;
  bool _help = false;
  int _helpOpens = 0;
  bool _finishing = false;
  bool _left = false;

  int get _n => _content?.steps.length ?? 0;
  ListenStep? get _step => _content?.steps[_index];
  bool get _hasTake => _takes.containsKey(_index);
  bool get _allDone => _n > 0 && _takes.length >= _n;
  bool get _recording => _micState == _Mic.recording;

  Color get _ruleColour => switch (_content?.ruleColour) {
    'cyan' => TajweedColors.qalqala,
    'red' => TajweedColors.maddWajib,
    'orange' => TajweedColors.maddArid,
    'purple' => TajweedColors.maddLazim,
    'yellow' => TajweedColors.maddSila,
    'blue' => TajweedColors.tafkhim,
    'grey' => TajweedColors.silent,
    _ => TajweedColors.ghunna,
  };

  @override
  void initState() {
    super.initState();
    if (readingStartLight) {
      readingLight.value = true;
      _theme.value = 1;
    }
    readingLight.addListener(_onTheme);
    RecitationContent.load(widget.lesson.id).then((c) {
      if (!mounted) return;
      setState(() {
        _content = c;
        _loaded = true;
        if (c != null) _applyReviewAids(c);
      });
      // Screen 28: the first recitation lesson opens its help once the entry
      // has settled.
      if (c != null && HelpStore.shouldShow('recite')) {
        Future<void>.delayed(const Duration(milliseconds: 900), () {
          if (!mounted || _left || _finishing || _help) return;
          setState(() => _help = true);
        });
      }
    });
  }

  AudioPlayer _makeReciter() {
    final pl = AudioPlayer()..setReleaseMode(ReleaseMode.stop);
    _subs
      ..add(
        pl.onPositionChanged.listen((d) {
          final s = _step;
          if (s != null && _audio.value != _Audio.mine) {
            _lit.value = s.ayah.wordAt(d.inMilliseconds);
            _reciterPos.value = d.inMilliseconds;
          }
        }),
      )
      ..add(
        pl.onPlayerComplete.listen((_) {
          _lit.value = -1;
          final c = _reciterDone;
          if (c != null && !c.isCompleted) c.complete();
        }),
      );
    return pl;
  }

  AudioPlayer _makeMine() {
    final pl = AudioPlayer()..setReleaseMode(ReleaseMode.stop);
    _subs.add(
      pl.onPlayerComplete.listen((_) {
        final c = _mineDone;
        if (c != null && !c.isCompleted) c.complete();
      }),
    );
    return pl;
  }

  void _applyReviewAids(RecitationContent c) {
    _index = reciteStartVerse.clamp(0, c.steps.length - 1);
    final at = reciteStartAt;
    if (at != null) {
      final a = c.steps[_index].ayah;
      final ms = (a.durationMs * at).round();
      _lit.value = a.wordAt(ms);
      _reciterPos.value = ms;
    }
    switch (reciteStartState) {
      case 'recording':
        _micState = _Mic.recording;
        _seconds.value = 4;
        _level.value = 0.62;
        _rec.repeat(reverse: true);
      case 'denied':
        _micState = _Mic.denied;
      case 'recorded' || 'playing':
        _takes[_index] = 'fake://review';
        _takeSecs[_index] = 8;
        _points = c.pointsPerAyah;
        if (reciteStartState == 'playing') _audio.value = _Audio.mine;
      case 'all':
        _index = c.steps.length - 1;
        for (var i = 0; i < c.steps.length; i++) {
          _takes[i] = 'fake://review';
          _takeSecs[i] = 6 + i;
        }
        _points = c.pointsPerAyah * c.steps.length;
    }
  }

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_entry.value > 0 || _entry.isAnimating) return;
    Future.any([
      Future.wait([
        for (final a in const [
          'assets/ui/reading/lattice_tile.webp',
          'assets/ui/reading/badge_line.webp',
          'assets/ui/reading/badge_fill.webp',
          'assets/ui/reading/arch.webp',
          'assets/ui/decor/mosque.webp',
          'assets/ui/coming_soon/glyph_microphone.webp',
          'assets/ui/icons_white/headphones_cream.webp',
          'assets/ui/icons_white/headphones_brown.webp',
        ])
          precacheImage(AssetImage(a), context),
      ]),
      Future<void>.delayed(const Duration(milliseconds: 400)),
    ]).whenComplete(() {
      if (mounted && !_entry.isAnimating && _entry.value == 0) {
        _entry.forward();
      }
    });
  }

  @override
  void dispose() {
    readingLight.removeListener(_onTheme);
    for (final s in _subs) {
      s.cancel();
    }
    _levelSub?.cancel();
    _tick?.cancel();
    _fakeMine?.cancel();
    _reciterP?.dispose();
    _mineP?.dispose();
    _mic.dispose();
    _level.dispose();
    _seconds.dispose();
    _lit.dispose();
    _reciterPos.dispose();
    _audio.dispose();
    _entry.dispose();
    _theme.dispose();
    _swap.dispose();
    _rec.dispose();
    _nudge.dispose();
    super.dispose();
  }

  void _onTheme() => readingLight.value ? _theme.forward() : _theme.reverse();

  void _toggleTheme() {
    readingLight.value = !readingLight.value;
    Haptics.tap();
  }

  void _leave(bool done) {
    if (_left || !mounted) return;
    if (ModalRoute.of(context)?.isCurrent != true) return;
    _left = true;
    _stopAudio();
    _cancelTake();
    Navigator.of(context).pop(done);
  }

  // ---- Microphone ----------------------------------------------------------

  Future<void> _toggleRecord() async {
    if (_finishing || _content == null) return;
    if (_recording) {
      await _stopTake();
      return;
    }
    if (_micState == _Mic.starting) return;
    _stopAudio();
    setState(() => _micState = _Mic.starting);
    final ok = await _mic.ensurePermission();
    if (!mounted) return;
    if (!ok) {
      Haptics.denied();
      setState(() => _micState = _Mic.denied);
      return;
    }
    try {
      await _mic.start();
    } catch (_) {
      if (!mounted) return;
      Haptics.denied();
      setState(() => _micState = _Mic.error);
      return;
    }
    if (!mounted) return;
    Haptics.tap();
    _levelSub?.cancel();
    _levelSub = _mic.level.listen((v) => _level.value = v);
    _seconds.value = 0;
    _watch
      ..reset()
      ..start();
    _tick?.cancel();
    final max = _content!.maxSeconds;
    _tick = Timer.periodic(const Duration(milliseconds: 250), (_) {
      final s = _watch.elapsed.inSeconds;
      _seconds.value = s;
      if (s >= max) _stopTake();
    });
    _rec.repeat(reverse: true);
    setState(() => _micState = _Mic.recording);
  }

  Future<void> _stopTake() async {
    if (!_recording) return;
    _tick?.cancel();
    _watch.stop();
    _levelSub?.cancel();
    _rec
      ..stop()
      ..value = 0;
    _level.value = 0;
    final secs = math.max(1, (_watch.elapsedMilliseconds / 1000).round());
    String? path;
    try {
      path = await _mic.stop();
    } catch (_) {}
    if (!mounted) return;
    if (path == null || path.isEmpty) {
      Haptics.denied();
      setState(() => _micState = _Mic.error);
      return;
    }
    final first = !_takes.containsKey(_index);
    Haptics.success();
    countRecording();
    setState(() {
      _micState = _Mic.idle;
      _takes[_index] = path!;
      _takeSecs[_index] = secs;
      if (first) _points += _content!.pointsPerAyah;
    });
    _nudge.forward(from: 0);
  }

  /// Pause menu, ayah change or leaving: the take in progress is dropped.
  void _cancelTake() {
    if (!_recording && _micState != _Mic.starting) return;
    _tick?.cancel();
    _watch.stop();
    _levelSub?.cancel();
    _rec
      ..stop()
      ..value = 0;
    _level.value = 0;
    _mic.cancel();
    if (mounted && !_left) setState(() => _micState = _Mic.idle);
  }

  // ---- Playback ------------------------------------------------------------

  void _stopAudio() {
    _reciterP?.stop();
    _mineP?.stop();
    _fakeMine?.cancel();
    _compareRunning = false;
    _lit.value = -1;
    _audio.value = _Audio.none;
    for (final c in [_reciterDone, _mineDone]) {
      if (c != null && !c.isCompleted) c.complete();
    }
  }

  Future<void> _playReciter() async {
    final s = _step;
    if (s == null) return;
    final done = _reciterDone = Completer<void>();
    try {
      await _reciter.stop();
      _reciterPos.value = 0;
      await _reciter.play(ayahSource(s.ayah.audio));
    } catch (_) {
      if (!done.isCompleted) done.complete();
    }
    return done.future;
  }

  Future<void> _playMine() async {
    final take = _takes[_index];
    if (take == null) return;
    final done = _mineDone = Completer<void>();
    if (take.startsWith('fake://')) {
      // Review / tests: no file, the card shows the playing state.
      _fakeMine?.cancel();
      _fakeMine = Timer(Duration(seconds: _takeSecs[_index] ?? 1), () {
        if (!done.isCompleted) done.complete();
      });
      return done.future;
    }
    try {
      await _mine.stop();
      await _mine.play(kIsWeb ? UrlSource(take) : DeviceFileSource(take));
    } catch (_) {
      if (!done.isCompleted) done.complete();
    }
    return done.future;
  }

  Future<void> _run(_Audio mode) async {
    if (_recording || _finishing) return;
    if (_audio.value != _Audio.none) {
      final same = _audio.value == mode;
      _stopAudio();
      if (same) return;
    }
    Haptics.tap();
    _compareRunning = mode == _Audio.compare;
    _audio.value = mode;
    final index = _index;
    if (mode == _Audio.reciter || mode == _Audio.compare) {
      await _playReciter();
      if (!mounted || _audio.value != mode || index != _index) return;
    }
    if (mode == _Audio.mine || mode == _Audio.compare) {
      if (mode == _Audio.compare) {
        _audio.value = _Audio.mine;
        await Future<void>.delayed(const Duration(milliseconds: 450));
        if (!mounted || _audio.value != _Audio.mine || index != _index) return;
      }
      await _playMine();
      if (!mounted || index != _index) return;
    }
    _compareRunning = false;
    if (_audio.value != _Audio.none) _audio.value = _Audio.none;
  }

  // ---- Navigation ----------------------------------------------------------

  void _go(int to) {
    final c = _content;
    if (c == null || to == _index || to < 0 || to >= c.steps.length) return;
    _cancelTake();
    _stopAudio();
    Haptics.tick();
    setState(() {
      _dir = to > _index ? 1 : -1;
      _index = to;
      _reciterPos.value = 0;
      if (_micState != _Mic.denied) _micState = _Mic.idle;
    });
    _nudge
      ..stop()
      ..value = 0;
    _swap.forward(from: 0);
  }

  void _forward() {
    if (_finishing) return;
    if (_index < _n - 1) {
      _go(_index + 1);
      return;
    }
    if (_allDone) {
      _complete();
      return;
    }
    // Last ayah with ayat still to read: back to the first one missing.
    Haptics.denied();
    for (var i = 0; i < _n; i++) {
      if (!_takes.containsKey(i)) {
        _go(i);
        return;
      }
    }
  }

  void _restart() {
    _cancelTake();
    _stopAudio();
    setState(() {
      _takes.clear();
      _takeSecs.clear();
      _points = 0;
      _dir = -1;
      _index = 0;
      _reciterPos.value = 0;
      _micState = _Mic.idle;
    });
    _swap.forward(from: 0);
  }

  Future<void> _complete() async {
    if (_finishing || _left) return;
    _finishing = true;
    _stopAudio();
    Sounds.passed();
    Haptics.lessonDone();
    await _shell.currentState?.celebrate();
    // The points of the ayat go to the shared points (13), as 22: full points
    // the first time only, a review bonus after (owner 2026-11-30, E2).
    final pts = lessonPoints(widget.lesson.id, _points);
    awardPoints(
      pts,
      lessonPointsTitle('تلاوة', widget.lesson.title, pts, _points),
    );
    final choice =
        await _shell.currentState?.finish(
          LessonEndResult(stars: 3, points: pts, sound: false),
        ) ??
        LessonEndChoice.next;
    if (!mounted) return;
    if (choice == LessonEndChoice.again) {
      _finishing = false;
      _restart();
      return;
    }
    _leave(true);
  }

  void _openHelp() {
    _cancelTake();
    _stopAudio();
    setState(() {
      _help = true;
      _helpOpens++;
    });
  }

  void _closeHelp() {
    HelpStore.markSeen('recite');
    setState(() => _help = false);
  }

  // ---- Build ---------------------------------------------------------------

  Widget _enter(int k, Widget child) => AnimatedBuilder(
    animation: _entry,
    child: child,
    builder: (context, child) {
      final t = Curves.easeOutCubic.transform(
        ((_entry.value - k * 0.07) / 0.6).clamp(0.0, 1.0),
      );
      return Opacity(
        opacity: t,
        child: Transform.translate(
          offset: Offset(0, (1 - t) * 12),
          child: child,
        ),
      );
    },
  );

  Widget _swapIn(Widget child) => AnimatedBuilder(
    animation: _swap,
    child: child,
    builder: (context, child) {
      final t = Curves.easeOutCubic.transform(_swap.value);
      return Opacity(
        opacity: t,
        child: Transform.translate(
          offset: Offset(-40 * (1 - t) * _dir, 0),
          child: child,
        ),
      );
    },
  );

  @override
  Widget build(BuildContext context) {
    return AnimatedBuilder(
      animation: _theme,
      builder: (context, _) {
        final light = Curves.easeInOut.transform(_theme.value);
        final shell = LessonShell(
          key: _shell,
          step: _takes.length,
          total: math.max(1, _n),
          light: light,
          onBack: () => _leave(false),
          onRestart: _restart,
          onPausedChanged: (p) {
            if (p) {
              _cancelTake();
              _stopAudio();
            }
          },
          onHelp: _openHelp,
          onSystemBack: () => _help,
          child: LayoutBuilder(
            builder: (context, box) =>
                _page(box, LessonPal(light), box.maxHeight / 100),
          ),
        );
        return Stack(
          fit: StackFit.expand,
          children: [
            shell,
            if (_help)
              Positioned.fill(
                child: LessonHelpOverlay(
                  key: ValueKey(_helpOpens),
                  pages: recitationHelpPages,
                  light: light,
                  startPage: _helpOpens > 0 ? 0 : HelpStore.startPage,
                  // The centre of the bottom row is «ابدأ القراءة».
                  nextRight: ReciteMetrics.helpNextRight,
                  onClose: _closeHelp,
                ),
              ),
          ],
        );
      },
    );
  }

  Widget _page(BoxConstraints box, LessonPal p, double u) {
    final w = box.maxWidth;
    final cx = w / 2;
    const m = ReciteMetrics.cardLeft;
    final card = Rect.fromLTRB(
      u * m,
      u * ReciteMetrics.cardTop,
      w - u * ReciteMetrics.cardRight,
      u * ReciteMetrics.cardBottom,
    );
    final boxW = (card.width - u * ReciteMetrics.boxGap) / 2;
    final rightBox = Rect.fromLTWH(
      card.right - boxW,
      u * ReciteMetrics.boxTop,
      boxW,
      u * ReciteMetrics.boxH,
    );
    final leftBox = Rect.fromLTWH(
      card.left,
      u * ReciteMetrics.boxTop,
      boxW,
      u * ReciteMetrics.boxH,
    );
    final pill = Rect.fromCenter(
      center: Offset(cx, u * ReciteMetrics.pillCy),
      width: u * ReciteMetrics.pillW,
      height: u * ReciteMetrics.pillH,
    );
    return Stack(
      fit: StackFit.expand,
      clipBehavior: Clip.hardEdge,
      children: [
        RepaintBoundary(
          key: const ValueKey('bg'),
          child: LessonBackground(p: p, u: u),
        ),
        // Faint lattice along the bottom edge (reference).
        Positioned(
          key: const ValueKey('band'),
          left: 0,
          right: 0,
          bottom: 0,
          height: u * 22,
          child: IgnorePointer(
            child: RepaintBoundary(
              child: LatticeField(
                p: p,
                u: u,
                cell: ReadMetrics.cell,
                opacity: p.d(0.16, 0.3),
                mask: const LinearGradient(
                  begin: Alignment.topCenter,
                  end: Alignment.bottomCenter,
                  colors: [Color(0x00000000), Color(0xFF000000)],
                  stops: [0.0, 0.9],
                ),
              ),
            ),
          ),
        ),
        RepaintBoundary(
          key: const ValueKey('header'),
          child: _enter(
            0,
            LessonHeader(
              p: p,
              u: u,
              cx: cx,
              s: ReciteMetrics.header,
              title: _content?.title ?? widget.lesson.title,
            ),
          ),
        ),
        Positioned.fromRect(
          key: const ValueKey('card'),
          rect: card,
          child: _enter(
            1,
            GestureDetector(
              behavior: HitTestBehavior.opaque,
              // RTL: finger to the right = next ayah (as 08).
              onHorizontalDragEnd: (d) {
                final v = d.primaryVelocity ?? 0;
                if (v > 250) _go(_index + 1);
                if (v < -250) _go(_index - 1);
              },
              child: _card(p, u, card),
            ),
          ),
        ),
        if (_content != null)
          Positioned(
            key: const ValueKey('tab'),
            left: 0,
            top: card.top + u * ReciteMetrics.tabInset,
            width: u * ReciteMetrics.tabW,
            height: u * ReciteMetrics.tabH,
            child: _enter(1, _tab(p, u)),
          ),
        Positioned.fromRect(
          key: const ValueKey('mineBox'),
          rect: rightBox,
          child: _enter(2, _swapIn(_mineCard(p, u))),
        ),
        Positioned.fromRect(
          key: const ValueKey('reciterBox'),
          rect: leftBox,
          child: _enter(2, _swapIn(_reciterCard(p, u))),
        ),
        Positioned(
          key: const ValueKey('lines'),
          left: pill.left - u * (ReciteMetrics.lineGap + ReciteMetrics.lineLen),
          width:
              pill.width +
              2 * u * (ReciteMetrics.lineGap + ReciteMetrics.lineLen),
          top: pill.center.dy - u * 1.5,
          height: u * 3,
          child: IgnorePointer(
            child: _enter(
              3,
              CustomPaint(
                painter: _SideLinesPainter(
                  u: u,
                  gap: pill.width / 2 + u * ReciteMetrics.lineGap,
                  colour: p.c(
                    RateelColors.goldHighlight,
                    RateelColors.readLCopper,
                  ),
                ),
              ),
            ),
          ),
        ),
        Positioned.fromRect(
          key: const ValueKey('pill'),
          rect: pill,
          child: _enter(3, _recordPill(p, u)),
        ),
        Positioned(
          key: const ValueKey('moon'),
          left: u * (ReciteMetrics.moonCx - ReciteMetrics.moonD / 2),
          top: u * (ReciteMetrics.moonCy - ReciteMetrics.moonD / 2),
          width: u * ReciteMetrics.moonD,
          height: u * ReciteMetrics.moonD,
          child: _enter(
            3,
            LessonRoundButton(
              u: u,
              label: p.t > 0.5 ? 'الوضع المظلم' : 'الوضع الفاتح',
              compact: true,
              glyph: PillGlyph.play,
              light: p.t,
              onTap: _toggleTheme,
              child: SizedBox(
                width: u * 4.2,
                height: u * 4.2,
                child: CustomPaint(
                  painter: MoonPainter(
                    p.c(RateelColors.leaderText, RateelColors.readLInk),
                  ),
                ),
              ),
            ),
          ),
        ),
      ],
    );
  }

  Widget _card(LessonPal p, double u, Rect card) {
    final r = u * ReciteMetrics.cardRadius;
    final s = _step;
    return Stack(
      fit: StackFit.expand,
      children: [
        RepaintBoundary(child: CustomPaint(painter: GoldCardPainter(p, u, r))),
        Positioned(
          left: 0,
          right: 0,
          top: u * ReciteMetrics.bandTop,
          bottom: 0,
          child: IgnorePointer(
            child: RepaintBoundary(
              child: ClipRRect(
                borderRadius: BorderRadius.vertical(bottom: Radius.circular(r)),
                child: LatticeField(
                  p: p,
                  u: u,
                  cell: ReadMetrics.cell,
                  opacity: p.d(0.18, 0.34),
                  mask: const LinearGradient(
                    begin: Alignment.topCenter,
                    end: Alignment.bottomCenter,
                    colors: [Color(0x00000000), Color(0xFF000000)],
                    stops: [0.0, 0.9],
                  ),
                ),
              ),
            ),
          ),
        ),
        if (s == null)
          Center(
            child: Text(
              _loaded ? 'عذراً، لا يمكن تحميل محتوى الدرس' : '',
              textDirection: TextDirection.rtl,
              style: readex(
                u * 4.2,
                weight: 400,
                color: p.c(RateelColors.cream, RateelColors.readLInk),
              ),
            ),
          )
        else ...[
          Positioned(
            right: u * (ReciteMetrics.badgeRight - ReciteMetrics.badgeH / 2),
            top: u * (ReciteMetrics.badgeCy - ReciteMetrics.badgeH / 2),
            width: u * ReciteMetrics.badgeH,
            height: u * ReciteMetrics.badgeH,
            child: _swapIn(LessonBadge(p: p, u: u, number: s.ayah.ayah)),
          ),
          Positioned(
            left: u * ReciteMetrics.verseSide,
            right: u * ReciteMetrics.verseSide,
            top: u * (ReciteMetrics.verseCy - 9.5),
            height: u * 19,
            child: _swapIn(
              RepaintBoundary(
                child: Center(
                  child: FittedBox(
                    fit: BoxFit.scaleDown,
                    child: ValueListenableBuilder<int>(
                      valueListenable: _lit,
                      builder: (context, lit, _) => _verse(p, u, s, lit),
                    ),
                  ),
                ),
              ),
            ),
          ),
          Positioned(
            left: 0,
            right: 0,
            top: u * (ReciteMetrics.dotsCy - ReciteMetrics.dot),
            height: u * ReciteMetrics.dot * 2,
            child: _dots(p, u),
          ),
        ],
      ],
    );
  }

  /// The ayah word by word (RTL), Amiri Quran as 22: the letters that carry
  /// the rule in their tajweed colour; while the reciter plays, the recited
  /// word lights up (22 «glow») and its underline turns gold (reference: one
  /// line under each word).
  Widget _verse(LessonPal p, double u, ListenStep s, int lit) {
    final ink = p.c(RateelColors.leaderText, RateelColors.readLInk);
    final gold = p.c(RateelColors.listenWord, RateelColors.readLTitle);
    final rule = _ruleColour;
    TextStyle base(Color c) => TextStyle(
      fontFamily: 'AmiriQuran',
      fontSize: u * ReciteMetrics.verseSize,
      height: 1.55,
      color: c,
      shadows: p.t > 0.5 ? null : titleShadows(u),
    );
    final glowInk = Color.lerp(gold, Colors.white, p.t > 0.5 ? 0 : 0.3)!;
    List<Shadow> glow() => p.t > 0.5
        ? [Shadow(color: gold.withValues(alpha: 0.55), blurRadius: u * 1.4)]
        : [
            Shadow(color: gold.withValues(alpha: 0.95), blurRadius: u * 1.0),
            Shadow(color: gold.withValues(alpha: 0.6), blurRadius: u * 2.8),
          ];

    InlineSpan word(int i, String text) {
      final on = i == lit;
      final style = on ? base(glowInk).copyWith(shadows: glow()) : base(ink);
      final m = s.markOf(i);
      if (m == null) return TextSpan(text: text, style: style);
      final letter = on ? Color.lerp(rule, Colors.white, 0.35)! : rule;
      return TextSpan(
        style: style,
        children: [
          TextSpan(text: text.substring(0, m.from)),
          TextSpan(
            text: text.substring(m.from, m.to),
            style: TextStyle(
              color: letter,
              shadows: on
                  ? [
                      Shadow(color: rule, blurRadius: u * 1.2),
                      Shadow(
                        color: rule.withValues(alpha: 0.8),
                        blurRadius: u * 2.6,
                      ),
                    ]
                  : (p.t > 0.5 ? null : titleShadows(u)),
            ),
          ),
          TextSpan(text: text.substring(m.to)),
        ],
      );
    }

    final lineOff = p.c(
      RateelColors.leaderText.withValues(alpha: 0.55),
      RateelColors.readLInk.withValues(alpha: 0.45),
    );
    return Row(
      mainAxisSize: MainAxisSize.min,
      textDirection: TextDirection.rtl,
      crossAxisAlignment: CrossAxisAlignment.end,
      children: [
        for (final (i, w) in s.ayah.words.indexed) ...[
          if (i > 0) SizedBox(width: u * 2.6),
          IntrinsicWidth(
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                _withHarakat(p, u, word(i, w.text), s.markOf(i)),
                AnimatedContainer(
                  duration: const Duration(milliseconds: 180),
                  height: math.max(1.0, u * 0.28),
                  margin: EdgeInsets.symmetric(horizontal: u * 0.4),
                  decoration: BoxDecoration(
                    borderRadius: BorderRadius.circular(u),
                    color: i == lit ? gold : lineOff,
                    boxShadow: [
                      if (i == lit && p.t < 0.5)
                        BoxShadow(
                          color: gold.withValues(alpha: 0.6),
                          blurRadius: u * 0.8,
                        ),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ],
      ],
    );
  }

  /// The word, and over its rule letter the 22 harakat dots (one per haraka,
  /// ghunna = 2) that light up in turn while الحصري holds the rule.
  Widget _withHarakat(LessonPal p, double u, InlineSpan span, ListenMark? m) {
    final text = Text.rich(span, textDirection: TextDirection.rtl);
    if (m == null || m.harakat == 0 || m.holdStart == null) return text;
    return Stack(
      clipBehavior: Clip.none,
      children: [
        text,
        Positioned.fill(
          child: IgnorePointer(
            child: CustomPaint(
              painter: HarakatDots(
                span: span,
                verseSize: ReciteMetrics.verseSize,
                mark: m,
                pos: _reciterPos,
                u: u,
                colour: _ruleColour,
                dim: p
                    .c(RateelColors.leaderText, RateelColors.readLInk)
                    .withValues(alpha: 0.22),
                light: p.t > 0.5,
              ),
            ),
          ),
        ),
      ],
    );
  }

  /// One dot per ayah, the first on the right (RTL): current gold, recorded
  /// olive (08 «done»), others dim. Tap → that ayah.
  Widget _dots(LessonPal p, double u) {
    return Row(
      mainAxisAlignment: MainAxisAlignment.center,
      textDirection: TextDirection.rtl,
      children: [
        for (var i = 0; i < _n; i++)
          GestureDetector(
            behavior: HitTestBehavior.opaque,
            onTap: () => _go(i),
            child: SizedBox(
              width: u * ReciteMetrics.dotPitch,
              height: u * ReciteMetrics.dot * 2,
              child: Center(
                child: AnimatedContainer(
                  duration: const Duration(milliseconds: 260),
                  width: u * ReciteMetrics.dot,
                  height: u * ReciteMetrics.dot,
                  decoration: BoxDecoration(
                    shape: BoxShape.circle,
                    color: i == _index
                        ? p.c(RateelColors.readDotOn, RateelColors.amber)
                        : _takes.containsKey(i)
                        ? p.c(
                            RateelColors.readDotDone,
                            RateelColors.readLDotDone,
                          )
                        : p.c(
                            RateelColors.readDotOff,
                            RateelColors.readLDotOff,
                          ),
                    boxShadow: [
                      if (i == _index && p.t < 0.5)
                        BoxShadow(
                          color: RateelColors.readDotOn.withValues(alpha: 0.6),
                          blurRadius: u * 1.2,
                        ),
                    ],
                  ),
                ),
              ),
            ),
          ),
      ],
    );
  }

  /// Side tab on the left edge: the next ayah's badge and ‹ (in Arabic
  /// «forward» is to the left, as «تخطي» of 07); on the last ayah a ✓ that
  /// ends the lesson once every ayah has a take.
  Widget _tab(LessonPal p, double u) {
    final last = _index >= _n - 1;
    final ink = p.c(RateelColors.leaderText, RateelColors.readLInk);
    return Semantics(
      button: true,
      label: last ? 'إنهاء الدرس' : 'الآية التالية',
      child: GestureDetector(
        onTap: _forward,
        child: AnimatedBuilder(
          animation: _nudge,
          builder: (context, child) {
            // Two soft pulses after a take.
            final v = _nudge.value;
            final pulse = v == 0 ? 0.0 : math.pow(math.sin(v * 2 * math.pi), 2);
            return CustomPaint(
              painter: _TabPainter(
                u: u,
                p: p,
                radius: u * ReciteMetrics.tabRadius,
                glow: pulse.toDouble(),
              ),
              child: child,
            );
          },
          child: Stack(
            children: [
              Positioned(
                left:
                    u * (ReciteMetrics.tabW - 1.6 - ReciteMetrics.tabBadge) / 2,
                top:
                    u * (ReciteMetrics.tabBadgeCy - ReciteMetrics.tabBadge / 2),
                width: u * ReciteMetrics.tabBadge,
                height: u * ReciteMetrics.tabBadge,
                child: last
                    ? _CheckBadge(u: u, p: p, on: _allDone)
                    : _swapIn(
                        LessonBadge(
                          p: p,
                          u: u * 0.92,
                          number: _content!.steps[_index + 1].ayah.ayah,
                        ),
                      ),
              ),
              Positioned(
                left: 0,
                width: u * (ReciteMetrics.tabW - 1.6),
                top: u * (ReciteMetrics.tabChevCy - 2.4),
                height: u * 4.8,
                child: Center(
                  child: SizedBox(
                    width: u * 2.4,
                    height: u * 4.0,
                    child: CustomPaint(
                      painter: _ChevronPainter(u: u, colour: ink),
                    ),
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _recordPill(LessonPal p, double u) {
    final rec = _recording;
    final label = rec ? 'إيقاف' : (_hasTake ? 'أعد القراءة' : 'ابدأ القراءة');
    final glyphInk = rec
        ? RateelColors.countText
        : p.c(RateelColors.leaderText, RateelColors.readLInk);
    final pill = LessonPill(
      u: u,
      label: label,
      glyph: null,
      gold: rec,
      light: p.t,
      height: ReciteMetrics.pillH,
      fontSize: ReciteMetrics.pillText,
      leadingGap: 2.2,
      leading: SizedBox(
        width: u * 3.6,
        height: u * 5.2,
        child: rec
            ? Center(
                child: Container(
                  width: u * 2.9,
                  height: u * 2.9,
                  decoration: BoxDecoration(
                    color: glyphInk,
                    borderRadius: BorderRadius.circular(u * 0.6),
                  ),
                ),
              )
            : _Glyph(
                asset: 'assets/ui/coming_soon/glyph_microphone.webp',
                colour: glyphInk,
              ),
      ),
      onTap: _toggleRecord,
    );
    // While recording a gold halo breathes around the pill.
    return AnimatedBuilder(
      animation: _rec,
      child: pill,
      builder: (context, child) {
        final v = Curves.easeInOut.transform(_rec.value);
        return DecoratedBox(
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(u * ReciteMetrics.pillH / 2),
            boxShadow: [
              if (rec)
                BoxShadow(
                  color: RateelColors.amber.withValues(alpha: 0.25 + 0.3 * v),
                  blurRadius: u * (1.2 + 1.8 * v),
                  spreadRadius: u * 0.4 * v,
                ),
            ],
          ),
          child: child,
        );
      },
    );
  }

  /// Right card: the student's take (instruction before the first take, as the
  /// reference; level and timer while recording; play after).
  Widget _mineCard(LessonPal p, double u) {
    final ink = helpCardInk(p);
    final secs = _takeSecs[_index];
    return ValueListenableBuilder<_Audio>(
      valueListenable: _audio,
      builder: (context, audio, _) {
        final playing = audio == _Audio.mine;
        final Widget disc;
        final String title;
        final String? sub;
        VoidCallback? onTap;
        switch (_micState) {
          case _Mic.recording:
            disc = ValueListenableBuilder<double>(
              valueListenable: _level,
              builder: (context, v, _) => CustomPaint(
                painter: _LevelPainter(level: v, colour: ink, u: u),
              ),
            );
            title = 'جارٍ التسجيل';
            sub = null;
          case _Mic.denied:
            disc = _Glyph(
              asset: 'assets/ui/coming_soon/glyph_microphone.webp',
              colour: ink.withValues(alpha: 0.5),
            );
            title = 'تحتاج إلى السماح باستخدام الميكروفون';
            sub = 'اسمح به من إعدادات الهاتف ثم حاول مرة أخرى';
            onTap = _toggleRecord;
          case _Mic.error:
            disc = _Glyph(
              asset: 'assets/ui/coming_soon/glyph_microphone.webp',
              colour: ink.withValues(alpha: 0.5),
            );
            title = 'عذراً، لا يمكن بدء التسجيل';
            sub = 'حاول مرة أخرى';
            onTap = _toggleRecord;
          case _Mic.idle || _Mic.starting:
            if (secs != null) {
              disc = CustomPaint(
                painter: playing
                    ? _PauseBarsPainter(ink)
                    : PillGlyphPainter(PillGlyph.play, ink),
              );
              title = 'تلاوتك';
              sub = playing ? 'جارٍ الاستماع' : 'اضغط للاستماع إلى تسجيلك';
              onTap = () => _run(_Audio.mine);
            } else {
              disc = _Glyph(
                asset: 'assets/ui/coming_soon/glyph_microphone.webp',
                colour: ink,
              );
              title = 'انقر على زر الميكروفون للبدء في القراءة';
              sub = null;
            }
        }
        return _AudioCard(
          u: u,
          p: p,
          disc: disc,
          discPad: _micState == _Mic.recording
              ? 2.4
              : (secs != null && _micState == _Mic.idle ? 3.2 : 2.3),
          title: title,
          sub: sub,
          trailing: _micState == _Mic.recording
              ? ValueListenableBuilder<int>(
                  valueListenable: _seconds,
                  builder: (context, s, _) => _time(u, ink, s),
                )
              : (secs != null && _micState == _Mic.idle
                    ? _time(u, ink.withValues(alpha: 0.75), secs)
                    : null),
          active: playing || _recording,
          onTap: onTap,
        );
      },
    );
  }

  /// Left card: the reciter of the ayah; after a take it compares (the
  /// reciter, then the take).
  Widget _reciterCard(LessonPal p, double u) {
    final ink = helpCardInk(p);
    final name = _content?.reciter ?? '';
    return ValueListenableBuilder<_Audio>(
      valueListenable: _audio,
      builder: (context, audio, _) {
        final compare = _hasTake;
        final mode = compare ? _Audio.compare : _Audio.reciter;
        final busy =
            audio == _Audio.reciter ||
            audio == _Audio.compare ||
            (compare && audio == _Audio.mine && _comparing);
        return _AudioCard(
          u: u,
          p: p,
          disc: busy
              ? CustomPaint(painter: _PauseBarsPainter(ink))
              : _Glyph(
                  asset: p.t > 0.5
                      ? 'assets/ui/icons_white/headphones_brown.webp'
                      : 'assets/ui/icons_white/headphones_cream.webp',
                  colour: null,
                ),
          discPad: busy ? 3.2 : 1.9,
          title: compare ? 'قارن تلاوتك بالقارئ' : 'استمع إلى القارئ',
          sub: compare
              ? 'القارئ $name ثم تسجيلك'
              : 'القارئ $name، ثم اقرأ مثله',
          active: busy,
          onTap: _content == null ? null : () => _run(mode),
        );
      },
    );
  }

  bool get _comparing => _compareRunning;
  bool _compareRunning = false;

  Widget _time(double u, Color colour, int s) => Text(
    '\u2066${s ~/ 60}:${(s % 60).toString().padLeft(2, '0')}\u2069',
    style: readex(u * 3.4, weight: 500, color: colour),
  );
}

/// Card of the 09 instructions and audio (screen 28 tip card look): a round
/// gold-rimmed disc on the right, title and one line on its left, an
/// optional time on the far left.
class _AudioCard extends StatefulWidget {
  const _AudioCard({
    required this.u,
    required this.p,
    required this.disc,
    required this.discPad,
    required this.title,
    required this.sub,
    required this.active,
    required this.onTap,
    this.trailing,
  });

  final double u;
  final LessonPal p;
  final Widget disc;
  final double discPad;
  final String title;
  final String? sub;
  final bool active;
  final VoidCallback? onTap;
  final Widget? trailing;

  @override
  State<_AudioCard> createState() => _AudioCardState();
}

class _AudioCardState extends State<_AudioCard> {
  bool _down = false;

  @override
  Widget build(BuildContext context) {
    final u = widget.u;
    final p = widget.p;
    final ink = helpCardInk(p);
    final gold = helpGold(p);
    final d = u * ReciteMetrics.discD;
    return Semantics(
      button: widget.onTap != null,
      label: widget.title,
      child: GestureDetector(
        behavior: HitTestBehavior.opaque,
        onTapDown: widget.onTap == null
            ? null
            : (_) => setState(() => _down = true),
        onTapCancel: () => setState(() => _down = false),
        onTapUp: (_) => setState(() => _down = false),
        onTap: widget.onTap,
        child: AnimatedScale(
          scale: _down ? 0.98 : 1,
          duration: const Duration(milliseconds: 120),
          child: DecoratedBox(
            decoration: helpCardDecoration(p, u),
            child: Stack(
              children: [
                // Disc: thin gold ring, the glyph inside; lit while active.
                Positioned(
                  right: u * ReciteMetrics.discRight - d / 2,
                  top: (u * ReciteMetrics.boxH - d) / 2,
                  width: d,
                  height: d,
                  child: AnimatedContainer(
                    duration: const Duration(milliseconds: 220),
                    padding: EdgeInsets.all(u * widget.discPad),
                    decoration: BoxDecoration(
                      shape: BoxShape.circle,
                      color: widget.active
                          ? gold.withValues(alpha: p.d(0.18, 0.16))
                          : p.c(
                              const Color(0x33000000),
                              const Color(0x00FFFFFF),
                            ),
                      border: Border.all(
                        color: gold,
                        width: math.max(1.0, u * 0.3),
                      ),
                      boxShadow: [
                        BoxShadow(
                          color: gold.withValues(
                            alpha: widget.active ? 0.55 : p.d(0.25, 0.0),
                          ),
                          blurRadius: u * (widget.active ? 2.2 : 1.2),
                        ),
                      ],
                    ),
                    child: widget.disc,
                  ),
                ),
                Positioned(
                  right: u * ReciteMetrics.textRight,
                  left: u * (widget.trailing == null ? 3.0 : 12.0),
                  top: 0,
                  bottom: 0,
                  child: Align(
                    alignment: Alignment.centerRight,
                    child: Column(
                      mainAxisSize: MainAxisSize.min,
                      textDirection: TextDirection.rtl,
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        // A title with a line under it stays on one line and
                        // shrinks to fit (e.g. the refused microphone).
                        if (widget.sub == null)
                          Text(
                            widget.title,
                            textDirection: TextDirection.rtl,
                            maxLines: 2,
                            overflow: TextOverflow.ellipsis,
                            style: readex(
                              u * ReciteMetrics.text,
                              weight: 420,
                              color: ink,
                            ).copyWith(height: 1.45),
                          )
                        else
                          FittedBox(
                            fit: BoxFit.scaleDown,
                            alignment: Alignment.centerRight,
                            child: Text(
                              widget.title,
                              textDirection: TextDirection.rtl,
                              maxLines: 1,
                              style: readex(
                                u * ReciteMetrics.text,
                                weight: 600,
                                color: ink,
                              ).copyWith(height: 1.45),
                            ),
                          ),
                        if (widget.sub != null) ...[
                          SizedBox(height: u * 0.4),
                          Text(
                            widget.sub!,
                            textDirection: TextDirection.rtl,
                            maxLines: 1,
                            overflow: TextOverflow.ellipsis,
                            style: readex(
                              u * 3.0,
                              weight: 400,
                              color: ink.withValues(alpha: 0.78),
                            ).copyWith(height: 1.3),
                          ),
                        ],
                      ],
                    ),
                  ),
                ),
                if (widget.trailing != null)
                  Positioned(
                    left: u * 3.2,
                    top: 0,
                    bottom: 0,
                    child: Center(child: widget.trailing),
                  ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

/// Library glyph (cream art), tinted with [colour] when given.
class _Glyph extends StatelessWidget {
  const _Glyph({required this.asset, required this.colour});

  final String asset;
  final Color? colour;

  @override
  Widget build(BuildContext context) => Image.asset(
    asset,
    fit: BoxFit.contain,
    color: colour,
    colorBlendMode: colour == null ? null : BlendMode.srcIn,
    filterQuality: FilterQuality.medium,
  );
}

/// ✓ in the 08 badge (last ayah): bright when every ayah has a take.
class _CheckBadge extends StatelessWidget {
  const _CheckBadge({required this.u, required this.p, required this.on});

  final double u;
  final LessonPal p;
  final bool on;

  @override
  Widget build(BuildContext context) {
    return Opacity(
      opacity: on ? 1 : 0.45,
      child: Stack(
        fit: StackFit.expand,
        children: [
          LessonBadge(p: p, u: u, number: 0),
          // Cover the «0» with the badge fill, then draw ✓.
          Center(
            child: Container(
              width: u * 4.6,
              height: u * 4.6,
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                color: p.c(
                  const Color(0xFF0B3A28),
                  RateelColors.readLBadgeFill,
                ),
              ),
              padding: EdgeInsets.all(u * 0.7),
              child: CustomPaint(
                painter: PillGlyphPainter(
                  PillGlyph.check,
                  p.c(RateelColors.leaderText, RateelColors.readLInk),
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }
}

/// Side tab: the 08 card glass with its gold rim, flush with the left edge
/// (square left corners), soft glow that pulses after a take.
class _TabPainter extends CustomPainter {
  _TabPainter({
    required this.u,
    required this.p,
    required this.radius,
    required this.glow,
  });

  final double u;
  final LessonPal p;
  final double radius;
  final double glow;

  @override
  void paint(Canvas canvas, Size size) {
    final r = RRect.fromRectAndCorners(
      Offset(-radius, 0) & Size(size.width + radius, size.height),
      topRight: Radius.circular(radius),
      bottomRight: Radius.circular(radius),
      topLeft: Radius.circular(radius),
      bottomLeft: Radius.circular(radius),
    );
    final gold = p.c(RateelColors.readCardRim, RateelColors.readLCardRimSide);
    canvas.drawRRect(
      r,
      Paint()
        ..color = gold.withValues(alpha: p.d(0.22, 0.12) + 0.4 * glow)
        ..maskFilter = MaskFilter.blur(BlurStyle.outer, u * (1.2 + 1.6 * glow)),
    );
    canvas.drawRRect(
      r,
      Paint()
        ..shader = LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [
            p.c(RateelColors.readCardTop, RateelColors.readLCardTop),
            p.c(RateelColors.readCardBottom, RateelColors.readLCardBottom),
          ],
        ).createShader(r.outerRect),
    );
    canvas.drawRRect(
      r.deflate(u * 0.17),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = math.max(1.0, u * 0.35)
        ..color = gold,
    );
  }

  @override
  bool shouldRepaint(_TabPainter o) =>
      o.glow != glow || o.p.t != p.t || o.u != u;
}

/// ‹ of the side tab.
class _ChevronPainter extends CustomPainter {
  _ChevronPainter({required this.u, required this.colour});

  final double u;
  final Color colour;

  @override
  void paint(Canvas canvas, Size size) {
    final path = Path()
      ..moveTo(size.width * 0.85, 0)
      ..lineTo(size.width * 0.15, size.height / 2)
      ..lineTo(size.width * 0.85, size.height);
    canvas.drawPath(
      path,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = u * 0.55
        ..strokeCap = StrokeCap.round
        ..strokeJoin = StrokeJoin.round
        ..color = colour,
    );
  }

  @override
  bool shouldRepaint(_ChevronPainter o) => o.colour != colour || o.u != u;
}

/// Two lines with a small diamond each, left and right of the main pill
/// (reference), fading towards their outer ends.
class _SideLinesPainter extends CustomPainter {
  _SideLinesPainter({required this.u, required this.gap, required this.colour});

  final double u;
  final double gap;
  final Color colour;

  @override
  void paint(Canvas canvas, Size size) {
    final cx = size.width / 2;
    final y = size.height / 2;
    final len = u * ReciteMetrics.lineLen;
    // Reference: ≈ 3 px bright gold, solid up to the outer third.
    final t = math.max(1.0, u * 0.34);
    final dd = u * 1.05; // half diagonal of the diamond
    for (final s in const [-1.0, 1.0]) {
      final inner = cx + s * gap;
      final outer = inner + s * len;
      final paint = Paint()
        ..strokeWidth = t
        ..shader = LinearGradient(
          colors: [colour, colour, colour.withValues(alpha: 0)],
          stops: const [0.0, 0.62, 1.0],
        ).createShader(Rect.fromPoints(Offset(inner, y), Offset(outer, y + 1)));
      final dx = inner + s * u * ReciteMetrics.lineDiamond;
      canvas.drawLine(Offset(inner, y), Offset(dx - s * dd, y), paint);
      canvas.drawLine(Offset(dx + s * dd, y), Offset(outer, y), paint);
      final dia = Path()
        ..moveTo(dx - dd, y)
        ..lineTo(dx, y - dd)
        ..lineTo(dx + dd, y)
        ..lineTo(dx, y + dd)
        ..close();
      canvas.drawPath(
        dia,
        Paint()
          ..style = PaintingStyle.stroke
          ..strokeWidth = t
          ..color = colour,
      );
    }
  }

  @override
  bool shouldRepaint(_SideLinesPainter o) =>
      o.colour != colour || o.gap != gap || o.u != u;
}

/// Seven level bars (Angular «wave-bars»), heights following the microphone.
class _LevelPainter extends CustomPainter {
  _LevelPainter({required this.level, required this.colour, required this.u});

  final double level;
  final Color colour;
  final double u;

  static const _shape = [0.45, 0.7, 0.9, 1.0, 0.9, 0.7, 0.45];

  @override
  void paint(Canvas canvas, Size size) {
    final n = _shape.length;
    final step = size.width / n;
    final w = step * 0.55;
    final paint = Paint()
      ..color = colour
      ..strokeCap = StrokeCap.round
      ..strokeWidth = w;
    for (var i = 0; i < n; i++) {
      final h = size.height * (0.18 + 0.82 * _shape[i] * level);
      final x = step * (i + 0.5);
      canvas.drawLine(
        Offset(x, size.height / 2 - h / 2 + w / 2),
        Offset(x, size.height / 2 + h / 2 - w / 2),
        paint,
      );
    }
  }

  @override
  bool shouldRepaint(_LevelPainter o) => o.level != level || o.colour != colour;
}

/// ❚❚ of a playing card.
class _PauseBarsPainter extends CustomPainter {
  _PauseBarsPainter(this.colour);

  final Color colour;

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width * 0.28;
    final paint = Paint()..color = colour;
    final r = Radius.circular(w * 0.35);
    canvas.drawRRect(
      RRect.fromRectAndRadius(
        Rect.fromLTWH(size.width * 0.14, 0, w, size.height),
        r,
      ),
      paint,
    );
    canvas.drawRRect(
      RRect.fromRectAndRadius(
        Rect.fromLTWH(size.width * 0.58, 0, w, size.height),
        r,
      ),
      paint,
    );
  }

  @override
  bool shouldRepaint(_PauseBarsPainter o) => o.colour != colour;
}
