import 'dart:async';

import '../help/help_host.dart';
import '../help/lesson_help_pages.dart';

import 'dart:math' as math;
import 'dart:ui' show ImageFilter;

import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:material_ui/material_ui.dart';
import 'package:webview_flutter/webview_flutter.dart';
import 'package:youtube_player_iframe/youtube_player_iframe.dart';

import '../core/haptics.dart';
import '../core/network.dart';
import '../core/screen_decor.dart';
import '../theme/rateel_theme.dart';
import 'lesson_data.dart';
import 'lesson_shell.dart';
import 'lesson_widgets.dart';

/// Review aids (screen 07): `?video=demo` plays a simulated video (the
/// lesson's thumbnail, no network), `?video=none` shows the "video not
/// available" state, `?video=offline` the «no network» state (owner
/// 2026-12-02; a tap on «إعادة المحاولة» brings the video back with the toast
/// «عاد الاتصال»), `?videoAt=0.37` starts the demo at 37%.
String? videoMode;
double videoStartAt = 0;

/// Sections of a lesson video (owner, 2026-11-24): the video stops at the end
/// of each section and the 02 button turns into the pulsing gold play (tap:
/// next section; the last section completes the lesson by itself); a small
/// ‹ button restarts the section, or goes to the previous one from its start. Sections come from the lesson data
/// (`sections: [{start, end}]` in seconds, [Lesson.sections]); a video without them (all of them today, MOCK,
/// `SCREENS.md`) is split in [videoSectionCount] equal parts.
int videoSectionCount = 3;

/// Posters: the YouTube thumbnail of the video (network); these two are also
/// bundled for the offline review captures only.
const _posters = {'BqFxf-WspTc', 'XfDdA9UgOVQ'};

/// Geometry of screen 07 in u (1% of the screen height), measured on
/// `07-lezione-video.webp` and `reference-playing.webp` (1842×854, u = 8.54
/// px). x values are offsets from the screen's centre (921 px).
class VideoMetrics {
  VideoMetrics._();
  // Lobed arch frame (fitted on the reference line: 163–1679 × 16–508 px).
  static const archDx = -88.8;
  static const archW = 177.5;
  static const archTop = 1.9;
  static const archH = 57.6;
  // Not available state.
  static const mosqueDx = -47.5;
  static const mosqueTop = 25.0;
  static const mosqueW = 36.0;
  static const iconCx = 1.2;
  // «إعادة المحاولة» of the offline state and the toast «عاد الاتصال».
  static const retryW = 46.0;
  static const toastW = 40.0;
  static const toastH = 10.0;
  static const toastTop = 62.0;
  static const iconTop = 23.9;
  static const iconW = 28.1;
  static const iconH = 21.9;
  static const titleTop = 47.2;
  static const titleSize = 7.6;
  static const dividerTop = 59.8;
  static const dividerW = 85.0;
  static const dividerH = 4.0;
  static const textTop = 66.4;
  static const textSize = 4.52;
  // Playing state (full screen, owner 2026-11-24).
  static const barCentre = 10.75; // 02: margin 3 + button 15.5 / 2
  static const playTitleSize = 5.0;
  // Corners (cell size and start of the band matched on zoomed crops).
  static const cornerSize = 39.0;
  static const cornerTop = 60.0;
  static const topCornerSize = 30.0;
  static const bandH = 19.6;
  static const bandBottom = 96.0;
  static const bandOpacity = 0.14;
}

Route<bool> videoLessonRoute(
  Lesson lesson,
  int index,
  int count, {
  bool completed = false,
}) => lessonRoute<bool>(
  (context) => VideoLessonPage(
    lesson: lesson,
    index: index,
    count: count,
    completed: completed,
  ),
);

/// Screen 07, video lesson (owner, 2026-11-24): the YouTube video of the
/// lesson inside the gold arch frame, the shared top bar of screen 02 (the
/// capsule follows the video: «n/100»), «تخطي» completes the lesson, the end
/// of the video completes it by itself (Angular). No link, a dead link, an
/// embed error or no network → the reference's «الفيديو غير متاح» state.
/// Returns `true` when the lesson is finished (contract of `lesson_page.dart`).
class VideoLessonPage extends StatefulWidget {
  const VideoLessonPage({
    super.key,
    required this.lesson,
    required this.index,
    required this.count,
    this.completed = false,
  });

  final Lesson lesson;
  final int index;
  final int count;

  /// The lesson was already completed: the button reads «إكمال ✓».
  final bool completed;

  @override
  State<VideoLessonPage> createState() => _VideoLessonPageState();
}

class _VideoLessonPageState extends State<VideoLessonPage>
    with TickerProviderStateMixin, LessonHelpHost {
  // Screen 28 (owner r5): the video pauses while the help is open.
  @override
  String get helpType => 'video';

  @override
  void onHelpChanged(bool open) => _onPaused(open);

  final _shell = GlobalKey<LessonShellState>();
  late final _entry = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 900),
  );
  // Cross-fade not available ↔ playing.
  late final _state = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 400),
  );

  YoutubePlayerController? _yt;
  String? _videoId;
  final _subs = <StreamSubscription<Object?>>[];
  Timer? _timeout;
  Timer? _demo;

  bool _unavailable = false;
  // The unavailable state is a missing network (owner 2026-12-02).
  bool _offline = false;
  bool _retrying = false;
  // Toast «عاد الاتصال» after a successful retry.
  bool _backOnline = false;
  Timer? _toastTimer;
  bool _started = false; // the video has played at least once
  bool _playing = false;
  bool _paused = false; // pause menu of screen 02 open
  bool _finishing = false;
  bool _left = false;
  double _pos = 0; // seconds
  double _dur = 0;
  int _section = 0; // current section (0-based)
  int _reached = 0; // furthest section reached
  bool _sectionEnd = false; // stopped at the end of [_section]

  bool get _demoMode => videoMode == 'demo';

  /// The controls show for 3 s at the start and after a tap, and whenever the
  /// video is stopped (owner, 2026-12-26: nothing over the video).
  bool _awake = true;
  Timer? _sleep;

  bool get _quiet =>
      !_awake &&
      _started &&
      _playing &&
      !_paused &&
      !_finishing &&
      !_sectionEnd &&
      !_unavailable;

  void _wake() {
    _sleep?.cancel();
    if (!_awake) setState(() => _awake = true);
    _sleep = Timer(const Duration(seconds: 3), () {
      if (mounted) setState(() => _awake = false);
    });
  }

  Widget _resting(Widget child) => IgnorePointer(
    ignoring: _quiet,
    child: AnimatedOpacity(
      opacity: _quiet ? 0 : 1,
      duration: const Duration(milliseconds: 300),
      child: child,
    ),
  );

  @override
  void initState() {
    super.initState();
    scheduleFirstHelp(
      delay: const Duration(milliseconds: 1200),
      blocked: () => _left || _finishing,
    );
    final url = widget.lesson.videoUrl;
    _videoId = url == null ? null : YoutubePlayerController.convertUrlToId(url);
    if (videoMode == 'offline') forceOffline = true;
    if (videoMode == 'offline' && _videoId != null) {
      _unavailable = true;
      _offline = true;
    } else if (videoMode == 'none' || _videoId == null) {
      _unavailable = true;
    } else if (_demoMode) {
      _dur = 320;
      _pos = videoStartAt * _dur;
      _section = _sectionAt(_pos);
      _reached = _section;
      _started = true;
      _playing = true;
      _wake();
      _demo = Timer.periodic(const Duration(milliseconds: 250), (_) {
        if (!_playing || _paused || _finishing || _sectionEnd) return;
        setState(() => _pos = (_pos + 0.25).clamp(0, _dur));
        _checkSectionEnd();
      });
    } else {
      _openPlayer(_videoId!);
    }
    _state.value = _unavailable ? 0 : 1;
  }

  bool _precached = false;

  // Raster assets are decoded before the entry runs (a black player or a
  // missing arch popped in after the slide, seen in the demo).
  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_precached) return;
    _precached = true;
    final id = _videoId;
    final assets = [
      'assets/ui/video/arch_frame.webp',
      'assets/ui/video/unavailable_icon.webp',
      'assets/ui/video/corner_bottom_left.webp',
      'assets/ui/video/corner_bottom_right.webp',
      'assets/ui/decor/mosque.webp',
      if (id != null && _posters.contains(id))
        'assets/ui/video/thumbs/$id.webp',
    ];
    _entry.stop();
    Future.wait([for (final a in assets) precacheImage(AssetImage(a), context)])
        .whenComplete(() {
          if (mounted) _entry.forward();
        });
  }

  void _openPlayer(String id) {
    final yt = YoutubePlayerController.fromVideoId(
      videoId: id,
      autoPlay: true,
      params: const YoutubePlayerParams(
        showControls: false,
        showFullscreenButton: false,
        enableCaption: false,
        showVideoAnnotations: false,
        strictRelatedVideos: true,
        pointerEvents: PointerEvents.none,
        interfaceLanguage: 'ar',
        playsInline: true,
      ),
    );
    _yt = yt;
    _subs.add(
      yt.stream.listen((v) {
        if (!mounted) return;
        if (v.hasError) return _setUnavailable();
        final playing = v.playerState == PlayerState.playing;
        // Loading/buffering means the embed works: no "not available".
        if (v.playerState == PlayerState.buffering ||
            v.playerState == PlayerState.cued) {
          _timeout?.cancel();
        }
        if (playing && !_started) {
          _timeout?.cancel();
          _started = true;
        }
        if (playing != _playing) {
          setState(() => _playing = playing);
          if (playing) _wake();
        }
        if (v.playerState == PlayerState.ended) _endSection();
      }),
    );
    _subs.add(
      yt.videoStateStream.listen((s) async {
        if (!mounted) return;
        if (_dur <= 0) {
          final d = await yt.duration;
          if (d > 0 && mounted) _dur = d;
        }
        if (!mounted || _sectionEnd) return;
        if (s.position > Duration.zero && !_started) {
          _timeout?.cancel();
          _started = true;
        }
        setState(() => _pos = s.position.inMilliseconds / 1000);
        _checkSectionEnd();
      }),
    );
    // No network or a blocked embed never reaches «playing».
    _timeout = Timer(const Duration(seconds: 20), () {
      if (!_started) _setUnavailable();
    });
  }

  void _setUnavailable() {
    if (_unavailable || !mounted) return;
    _timeout?.cancel();
    _yt?.pauseVideo();
    setState(() => _unavailable = true);
    _state.reverse();
    // No network rather than a broken video: the offline state with
    // «إعادة المحاولة» (owner 2026-12-02).
    hasNetwork().then((online) {
      if (mounted && !online) setState(() => _offline = true);
    });
  }

  /// «إعادة المحاولة»: back to the video when the network is back, with the
  /// toast «عاد الاتصال»; otherwise a «no» shake of the phone.
  Future<void> _retry() async {
    if (_retrying) return;
    _retrying = true;
    forceOffline = false;
    final online = await hasNetwork();
    _retrying = false;
    if (!mounted) return;
    final id = _videoId;
    if (!online || id == null) {
      Haptics.denied();
      return;
    }
    Haptics.tap();
    setState(() {
      _offline = false;
      _unavailable = false;
      _backOnline = true;
    });
    _state.forward();
    if (_demoMode || videoMode == 'offline') {
      _started = true;
    } else {
      _openPlayer(id);
    }
    _toastTimer?.cancel();
    _toastTimer = Timer(const Duration(milliseconds: 2600), () {
      if (mounted) setState(() => _backOnline = false);
    });
  }

  @override
  void dispose() {
    _sleep?.cancel();
    for (final s in _subs) {
      s.cancel();
    }
    _timeout?.cancel();
    _toastTimer?.cancel();
    _demo?.cancel();
    _yt?.close();
    _entry.dispose();
    _state.dispose();
    super.dispose();
  }

  /// Section starts of the data that fall inside the video (the first is 0).
  List<double>? get _marks {
    final m = widget.lesson.sections;
    if (m == null || m.isEmpty || _dur <= 0) return null;
    // One part only ([0], the course introduction): no stop.
    final inside = [
      0.0,
      for (final x in m)
        if (x > 0.5 && x < _dur - 0.5) x,
    ];
    return inside;
  }

  int get _sections =>
      _marks?.length ?? widget.lesson.sections?.length ?? videoSectionCount;
  double _start(int k) => _marks?[k] ?? _dur * k / _sections;
  double _end(int k) {
    final m = _marks;
    if (m == null) return _dur * (k + 1) / _sections;
    return k + 1 < m.length ? m[k + 1] : _dur;
  }

  int _sectionAt(double pos) {
    if (_dur <= 0) return 0;
    final m = _marks;
    if (m == null) {
      return (pos / _dur * _sections).floor().clamp(0, _sections - 1);
    }
    var k = 0;
    while (k + 1 < m.length && pos >= m[k + 1]) {
      k++;
    }
    return k;
  }

  /// The capsule counts sections «n/N» (owner, 2026-11-24).
  int get _step => _finishing ? _sections : _section + 1;

  void _checkSectionEnd() {
    if (_dur <= 0 || _sectionEnd || _finishing) return;
    if (_pos >= _end(_section) - 0.2) _endSection();
  }

  /// End of a section: the video stops on its last frame and the 02 button
  /// waits (pulsing gold play); after the last section the lesson completes.
  void _endSection() {
    if (_sectionEnd || _finishing || !mounted) return;
    if (_section >= _sections - 1) {
      _finish();
      return;
    }
    _yt?.pauseVideo();
    Haptics.tick();
    setState(() {
      _sectionEnd = true;
      _playing = false;
    });
  }

  void _playFrom(int k) {
    final t = _start(k);
    setState(() {
      _section = k;
      _reached = math.max(_reached, k);
      _sectionEnd = false;
      _pos = t;
      _playing = true;
    });
    _wake();
    if (!_demoMode) {
      _yt?.seekTo(seconds: t, allowSeekAhead: true);
      _yt?.playVideo();
    }
  }

  void _leave(bool done) {
    if (_left || !mounted) return;
    if (ModalRoute.of(context)?.isCurrent != true) return;
    _left = true;
    Navigator.of(context).pop(done);
  }

  /// End of the last section or «تخطي»: the fill reaches the end, the light
  /// runs along the capsule (screen 02), then the lesson leaves with `true`.
  Future<void> _finish() async {
    if (_finishing || _left) return;
    _finishing = true;
    _yt?.pauseVideo();
    _shell.currentState?.lock();
    setState(() {});
    await Future<void>.delayed(const Duration(milliseconds: 320));
    await _shell.currentState?.celebrate();
    // No end card (screen 24) after an explanation: it follows only the
    // practice lessons, test 10 and listening 22 (owner, 2026-11-28).
    if (!mounted) return;
    _leave(true);
  }

  /// ‹ : back to the start of the section, or to the previous section when
  /// already at its start (first 2 s).
  void _back() {
    if (_unavailable || _finishing) return;
    final atStart = !_sectionEnd && _pos < _start(_section) + 2;
    _playFrom(atStart ? math.max(0, _section - 1) : _section);
  }

  void _togglePlay() {
    if (_unavailable || _finishing || _sectionEnd) return;
    // Controls at rest: the first tap only brings them back.
    if (_quiet) return _wake();
    _wake();
    Haptics.tap();
    if (_demoMode) {
      setState(() => _playing = !_playing);
    } else if (_playing) {
      _yt?.pauseVideo();
    } else {
      _yt?.playVideo();
    }
  }

  bool _resumeAfterMenu = false;

  void _onPaused(bool p) {
    setState(() => _paused = p);
    if (p) {
      _resumeAfterMenu = _playing;
      if (!_demoMode) _yt?.pauseVideo();
    } else if (_resumeAfterMenu && !_finishing && !_sectionEnd) {
      _wake();
      if (!_demoMode) _yt?.playVideo();
    }
  }

  void _restart() {
    Haptics.tick();
    _playFrom(0);
  }

  // Entry: frame and arch first, then icon/player, then texts (60 ms steps).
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

  @override
  Widget build(BuildContext context) {
    // Light theme of the app (LIGHT-THEME.md): the shared bar and the page
    // follow it; the video player itself stays dark (Q5).
    final p = appPal(context);
    return withHelp(_shellFor(p), videoHelpPages, p.t);
  }

  Widget _shellFor(AppPal p) {
    return LessonShell(
      key: _shell,
      light: p.t,
      step: _step,
      total: _sections,
      // The YouTube WebView cannot be captured: keep the live blur.
      stillBlur: false,
      waiting: _sectionEnd && !_finishing,
      quiet: _quiet,
      onPlay: () => _playFrom(_section + 1),
      onBack: () => _leave(false),
      onRestart: _restart,
      onPausedChanged: _onPaused,
      onHelp: openHelp,
      onSystemBack: helpHandlesBack,
      child: LayoutBuilder(
        builder: (context, box) {
          final u = box.maxHeight / 100;
          final cx = box.maxWidth / 2;
          const m = VideoMetrics.cornerSize;
          return Stack(
            fit: StackFit.expand,
            clipBehavior: Clip.hardEdge,
            children: [
              const _VideoBackground(key: ValueKey('bg')),
              const Positioned.fill(
                key: ValueKey('girih'),
                child: IgnorePointer(child: ScreenGirih(fadeTop: false)),
              ),
              // Faint lattice band along the bottom (owner's V5, seamless
              // tile; reference: period 89 px = 10.4u, ends at ≈ 96u).
              Positioned(
                key: const ValueKey('band'),
                left: 0,
                right: 0,
                top: u * (VideoMetrics.bandBottom - VideoMetrics.bandH),
                height: u * VideoMetrics.bandH,
                child: IgnorePointer(
                  // The reference's upper row fades out upwards.
                  child: ShaderMask(
                    blendMode: BlendMode.dstIn,
                    shaderCallback: (r) => const LinearGradient(
                      begin: Alignment.topCenter,
                      end: Alignment.bottomCenter,
                      stops: [0, 0.25, 0.45],
                      colors: [
                        Color(0x26000000),
                        Color(0x99000000),
                        Color(0xFF000000),
                      ],
                    ).createShader(r),
                    child: Opacity(
                      opacity: VideoMetrics.bandOpacity,
                      child: ColorFiltered(
                        colorFilter: _cornerTone,
                        child: Image.asset(
                          'assets/ui/video/bottom_band.webp',
                          repeat: ImageRepeat.repeatX,
                          fit: BoxFit.none,
                          scale: 256 / (u * VideoMetrics.bandH),
                          alignment: Alignment.center,
                        ),
                      ),
                    ),
                  ),
                ),
              ),
              // Faint lattice in the top corners too (reference: x ≤ 18u,
              // y ≤ 21u, ≈ 35% of the bottom corners): the bottom corners
              // flipped.
              for (final (k, left) in [('cornerTL', true), ('cornerTR', false)])
                Positioned(
                  key: ValueKey(k),
                  left: left ? 0 : null,
                  right: left ? null : 0,
                  top: 0,
                  width: u * VideoMetrics.topCornerSize,
                  height: u * VideoMetrics.topCornerSize,
                  child: IgnorePointer(
                    child: Opacity(
                      opacity: 0.38,
                      child: Transform.flip(
                        flipY: true,
                        child: ColorFiltered(
                          colorFilter: _cornerTone,
                          child: Image.asset(
                            'assets/ui/video/corner_bottom_${left ? 'left' : 'right'}.webp',
                          ),
                        ),
                      ),
                    ),
                  ),
                ),
              Positioned(
                key: const ValueKey('cornerL'),
                left: 0,
                top: u * VideoMetrics.cornerTop,
                width: u * m,
                height: u * m,
                child: IgnorePointer(
                  // The reference's lattice dims towards the bottom edge
                  // (visible to ≈ 89u, gone at the edge).
                  child: ShaderMask(
                    blendMode: BlendMode.dstIn,
                    shaderCallback: (r) => const LinearGradient(
                      begin: Alignment.topCenter,
                      end: Alignment.bottomCenter,
                      stops: [0.7, 0.79, 0.87, 0.97],
                      colors: [
                        Color(0xFF000000),
                        Color(0x8C000000),
                        Color(0x33000000),
                        Color(0x00000000),
                      ],
                    ).createShader(r),
                    // Faded towards the inside (owner, 2026-11-24): the
                    // lattice must not compete with «تخطي», above all on
                    // the left, where the buttons are (owner, RTL).
                    child: ShaderMask(
                      blendMode: BlendMode.dstIn,
                      shaderCallback: (r) => const LinearGradient(
                        begin: Alignment.centerLeft,
                        end: Alignment.centerRight,
                        stops: [0, 0.22, 0.5],
                        colors: [
                          Color(0xFF000000),
                          Color(0x80000000),
                          Color(0x00000000),
                        ],
                      ).createShader(r),
                      child: ColorFiltered(
                        colorFilter: _cornerTone,
                        child: Image.asset(
                          'assets/ui/video/corner_bottom_left.webp',
                        ),
                      ),
                    ),
                  ),
                ),
              ),
              Positioned(
                key: const ValueKey('cornerR'),
                right: 0,
                top: u * VideoMetrics.cornerTop,
                width: u * m,
                height: u * m,
                child: IgnorePointer(
                  // The reference's lattice dims towards the bottom edge
                  // (visible to ≈ 89u, gone at the edge).
                  child: ShaderMask(
                    blendMode: BlendMode.dstIn,
                    shaderCallback: (r) => const LinearGradient(
                      begin: Alignment.topCenter,
                      end: Alignment.bottomCenter,
                      stops: [0.7, 0.79, 0.87, 0.97],
                      colors: [
                        Color(0xFF000000),
                        Color(0x8C000000),
                        Color(0x33000000),
                        Color(0x00000000),
                      ],
                    ).createShader(r),
                    // Faded towards the inside (owner, 2026-11-24): the
                    // lattice must not compete with «تخطي», above all on
                    // the left, where the buttons are (owner, RTL).
                    child: ShaderMask(
                      blendMode: BlendMode.dstIn,
                      shaderCallback: (r) => const LinearGradient(
                        begin: Alignment.centerRight,
                        end: Alignment.centerLeft,
                        stops: [0, 0.45, 0.8],
                        colors: [
                          Color(0xFF000000),
                          Color(0xB3000000),
                          Color(0x00000000),
                        ],
                      ).createShader(r),
                      child: ColorFiltered(
                        colorFilter: _cornerTone,
                        child: Image.asset(
                          'assets/ui/video/corner_bottom_right.webp',
                        ),
                      ),
                    ),
                  ),
                ),
              ),
              Positioned(
                key: const ValueKey('arch'),
                left: cx + u * VideoMetrics.archDx,
                top: u * VideoMetrics.archTop,
                width: u * VideoMetrics.archW,
                height: u * VideoMetrics.archH,
                child: _enter(
                  0,
                  // The reference's line is bright at the apex and dims
                  // down the lobes (#FFE48F → #B68C2D → #404622).
                  IgnorePointer(
                    child: ShaderMask(
                      blendMode: BlendMode.dstIn,
                      shaderCallback: (r) => const LinearGradient(
                        begin: Alignment.topCenter,
                        end: Alignment.bottomCenter,
                        stops: [0, 0.2, 0.36, 0.55, 0.8, 1],
                        colors: [
                          Color(0xFF000000),
                          Color(0xF2000000),
                          Color(0xA6000000),
                          Color(0x38000000),
                          Color(0x1A000000),
                          Color(0x00000000),
                        ],
                      ).createShader(r),
                      child: appPal(context).light
                          // Light theme (owner, 2026-11-30, review page
                          // 07n): the dark green inside turns cream, the gold
                          // line a warm gold-brown (luminance inverted).
                          ? ColorFiltered(
                              colorFilter: _archLight,
                              child: Image.asset(
                                'assets/ui/video/arch_frame.webp',
                                fit: BoxFit.fill,
                              ),
                            )
                          : Image.asset(
                              'assets/ui/video/arch_frame.webp',
                              fit: BoxFit.fill,
                            ),
                    ),
                  ),
                ),
              ),
              // Not available.
              ..._fade(false, _unavailableLayer(u, cx)),
              // Playing.
              ..._fade(true, _playingLayer(u, cx)),
              Positioned(
                key: const ValueKey('skip'),
                left: u * SkipMetrics.side,
                top: u * SkipMetrics.top,
                width: u * SkipMetrics.width,
                height: u * SkipMetrics.height,
                child: _resting(
                  _enter(
                    4,
                    SkipButton(
                      u: u,
                      completed: widget.completed,
                      light: appPal(context).t,
                      cream: true,
                      onTap: _finish,
                    ),
                  ),
                ),
              ),
              // Toast «عاد الاتصال» after a retry (owner 2026-12-02): the
              // glass pill of the lessons, not tappable.
              Positioned(
                key: const ValueKey('toast'),
                left: cx - u * VideoMetrics.toastW / 2,
                top: u * VideoMetrics.toastTop,
                width: u * VideoMetrics.toastW,
                height: u * VideoMetrics.toastH,
                child: IgnorePointer(
                  child: AnimatedOpacity(
                    opacity: _backOnline ? 1 : 0,
                    duration: const Duration(milliseconds: 300),
                    child: AnimatedSlide(
                      offset: _backOnline ? Offset.zero : const Offset(0, 0.4),
                      duration: const Duration(milliseconds: 300),
                      curve: Curves.easeOutCubic,
                      child: LessonPill(
                        u: u,
                        label: 'عاد الاتصال',
                        glyph: PillGlyph.check,
                        height: VideoMetrics.toastH,
                        onTap: () {},
                        light: appPal(context).t,
                        cream: true,
                      ),
                    ),
                  ),
                ),
              ),
            ],
          );
        },
      ),
    );
  }

  /// Wraps the layer's children in the not-available ↔ playing cross-fade.
  List<Widget> _fade(bool playing, List<Widget> layer) => [
    for (final w in layer)
      if (w is Positioned)
        Positioned(
          key: w.key,
          left: w.left,
          top: w.top,
          right: w.right,
          bottom: w.bottom,
          width: w.width,
          height: w.height,
          child: AnimatedBuilder(
            animation: _state,
            child: w.child,
            builder: (context, child) {
              final v = playing ? _state.value : 1 - _state.value;
              if (v == 0) return const SizedBox.shrink();
              return IgnorePointer(
                ignoring: v < 1,
                child: Opacity(opacity: v, child: child),
              );
            },
          ),
        ),
  ];

  List<Widget> _unavailableLayer(double u, double cx) {
    final iconW = u * VideoMetrics.iconW;
    return [
      Positioned(
        key: const ValueKey('mosque'),
        left: cx + u * VideoMetrics.mosqueDx,
        top: u * VideoMetrics.mosqueTop,
        width: u * VideoMetrics.mosqueW,
        child: _enter(
          1,
          IgnorePointer(
            child: ShaderMask(
              blendMode: BlendMode.dstIn,
              shaderCallback: (r) => const LinearGradient(
                begin: Alignment.topCenter,
                end: Alignment.bottomCenter,
                stops: [0.7, 1],
                colors: [Color(0xFF000000), Color(0x00000000)],
              ).createShader(r),
              child: ColorFiltered(
                colorFilter: appPal(context).light
                    ? const ColorFilter.mode(
                        RateelLight.mosque,
                        BlendMode.srcIn,
                      )
                    : _mosqueTone,
                child: Image.asset('assets/ui/decor/mosque.webp'),
              ),
            ),
          ),
        ),
      ),
      Positioned(
        key: const ValueKey('icon'),
        left: cx + u * VideoMetrics.iconCx - iconW / 2,
        top: u * VideoMetrics.iconTop,
        width: iconW,
        height: u * VideoMetrics.iconH,
        child: _enter(
          2,
          ColorFiltered(
            colorFilter: _iconTone,
            child: Image.asset(
              _offline
                  ? 'assets/ui/video/offline_icon.webp'
                  : 'assets/ui/video/unavailable_icon.webp',
              fit: BoxFit.contain,
            ),
          ),
        ),
      ),
      Positioned(
        key: const ValueKey('naTitle'),
        left: 0,
        right: 0,
        top: u * VideoMetrics.titleTop,
        child: _enter(
          3,
          Text(
            _offline ? 'لا يوجد اتصال بالإنترنت' : 'الفيديو غير متاح',
            textAlign: TextAlign.center,
            textDirection: TextDirection.rtl,
            style: readex(
              u * VideoMetrics.titleSize,
              weight: 600,
              color: appPal(context).c(titleCream, RateelLight.titleInk),
            ).copyWith(shadows: appPal(context).light ? null : titleShadows(u)),
          ),
        ),
      ),
      Positioned(
        key: const ValueKey('divider'),
        left: cx - u * VideoMetrics.dividerW / 2,
        top: u * VideoMetrics.dividerTop,
        width: u * VideoMetrics.dividerW,
        height: u * VideoMetrics.dividerH,
        child: _enter(3, GoldDivider(u: u, copperInLight: true)),
      ),
      Positioned(
        key: const ValueKey('naText'),
        left: 0,
        right: 0,
        top: u * VideoMetrics.textTop,
        child: _enter(
          4,
          Text(
            _offline
                ? 'تحقّق من الاتصال ثم أعد المحاولة.'
                : 'عذرًا، هذا الفيديو غير متاح حاليًا.',
            textAlign: TextAlign.center,
            textDirection: TextDirection.rtl,
            style: readex(
              u * VideoMetrics.textSize,
              weight: 340,
              color: appPal(context).c(
                RateelColors.cream.withValues(alpha: 0.82),
                RateelLight.inkSoft,
              ),
            ),
          ),
        ),
      ),
      // «إعادة المحاولة» (offline only), on the row of «تخطي», centred.
      Positioned(
        key: const ValueKey('retry'),
        left: cx - u * VideoMetrics.retryW / 2,
        top: u * SkipMetrics.top,
        width: u * VideoMetrics.retryW,
        height: u * SkipMetrics.height,
        child: _enter(
          4,
          AnimatedOpacity(
            opacity: _offline ? 1 : 0,
            duration: const Duration(milliseconds: 250),
            child: IgnorePointer(
              ignoring: !_offline,
              child: LessonPill(
                u: u,
                label: 'إعادة المحاولة',
                glyph: PillGlyph.replay,
                // The glass pill of «تخطي» (rim, glow, shadow) with the gold
                // fill of the main action (owner 2026-12-02).
                goldFill: true,
                onTap: _retry,
                light: appPal(context).t,
                cream: true,
              ),
            ),
          ),
        ),
      ),
    ];
  }

  /// Playing (owner, 2026-11-24, «as Simply Piano»): the video fills the
  /// screen, no time line; controls on soft dark gradients, at rest while it
  /// plays (2026-12-26): the 02 bar,
  /// the lesson title, «تخطي» and the small ‹ (restart the section / go back).
  List<Widget> _playingLayer(double u, double cx) {
    return [
      Positioned.fill(key: const ValueKey('video'), child: _player(u)),
      // Legibility of the controls on any video frame.
      Positioned.fill(
        key: const ValueKey('shade'),
        child: _resting(
          const IgnorePointer(
            child: DecoratedBox(
              decoration: BoxDecoration(
                gradient: LinearGradient(
                  begin: Alignment.topCenter,
                  end: Alignment.bottomCenter,
                  stops: [0, 0.26, 0.66, 1],
                  colors: [
                    Color(0xC7000000),
                    Color(0x00000000),
                    Color(0x00000000),
                    Color(0x8C000000),
                  ],
                ),
              ),
            ),
          ),
        ),
      ),
      Positioned(
        key: const ValueKey('playTitle'),
        left: u * (LessonBarMetrics.margin + LessonBarMetrics.capsuleW + 3),
        right: u * (LessonBarMetrics.margin + LessonBarMetrics.button + 3),
        top: u * (VideoMetrics.barCentre - VideoMetrics.playTitleSize * 0.66),
        child: _resting(
          _enter(
            1,
            IgnorePointer(
              child: Text(
                widget.lesson.title,
                textAlign: TextAlign.center,
                textDirection: TextDirection.rtl,
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
                style: readex(
                  u * VideoMetrics.playTitleSize,
                  weight: 560,
                  // Over the video in both themes: cream with its shadow
                  // (owner, decision page r5, 2026-12-01).
                  color: titleCream,
                ).copyWith(shadows: titleShadows(u)),
              ),
            ),
          ),
        ),
      ),
      Positioned(
        key: const ValueKey('back'),
        left: u * (SkipMetrics.side + SkipMetrics.width + 3),
        top: u * SkipMetrics.top,
        width: u * SkipMetrics.height,
        height: u * SkipMetrics.height,
        child: _resting(
          _enter(
            3,
            LessonRoundButton(
              u: u,
              label: 'أعد القسم',
              glyph: PillGlyph.previous,
              light: appPal(context).t,
              cream: true,
              onTap: _back,
            ),
          ),
        ),
      ),
    ];
  }

  /// The video grows to fill the screen, as far as no text of the lesson
  /// leaves it ([LessonVideo.crop], owner 2026-12-26); what is left at the
  /// sides takes the colours of the video, never black. The poster stays on top until the video plays and while the pause
  /// menu is open (the platform view cannot be blurred by the 02 veil).
  Widget _player(double u) {
    final id = _videoId;
    final bundled = id != null && _posters.contains(id)
        ? Image.asset('assets/ui/video/thumbs/$id.webp', fit: BoxFit.contain)
        : const SizedBox.expand();
    final poster = id == null
        ? bundled
        // 16:9 maxres thumbnail; the 4:3 one has black bands baked in.
        : Image.network(
            YoutubePlayerController.getThumbnail(
              videoId: id,
              quality: ThumbnailQuality.max,
              format: ThumbnailFormat.jpeg,
            ),
            fit: BoxFit.cover,
            errorBuilder: (context, error, stack) => Image.network(
              YoutubePlayerController.getThumbnail(
                videoId: id,
                quality: ThumbnailQuality.high,
                format: ThumbnailFormat.jpeg,
              ),
              fit: BoxFit.cover,
              errorBuilder: (context, error, stack) => bundled,
            ),
          );
    final showPoster = _demoMode || !_started || _paused;
    return GestureDetector(
      behavior: HitTestBehavior.opaque,
      onTap: _togglePlay,
      child: _VideoFill(
        crop: lessonVideoById(id)?.crop ?? 0,
        around: poster,
        child: Stack(
          fit: StackFit.expand,
          children: [
            if (_yt != null && !_unavailable)
              IgnorePointer(child: _InlineYoutube(controller: _yt!)),
            AnimatedOpacity(
              opacity: showPoster ? 1 : 0,
              duration: const Duration(milliseconds: 250),
              child: poster,
            ),
            // Paused by a tap on the video: a play disc.
            AnimatedOpacity(
              opacity: !_playing && !_paused && !_finishing && !_sectionEnd
                  ? 1
                  : 0,
              duration: const Duration(milliseconds: 200),
              child: Center(
                child: SizedBox(
                  width: u * 13,
                  height: u * 13,
                  child: const CustomPaint(painter: _PlayDiscPainter()),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

/// Lays the 16:9 [child] over the whole screen, cutting at most [crop] % of
/// its height above and below; [around], blurred, colours the sides.
class _VideoFill extends StatelessWidget {
  const _VideoFill({
    required this.crop,
    required this.around,
    required this.child,
  });

  final double crop;
  final Widget around;
  final Widget child;

  @override
  Widget build(BuildContext context) => LayoutBuilder(
    builder: (context, box) {
      final w = box.maxWidth;
      final h = box.maxHeight;
      final need = math.max(1.0, w / (h * 16 / 9));
      final scale = math.min(need, 1 / (1 - 2 * crop / 100));
      // Narrower than 16:9 (rare: the tablets have the 16:9 frame): whole.
      final vw = math.min(w, h * 16 / 9 * scale);
      return ClipRect(
        child: Stack(
          fit: StackFit.expand,
          children: [
            const ColoredBox(color: RateelColors.bgBottom),
            if (vw < w - 0.5) ...[
              RepaintBoundary(
                child: ImageFiltered(
                  imageFilter: ImageFilter.blur(
                    sigmaX: h * .07,
                    sigmaY: h * .07,
                  ),
                  child: Transform.scale(scale: 1.25, child: around),
                ),
              ),
              const ColoredBox(color: Color(0x59001A14)),
            ],
            OverflowBox(
              minWidth: vw,
              maxWidth: vw,
              minHeight: vw * 9 / 16,
              maxHeight: vw * 9 / 16,
              child: child,
            ),
          ],
        ),
      );
    },
  );
}

/// Background of the lesson screens: radial, lighter in the centre (ref 07).
class _VideoBackground extends StatelessWidget {
  const _VideoBackground({super.key});

  @override
  Widget build(BuildContext context) => DecoratedBox(
    decoration: BoxDecoration(
      gradient: RadialGradient(
        radius: 0.9,
        colors: [
          appPal(context).c(RateelColors.videoBgCentre, RateelLight.bgCentre),
          appPal(context).c(RateelColors.videoBgEdge, RateelLight.bgEdge),
        ],
      ),
    ),
  );
}

/// Play disc shown on the paused video: cream glass disc, gold triangle.
class _PlayDiscPainter extends CustomPainter {
  const _PlayDiscPainter();

  @override
  void paint(Canvas canvas, Size size) {
    final c = size.center(Offset.zero);
    final r = size.width / 2;
    canvas.drawCircle(
      c,
      r,
      Paint()..color = const Color(0xFF00140E).withValues(alpha: 0.55),
    );
    canvas.drawCircle(
      c,
      r,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = r * 0.06
        ..color = RateelColors.videoPlayerRimTop,
    );
    final s = r * 0.42;
    final tri = Path()
      ..moveTo(c.dx - s * 0.7, c.dy - s)
      ..lineTo(c.dx + s, c.dy)
      ..lineTo(c.dx - s * 0.7, c.dy + s)
      ..close();
    canvas.drawPath(tri, Paint()..color = RateelColors.videoKnob);
  }

  @override
  bool shouldRepaint(_PlayDiscPainter o) => false;
}

/// Tones measured on reference 07 (owner's assets are brighter than the
/// reference): icon clapper #E7D8B4 → #CFAE65, badge #CD9C38; corners olive
/// gold #A5933C fading out; mosque dome #4E7743.
ColorFilter _scale(double r, double g, double b, {double sat = 1}) {
  const lr = 0.2126, lg = 0.7152, lb = 0.0722;
  final s = sat, t = 1 - sat;
  return ColorFilter.matrix([
    r * (t * lr + s), r * t * lg, r * t * lb, 0, 0, //
    g * t * lr, g * (t * lg + s), g * t * lb, 0, 0, //
    b * t * lr, b * t * lg, b * (t * lb + s), 0, 0, //
    0, 0, 0, 1, 0, //
  ]);
}

final _iconTone = _scale(0.9, 0.88, 0.9, sat: 0.82);
final _cornerTone = _scale(0.66, 0.64, 0.8);
final _mosqueTone = _scale(1.32, 1.21, 1.08);

/// Arch of 07 in the light theme: each channel is a falling line of the
/// luminance (dark → cream #F7F0E3, gold → #C79545).
ColorFilter _invertTo(List<(double, double)> rgb) {
  const y = [0.3, 0.59, 0.11];
  return ColorFilter.matrix([
    for (final (slope, base) in rgb) ...[
      -slope * y[0],
      -slope * y[1],
      -slope * y[2],
      0,
      base * 255,
    ],
    0,
    0,
    0,
    1,
    0,
  ]);
}

final _archLight = _invertTo([(0.27, 1.01), (0.514, 1.017), (0.886, 1.023)]);

/// The YouTube embed inside the page, under the lesson controls (owner's
/// phone test: the package's `YoutubePlayer` draws the WebView in an overlay
/// above the whole route on Android, covering the capsule and «تخطي»). On
/// mobile the controller's WebView is placed directly in the tree; on the web
/// the package's player is already inline.
class _InlineYoutube extends StatefulWidget {
  const _InlineYoutube({required this.controller});

  final YoutubePlayerController controller;

  @override
  State<_InlineYoutube> createState() => _InlineYoutubeState();
}

class _InlineYoutubeState extends State<_InlineYoutube> {
  @override
  void initState() {
    super.initState();
    if (!kIsWeb) {
      widget.controller.initWithParams(params: widget.controller.params);
      widget.controller.webViewController.setBackgroundColor(Colors.black);
    }
  }

  @override
  Widget build(BuildContext context) {
    if (kIsWeb) {
      return YoutubePlayer(
        controller: widget.controller,
        autoFullScreen: false,
        enableFullScreenOnVerticalDrag: false,
        backgroundColor: Colors.black,
      );
    }
    return WebViewWidget(controller: widget.controller.webViewController);
  }
}
