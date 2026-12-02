import 'dart:convert';

import '../core/tashkeel.dart';

import 'package:flutter/services.dart' show rootBundle;
import 'package:material_ui/material_ui.dart';

import '../core/haptics.dart';
import '../core/screen_decor.dart';
import '../lessons/lesson_decor.dart';
import '../lessons/lesson_shell.dart' show lessonRoute;
import '../lessons/lesson_widgets.dart';
import '../lessons/reading_data.dart' show readingLight, TajweedColors;
import '../lessons/reading_lesson_page.dart' show RulesSearchField;
import '../theme/rateel_theme.dart';

/// Rules glossary «أحكام التجويد» (owner 2026-12-02, missing screens): every
/// rule of the tajweed units with its definition, letters, Quranic examples
/// and summary — the same texts as the lesson videos
/// (`assets/data/glossary.json`, built by `tools/content/build_glossary.py`
/// from the 66 lesson scripts). Opened from the 08 panel «قواعد التجويد»
/// («كل الأحكام»). Built from the app's pieces: the lesson background, the
/// round button of 02, the 08 panel (search, rows with the colour dot) on the
/// right and the gold lesson card for the selected rule on the left.
/// Review aid `?glossary=1` (`&rule=U5.L7`).
class GlossaryRule {
  const GlossaryRule({
    required this.id,
    required this.title,
    required this.section,
    required this.colour,
    this.term,
    this.sentence,
    this.note,
    this.letters = const [],
    this.examples = const [],
    this.points = const [],
  });

  factory GlossaryRule.fromJson(Map<String, dynamic> j) => GlossaryRule(
    id: j['id'] as String,
    title: lessonText(j['title'] as String),
    section: lessonText(j['section'] as String? ?? ''),
    colour: _colour(j['colour'] as String?),
    term: j['term'] as String?,
    sentence: lessonTextOrNull(j['sentence'] as String?),
    note: lessonTextOrNull(j['note'] as String?),
    letters: [for (final s in (j['letters'] as List? ?? const [])) '$s'],
    examples: [for (final s in (j['examples'] as List? ?? const [])) '$s'],
    points: [
      for (final s in (j['points'] as List? ?? const [])) lessonText('$s'),
    ],
  );

  final String id;
  final String title;
  final String section;

  /// The rule's tajweed colour; null: the app gold.
  final Color? colour;
  final String? term;
  final String? sentence;
  final String? note;
  final List<String> letters;
  final List<String> examples;
  final List<String> points;

  static Color? _colour(String? k) => switch (k) {
    'ghunna' => TajweedColors.ghunna,
    'silent' => TajweedColors.silent,
    'qalqala' => TajweedColors.qalqala,
    'maddWajib' => TajweedColors.maddWajib,
    'maddArid' => TajweedColors.maddArid,
    'maddLazim' => TajweedColors.maddLazim,
    'maddSila' => TajweedColors.maddSila,
    _ => null,
  };
}

Future<List<GlossaryRule>> loadGlossary() async {
  try {
    final raw = await rootBundle.loadString('assets/data/glossary.json');
    final j = jsonDecode(raw) as Map<String, dynamic>;
    return [
      for (final r in j['rules'] as List)
        GlossaryRule.fromJson(r as Map<String, dynamic>),
    ];
  } catch (_) {
    return const [];
  }
}

/// Review aid: `?glossary=1&rule=U5.L7`.
String? glossaryStartRule;

Route<void> glossaryRoute({String? rule}) =>
    lessonRoute<void>((context) => GlossaryScreen(startRule: rule));

class GlossaryScreen extends StatefulWidget {
  const GlossaryScreen({super.key, this.startRule});

  final String? startRule;

  @override
  State<GlossaryScreen> createState() => _GlossaryScreenState();
}

class _GlossaryScreenState extends State<GlossaryScreen>
    with SingleTickerProviderStateMixin {
  List<GlossaryRule> _rules = const [];
  String? _selected;
  String _query = '';
  // The selected row, brought into view when the page opens.
  final _selectedKey = GlobalKey();
  late final _entry = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 700),
  );

  @override
  void initState() {
    super.initState();
    loadGlossary().then((r) {
      if (!mounted) return;
      final start = widget.startRule ?? glossaryStartRule;
      setState(() {
        _rules = r;
        _selected = r.any((e) => e.id == start)
            ? start
            : (r.isEmpty ? null : r.first.id);
      });
      _entry.forward();
      WidgetsBinding.instance.addPostFrameCallback((_) {
        final c = _selectedKey.currentContext;
        if (c != null) {
          Scrollable.ensureVisible(c, alignment: 0.3);
        }
      });
    });
  }

  @override
  void dispose() {
    _entry.dispose();
    super.dispose();
  }

  GlossaryRule? get _rule {
    for (final r in _rules) {
      if (r.id == _selected) return r;
    }
    return null;
  }

  @override
  Widget build(BuildContext context) => ValueListenableBuilder<bool>(
    valueListenable: readingLight,
    builder: (context, light, _) {
      final p = LessonPal(light ? 1 : 0);
      return LayoutBuilder(
        builder: (context, box) {
          final u = box.maxHeight / 100;
          final w = box.maxWidth;
          final ink = p.c(RateelColors.leaderText, RateelColors.readLInk);
          final listW = u * 62;
          // Arabic page: start = right for every column and list.
          return Directionality(
            textDirection: TextDirection.rtl,
            child: Material(
              color: Colors.transparent,
              child: Stack(
                children: [
                  Positioned.fill(
                    child: LessonBackground(p: p, u: u),
                  ),
                  // Title «أحكام التجويد» with the gold divider.
                  Positioned(
                    left: 0,
                    right: 0,
                    top: u * 2.4,
                    height: u * 9,
                    child: Center(
                      child: Text(
                        'أحكام التجويد',
                        textDirection: TextDirection.rtl,
                        style: readex(
                          u * 6.2,
                          weight: 700,
                          color: ink,
                        ).copyWith(shadows: p.t > 0.5 ? null : titleShadows(u)),
                      ),
                    ),
                  ),
                  Positioned(
                    left: w / 2 - u * 30,
                    width: u * 60,
                    top: u * 11.2,
                    height: u * 3,
                    child: GoldDivider(u: u, copperInLight: true),
                  ),
                  // Back: the round button of the lesson bar (02).
                  Positioned(
                    right: u * 3,
                    top: u * 3,
                    width: u * 12,
                    height: u * 12,
                    child: LessonRoundButton(
                      u: u,
                      label: 'رجوع',
                      glyph: PillGlyph.previous, // back points right in Arabic
                      light: p.t,
                      onTap: () => Navigator.of(context).maybePop(),
                    ),
                  ),
                  // List of the rules (right), as the 08 panel.
                  Positioned(
                    right: u * 3,
                    top: u * 17,
                    bottom: u * 4,
                    width: listW,
                    child: FadeTransition(
                      opacity: _entry,
                      child: _list(p, u, ink),
                    ),
                  ),
                  // The selected rule (left) on the gold card.
                  Positioned(
                    left: u * 4,
                    right: u * 3 + listW + u * 3,
                    top: u * 17,
                    bottom: u * 4,
                    child: FadeTransition(
                      opacity: _entry,
                      child: AnimatedSwitcher(
                        duration: const Duration(milliseconds: 260),
                        child: _rule == null
                            ? const SizedBox.shrink()
                            : _RuleCard(
                                key: ValueKey(_selected),
                                p: p,
                                u: u,
                                rule: _rule!,
                              ),
                      ),
                    ),
                  ),
                ],
              ),
            ),
          );
        },
      );
    },
  );

  Widget _list(LessonPal p, double u, Color ink) {
    final soft = p.c(
      RateelColors.cream.withValues(alpha: 0.82),
      RateelColors.readLInk.withValues(alpha: 0.75),
    );
    final q = _query.trim();
    final rules = [
      for (final r in _rules)
        if (q.isEmpty ||
            r.title.contains(q) ||
            (r.sentence ?? '').contains(q) ||
            r.section.contains(q))
          r,
    ];
    final items = <Widget>[];
    String? section;
    for (final r in rules) {
      if (r.section != section) {
        section = r.section;
        items.add(
          Padding(
            padding: EdgeInsets.fromLTRB(u, u * 1.6, u, u * 0.8),
            child: Text(
              section,
              textDirection: TextDirection.rtl,
              style: readex(
                u * 2.9,
                weight: 600,
                color: p.c(RateelColors.gold, RateelLight.goldDeep),
              ),
            ),
          ),
        );
      }
      final on = r.id == _selected;
      final dot = r.colour ?? p.c(RateelColors.gold, RateelLight.goldDeep);
      items.add(
        Padding(
          key: on ? _selectedKey : null,
          padding: EdgeInsets.only(bottom: u * 1.2),
          child: GestureDetector(
            onTap: () {
              Haptics.tap();
              setState(() => _selected = r.id);
            },
            child: Container(
              padding: EdgeInsets.fromLTRB(u * 2.4, u * 1.4, u * 2.0, u * 1.4),
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(u * 2.6),
                color: p.c(
                  RateelColors.readToolFill,
                  RateelColors.readLToolFill,
                ),
                border: Border.all(
                  color: on
                      ? p.c(RateelColors.videoSkipRim, RateelColors.readLCopper)
                      : p.c(
                          RateelColors.readToolRimTop,
                          RateelColors.readLPillRim,
                        ),
                  width: u * (on ? 0.35 : 0.25),
                ),
              ),
              child: Row(
                textDirection: TextDirection.rtl,
                children: [
                  Container(
                    width: u * 2.4,
                    height: u * 2.4,
                    decoration: BoxDecoration(
                      shape: BoxShape.circle,
                      color: dot,
                      boxShadow: [
                        BoxShadow(
                          color: dot.withValues(alpha: 0.5),
                          blurRadius: u * 0.8,
                        ),
                      ],
                    ),
                  ),
                  SizedBox(width: u * 2.2),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        Text(
                          r.title,
                          textDirection: TextDirection.rtl,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: readex(
                            u * 3.6,
                            weight: 600,
                            color: ink,
                          ).copyWith(height: 1.3),
                        ),
                        if (r.sentence != null)
                          Text(
                            r.sentence!,
                            textDirection: TextDirection.rtl,
                            maxLines: 1,
                            overflow: TextOverflow.ellipsis,
                            style: readex(
                              u * 2.6,
                              weight: 360,
                              color: soft,
                            ).copyWith(height: 1.35),
                          ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      );
    }
    return DecoratedBox(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(u * 3.2),
        gradient: LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [
            p.c(RateelColors.readCardTop, RateelColors.readLCardTop),
            p.c(RateelColors.readCardBottom, RateelColors.readLCardBottom),
          ],
        ),
        border: Border.all(
          color: p.c(
            RateelColors.readCardRimSide,
            RateelColors.readLCardRimSide,
          ),
          width: u * 0.3,
        ),
        boxShadow: [
          BoxShadow(
            color: p
                .c(RateelColors.videoSkipRim, const Color(0xFF8A6A4A))
                .withValues(alpha: p.d(0.35, 0.18)),
            blurRadius: u * 2.2,
          ),
        ],
      ),
      child: Padding(
        padding: EdgeInsets.fromLTRB(u * 2.8, u * 2.4, u * 2.8, u * 1.2),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            RulesSearchField(
              p: p,
              u: u,
              onChanged: (s) => setState(() => _query = s),
            ),
            SizedBox(height: u * 1.2),
            Expanded(
              child: rules.isEmpty
                  ? Center(
                      child: Text(
                        _rules.isEmpty ? '' : 'لا توجد نتائج للبحث',
                        textDirection: TextDirection.rtl,
                        style: readex(u * 3.2, weight: 400, color: soft),
                      ),
                    )
                  // All built (55 rows), so the selected one can be scrolled
                  // into view.
                  : SingleChildScrollView(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.stretch,
                        children: items,
                      ),
                    ),
            ),
          ],
        ),
      ),
    );
  }
}

/// The selected rule on the gold card of the lessons: the name with its
/// colour dot, the unit, the definition, the letters, the Quranic examples and
/// the lesson's summary. Scrolls inside the card.
class _RuleCard extends StatelessWidget {
  const _RuleCard({
    super.key,
    required this.p,
    required this.u,
    required this.rule,
  });

  final LessonPal p;
  final double u;
  final GlossaryRule rule;

  @override
  Widget build(BuildContext context) {
    final ink = p.c(RateelColors.leaderText, RateelColors.readLInk);
    final soft = ink.withValues(alpha: 0.82);
    final gold = p.c(RateelColors.gold, RateelLight.goldDeep);
    final dot = rule.colour ?? gold;
    Widget heading(String s) => Padding(
      padding: EdgeInsets.only(top: u * 2.4, bottom: u * 1.2),
      child: Text(
        s,
        textDirection: TextDirection.rtl,
        style: readex(u * 3.2, weight: 600, color: gold),
      ),
    );
    Widget chip(String s, {bool quran = false}) => Container(
      padding: EdgeInsets.symmetric(
        horizontal: u * (quran ? 2.4 : 1.6),
        vertical: u * (quran ? 0.6 : 0.8),
      ),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(u * 2.4),
        color: p.c(RateelColors.readToolFill, RateelColors.readLToolFill),
        border: Border.all(
          color: p.c(RateelColors.readToolRimTop, RateelColors.readLPillRim),
          width: u * 0.22,
        ),
      ),
      child: Text(
        s,
        textDirection: TextDirection.rtl,
        style: quran
            ? TextStyle(
                fontFamily: 'AmiriQuran',
                fontSize: u * 4.2,
                height: 1.9,
                color: ink,
              )
            : readex(u * 3.6, weight: 600, color: ink).copyWith(height: 1.2),
      ),
    );
    return CustomPaint(
      painter: GoldCardPainter(p, u, u * 3.4),
      child: ClipRRect(
        borderRadius: BorderRadius.circular(u * 3.4),
        child: ListView(
          padding: EdgeInsets.fromLTRB(u * 4, u * 3, u * 4, u * 3),
          children: [
            Row(
              textDirection: TextDirection.rtl,
              children: [
                Container(
                  width: u * 3,
                  height: u * 3,
                  decoration: BoxDecoration(
                    shape: BoxShape.circle,
                    color: dot,
                    boxShadow: [
                      BoxShadow(
                        color: dot.withValues(alpha: 0.55),
                        blurRadius: u,
                      ),
                    ],
                  ),
                ),
                SizedBox(width: u * 2),
                Expanded(
                  child: Text(
                    rule.title,
                    textDirection: TextDirection.rtl,
                    style: readex(
                      u * 5.6,
                      weight: 700,
                      color: ink,
                    ).copyWith(height: 1.3),
                  ),
                ),
              ],
            ),
            Padding(
              padding: EdgeInsets.only(right: u * 5, top: u * 0.4),
              child: Text(
                rule.section,
                textDirection: TextDirection.rtl,
                style: readex(u * 2.8, weight: 400, color: soft),
              ),
            ),
            if (rule.sentence != null) ...[
              heading('التعريف'),
              Text.rich(
                TextSpan(
                  children: [
                    if (rule.term != null)
                      TextSpan(
                        text: '${rule.term}: ',
                        style: readex(u * 3.8, weight: 700, color: dot),
                      ),
                    TextSpan(text: rule.sentence),
                  ],
                ),
                textDirection: TextDirection.rtl,
                style: readex(
                  u * 3.8,
                  weight: 500,
                  color: ink,
                ).copyWith(height: 1.55),
              ),
              if (rule.note != null)
                Padding(
                  padding: EdgeInsets.only(top: u * 0.8),
                  child: Text(
                    rule.note!,
                    textDirection: TextDirection.rtl,
                    style: readex(
                      u * 3.2,
                      weight: 400,
                      color: soft,
                    ).copyWith(height: 1.5),
                  ),
                ),
            ],
            if (rule.letters.isNotEmpty) ...[
              heading('الحروف'),
              Wrap(
                textDirection: TextDirection.rtl,
                spacing: u * 1.2,
                runSpacing: u * 1.2,
                children: [for (final l in rule.letters) chip(l)],
              ),
            ],
            if (rule.examples.isNotEmpty) ...[
              heading('أمثلة من القرآن'),
              Wrap(
                textDirection: TextDirection.rtl,
                spacing: u * 1.4,
                runSpacing: u * 1.4,
                children: [for (final e in rule.examples) chip(e, quran: true)],
              ),
            ],
            if (rule.points.isNotEmpty) ...[
              heading('الخلاصة'),
              for (final s in rule.points)
                Padding(
                  padding: EdgeInsets.only(bottom: u * 1.2),
                  child: Row(
                    textDirection: TextDirection.rtl,
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Padding(
                        padding: EdgeInsets.only(top: u * 1.4),
                        child: Transform.rotate(
                          angle: 0.785,
                          child: Container(
                            width: u * 1.3,
                            height: u * 1.3,
                            color: gold,
                          ),
                        ),
                      ),
                      SizedBox(width: u * 1.8),
                      Expanded(
                        child: Text(
                          s,
                          textDirection: TextDirection.rtl,
                          style: readex(
                            u * 3.4,
                            weight: 400,
                            color: ink,
                          ).copyWith(height: 1.55),
                        ),
                      ),
                    ],
                  ),
                ),
            ],
          ],
        ),
      ),
    );
  }
}
