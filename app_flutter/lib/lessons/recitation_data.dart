import 'dart:convert';

import 'package:flutter/services.dart' show rootBundle;

import 'listening_data.dart';

/// Content of a recitation lesson (screen 09), `assets/data/recitation/<id>.json`.
/// Mock until real data (`SCREENS.md`, «mock data»): the ayat, their audio
/// (الحصري), word times and rule letters come from the listening data of
/// screen 22 ([source]), so nothing new is bundled.
class RecitationContent {
  const RecitationContent({
    required this.title,
    required this.surah,
    required this.reciter,
    required this.steps,
    required this.ruleColour,
    required this.pointsPerAyah,
    required this.maxSeconds,
  });

  final String title;
  final String surah;
  final String reciter;

  /// One ayah per step; the marks are the letters that carry the rule
  /// (tajweed wheel colour, as 22).
  final List<ListenStep> steps;

  /// Key of the rule colour (`TajweedColors`, e.g. `green`).
  final String? ruleColour;

  /// Points of an ayah recited (proposal 🟡: +10 per ayah, as 22's +10).
  final int pointsPerAyah;

  /// A take stops by itself after this many seconds.
  final int maxSeconds;

  /// Lessons of type `practice` that have recitation content. The others keep
  /// the placeholder lesson until their data exists.
  static const lessons = {'practical-lesson-1'};

  static Future<RecitationContent?> load(String lessonId) async {
    try {
      final raw = await rootBundle.loadString(
        'assets/data/recitation/$lessonId.json',
      );
      final j = jsonDecode(raw) as Map<String, dynamic>;
      final src = await ListenContent.load(j['source'] as String);
      if (src == null) return null;
      final byId = {for (final s in src.steps) s.ayah.id: s};
      final steps = [
        for (final id in (j['ayat'] as List).cast<String>())
          if (byId[id] != null) byId[id]!,
      ];
      if (steps.isEmpty) return null;
      return RecitationContent(
        title: j['title'] as String,
        surah: j['surah'] as String? ?? steps.first.ayah.surah,
        reciter: src.reciter,
        steps: steps,
        ruleColour: src.rule?.colour,
        pointsPerAyah: j['pointsPerAyah'] as int? ?? 10,
        maxSeconds: j['maxSeconds'] as int? ?? 60,
      );
    } catch (_) {
      return null;
    }
  }
}
