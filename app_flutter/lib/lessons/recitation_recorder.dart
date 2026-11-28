import 'dart:async';
import 'dart:io' show File;

import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:path_provider/path_provider.dart';
import 'package:record/record.dart';

/// Microphone of the recitation lesson (screen 09). The page talks to this
/// interface only, so widget tests and the review links use [FakeRecorder]
/// (no platform channel, no microphone).
abstract class RecitationRecorder {
  /// Asks the permission when needed (Android: RECORD_AUDIO). False when the
  /// user refused it.
  Future<bool> ensurePermission();

  /// Starts a new take. Throws when the microphone cannot start.
  Future<void> start();

  /// Stops the take: path (Android) or blob URL (web) of the audio, or null.
  Future<String?> stop();

  /// Drops the take in progress (pause menu, leaving the lesson).
  Future<void> cancel();

  /// Input level 0–1 while recording (from the dBFS of the microphone).
  Stream<double> get level;

  Future<void> dispose();
}

/// Real microphone (`record` package): AAC in a temporary .m4a on Android,
/// Opus/WebM blob on web. The takes live only for the lesson (deleted when
/// it closes): nothing is uploaded or kept (proposal 🟡, plan of 09).
class MicRecorder implements RecitationRecorder {
  final _rec = AudioRecorder();
  final _files = <String>[];
  int _take = 0;

  @override
  Future<bool> ensurePermission() => _rec.hasPermission();

  @override
  Future<void> start() async {
    var path = '';
    if (!kIsWeb) {
      final dir = await getTemporaryDirectory();
      path =
          '${dir.path}/rateel_recitation_${DateTime.now().millisecondsSinceEpoch}_${_take++}.m4a';
      _files.add(path);
    }
    await _rec.start(
      RecordConfig(
        encoder: kIsWeb ? AudioEncoder.opus : AudioEncoder.aacLc,
        numChannels: 1,
        sampleRate: 44100,
        bitRate: 96000,
      ),
      path: path,
    );
  }

  @override
  Future<String?> stop() => _rec.stop();

  @override
  Future<void> cancel() async {
    try {
      if (await _rec.isRecording()) await _rec.cancel();
    } catch (_) {}
  }

  @override
  Stream<double> get level => _rec
      .onAmplitudeChanged(const Duration(milliseconds: 90))
      // dBFS: about −45 (quiet room) … 0 (loud voice close to the phone).
      .map((a) => ((a.current + 45) / 45).clamp(0.0, 1.0));

  @override
  Future<void> dispose() async {
    await cancel();
    await _rec.dispose();
    if (kIsWeb) return;
    for (final f in _files) {
      try {
        await File(f).delete();
      } catch (_) {}
    }
  }
}

/// Recorder without a microphone, for widget tests and the review links
/// (`?reciteState=`): a take is a fake path, the level is a calm wave.
class FakeRecorder implements RecitationRecorder {
  FakeRecorder({this.allowed = true});

  bool allowed;
  bool recording = false;
  int takes = 0;
  final _level = StreamController<double>.broadcast();
  Timer? _timer;

  @override
  Future<bool> ensurePermission() async => allowed;

  @override
  Future<void> start() async {
    recording = true;
    var k = 0;
    _timer?.cancel();
    _timer = Timer.periodic(const Duration(milliseconds: 90), (_) {
      k++;
      _level.add(0.35 + 0.3 * ((k % 7) / 6));
    });
  }

  @override
  Future<String?> stop() async {
    _timer?.cancel();
    recording = false;
    takes++;
    return 'fake://take$takes';
  }

  @override
  Future<void> cancel() async {
    _timer?.cancel();
    recording = false;
  }

  @override
  Stream<double> get level => _level.stream;

  @override
  Future<void> dispose() async {
    _timer?.cancel();
    await _level.close();
  }
}
