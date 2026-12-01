part of 'badges_screen.dart';

/// Certificates (owner 2026-12-02, missing screens): the rail item
/// «الشهادات» (until now screen 14 «coming soon»). Built from the approved
/// pieces of 27, as the owner asked («fallo tu con quello che abbiamo»): the
/// page header, the arched detail panel on the left, the grid panel on the
/// right with one tile per course (its emblem art), the check ring when
/// earned, the padlock and a progress bar when not. «عرض الشهادة» opens the
/// certificate itself, composed in code on the gold card of the lessons:
/// Rateel's emblem, «شهادة إتمام», the learner's name (30), the course, the
/// date, the course emblem as the seal and the lessons count.
class CertificatesScreen extends StatefulWidget {
  const CertificatesScreen({super.key});

  @override
  State<CertificatesScreen> createState() => _CertificatesScreenState();
}

/// Course list index → certificate facts.
class _Cert {
  _Cert(this.index)
    : course = courses[index],
      date = CertificateStore.dateOf(courses[index].data) {
    final units = unitsOf(index);
    var all = 0;
    for (final u in units) {
      all += lessonsOf(u.id).length;
    }
    lessons = all;
    done = lessonsDoneIn(index);
    share = date != null
        ? 1
        : math.max(coursesProgress.bars[index], courseProgressFromUnits(index));
  }

  final int index;
  final Course course;
  final DateTime? date;
  late final int lessons;
  late final int done;
  late final double share;

  bool get earned => date != null;
  String get art =>
      'assets/ui/course_art/emblem/course_${(course.data + 1).toString().padLeft(2, '0')}.webp';
}

class _CertificatesScreenState extends State<CertificatesScreen>
    with SingleTickerProviderStateMixin {
  _BadgePal get _k => _BadgePal.of(context);

  late final AnimationController _entry = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 1500),
  );
  final _scroll = ScrollController();
  late final List<_Cert> _certs = [
    for (var i = 0; i < courses.length; i++) _Cert(i),
  ];
  // Earned first, then the others in path order.
  late final List<_Cert> _order = [
    ..._certs.where((c) => c.earned),
    ..._certs.where((c) => !c.earned),
  ];
  late int _selected = _order.first.index;
  bool _precached = false;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_precached) return;
    _precached = true;
    final assets = <String>{
      ...PageHeader.assets(appPal(context).light),
      kitPadlock,
      for (final c in _certs) c.art,
    };
    Future.wait([for (final a in assets) precacheImage(AssetImage(a), context)])
        .timeout(const Duration(seconds: 2), onTimeout: () => [])
        .whenComplete(() {
          if (mounted) _entry.forward();
        });
  }

  @override
  void dispose() {
    _entry.dispose();
    _scroll.dispose();
    super.dispose();
  }

  double _iv(double begin, double end, [Curve curve = Curves.easeOutCubic]) =>
      curve.transform(((_entry.value - begin) / (end - begin)).clamp(0.0, 1.0));

  void _pick(_Cert c) {
    if (c.index == _selected) return;
    Haptics.tap();
    setState(() => _selected = c.index);
  }

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, box) {
        final m = _M(box.biggest);
        final u = m.u;
        final light = _k.p.light;
        return ColoredBox(
          color: _k.leaderBg,
          child: AnimatedBuilder(
            animation: _entry,
            builder: (context, _) => Stack(
              clipBehavior: Clip.none,
              children: [
                Positioned.fill(
                  key: const ValueKey('header'),
                  child: PageHeader(
                    u: u,
                    light: light,
                    entry: _entry.value,
                    title: 'الشهادات',
                    titleLift: 0.6,
                    titleSag: 1.2,
                    subtitle: 'شهادة لكل مسار تُكمله في رحلتك في تعلم التجويد',
                    subtitleColor: light ? RateelColors.pracLInk : null,
                  ),
                ),
                Positioned.fromRect(
                  key: const ValueKey('detail'),
                  rect: m.leftPanel.translate(0, u * 1.2 * (1 - _iv(0.1, 0.4))),
                  child: Opacity(
                    opacity: _iv(0.1, 0.4),
                    child: RepaintBoundary(
                      child: CustomPaint(
                        painter: ArchPanelPainter(pal: appPal(context), u: u),
                        child: AnimatedSwitcher(
                          duration: const Duration(milliseconds: 280),
                          child: _CertDetail(
                            key: ValueKey(_selected),
                            u: u,
                            cert: _certs[_selected],
                          ),
                        ),
                      ),
                    ),
                  ),
                ),
                Positioned.fromRect(
                  key: const ValueKey('grid-panel'),
                  rect: m.rightPanel.translate(
                    0,
                    u * 1.2 * (1 - _iv(0.15, 0.45)),
                  ),
                  child: Opacity(
                    opacity: _iv(0.15, 0.45),
                    child: _gridPanel(m),
                  ),
                ),
              ],
            ),
          ),
        );
      },
    );
  }

  /// The grid panel of 27 (gold rim, glow), without the filter tabs.
  Widget _gridPanel(_M m) {
    final u = m.u;
    final radius = BorderRadius.circular(u * 5.3);
    return RepaintBoundary(
      child: DecoratedBox(
        decoration: BoxDecoration(
          borderRadius: radius,
          boxShadow: [
            BoxShadow(
              color: RateelColors.gold.withValues(alpha: 0.15),
              blurRadius: u * 2,
            ),
            BoxShadow(
              color: appPal(context).c(
                Colors.black.withValues(alpha: 0.4),
                RateelLight.railShade.withValues(alpha: 0.14),
              ),
              blurRadius: u * 2.2,
              offset: Offset(0, u * 0.6),
            ),
          ],
        ),
        child: CustomPaint(
          foregroundPainter: GoldRimPainter(
            k: LeaderPal.of(context),
            u: u,
            radius: u * 5.3,
          ),
          child: ClipRRect(
            borderRadius: radius,
            child: ColoredBox(
              color: _k.leaderBg,
              child: LayoutBuilder(
                builder: (context, box) => _grid(m, box.maxWidth),
              ),
            ),
          ),
        ),
      ),
    );
  }

  Widget _grid(_M m, double panelW) {
    final u = m.u;
    final tileW = (panelW - m.gridPad * 2 - m.tileGap * 3) / 4;
    Offset posOf(int i) {
      final col = i % 4;
      final row = i ~/ 4;
      return Offset(
        panelW - m.gridPad - (col + 1) * tileW - col * m.tileGap,
        m.gridFirstTop + u * 1.2 + row * (m.tileH + m.rowGap),
      );
    }

    final rows = (_order.length / 4).ceil();
    final height =
        m.gridFirstTop +
        u * 1.2 +
        rows * m.tileH +
        math.max(0, rows - 1) * m.rowGap +
        m.gridBottomPad;
    final si = _order.indexWhere((c) => c.index == _selected);
    final sp = posOf(si);
    return ScrollConfiguration(
      behavior: const DragScroll(),
      child: SingleChildScrollView(
        controller: _scroll,
        physics: const BouncingScrollPhysics(),
        child: SizedBox(
          height: height,
          child: Stack(
            clipBehavior: Clip.none,
            children: [
              for (final (i, c) in _order.indexed)
                Positioned(
                  key: ValueKey('cert-${c.index}'),
                  left: posOf(i).dx,
                  top:
                      posOf(i).dy +
                      u * (1 - _iv(0.3 + i * 0.027, 0.55 + i * 0.027)),
                  width: tileW,
                  height: m.tileH,
                  child: Opacity(
                    opacity: _iv(0.3 + i * 0.027, 0.55 + i * 0.027),
                    child: GestureDetector(
                      behavior: HitTestBehavior.opaque,
                      onTap: () => _pick(c),
                      child: RepaintBoundary(
                        child: _CertTile(u: u, cert: c, radius: m.tileRadius),
                      ),
                    ),
                  ),
                ),
              AnimatedPositioned(
                key: const ValueKey('rim'),
                duration: const Duration(milliseconds: 360),
                curve: Curves.easeInOutCubic,
                left: sp.dx,
                top: sp.dy,
                width: tileW,
                height: m.tileH,
                child: IgnorePointer(
                  child: Opacity(
                    opacity: _iv(0.5, 0.75),
                    child: _SelectionRim(u: u, radius: m.tileRadius),
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// A course's certificate in the grid: the badge tile of 27 with the course
/// emblem in place of the medal; dimmed with the padlock and a thin bar while
/// the course is not completed.
class _CertTile extends StatelessWidget {
  const _CertTile({required this.u, required this.cert, required this.radius});

  final double u;
  final _Cert cert;
  final double radius;

  @override
  Widget build(BuildContext context) {
    final ck = _BadgePal.of(context);
    final earned = cert.earned;
    final artH = u * 13.6;
    return DecoratedBox(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(radius),
        color: ck.badgeTileFill,
        border: Border.all(color: ck.tileRim, width: math.max(1.0, u * 0.24)),
      ),
      child: Stack(
        clipBehavior: Clip.none,
        children: [
          Positioned(
            left: 0,
            right: 0,
            top: u * 2.4,
            height: artH,
            child: Opacity(
              opacity: earned ? 1 : 0.42,
              child: Image.asset(
                cert.art,
                height: artH,
                fit: BoxFit.contain,
                filterQuality: FilterQuality.medium,
              ),
            ),
          ),
          if (!earned)
            Positioned(
              left: 0,
              right: 0,
              top: u * 5.6,
              height: u * 7.4,
              child: Image.asset(kitPadlock, height: u * 7.4),
            ),
          Positioned(
            left: u * 0.8,
            right: u * 0.8,
            top: u * 16.3,
            height: u * 4.6,
            child: Center(
              child: FittedBox(
                fit: BoxFit.scaleDown,
                child: Text(
                  cert.course.title,
                  maxLines: 1,
                  style: readex(u * 2.9, weight: 500, color: ck.leaderText)
                      .copyWith(
                        shadows: appPal(context).light ? null : titleShadows(u),
                      ),
                ),
              ),
            ),
          ),
          if (!earned)
            Positioned(
              left: u * 3.4,
              right: u * 3.4,
              top: u * 20.6,
              height: u * 2.2,
              child: BadgeProgressBar(u: u * 0.63, share: cert.share),
            ),
          if (earned)
            Positioned(
              right: u * 1.5,
              top: u * 1.0,
              width: u * 5.2,
              height: u * 5.2,
              child: CustomPaint(
                painter: _CheckRingPainter(k: _BadgePal.of(context), u: u),
              ),
            ),
        ],
      ),
    );
  }
}

/// The selected certificate on the arched panel: the course emblem, its
/// title, the state, the lessons bar, the divider and «عرض الشهادة».
class _CertDetail extends StatelessWidget {
  const _CertDetail({super.key, required this.u, required this.cert});

  final double u;
  final _Cert cert;

  @override
  Widget build(BuildContext context) {
    final ck = _BadgePal.of(context);
    const inset = 4.6;
    final date = cert.date;
    final lp = LessonPal(appPal(context).light ? 1 : 0);
    return Stack(
      clipBehavior: Clip.none,
      children: [
        Positioned(
          left: 0,
          right: 0,
          top: u * 3.4,
          height: u * 23.4,
          child: Stack(
            alignment: Alignment.center,
            children: [
              Opacity(
                opacity: cert.earned ? 1 : 0.42,
                child: Image.asset(
                  cert.art,
                  height: u * 23.4,
                  filterQuality: FilterQuality.medium,
                ),
              ),
              if (!cert.earned) Image.asset(kitPadlock, height: u * 11),
            ],
          ),
        ),
        Positioned(
          left: u * 2,
          right: u * 2,
          top: u * 28.8,
          height: u * 6.0,
          child: Center(
            child: FittedBox(
              fit: BoxFit.scaleDown,
              child: Text(
                cert.course.title,
                maxLines: 1,
                style: readex(u * 5.2, weight: 600, color: ck.leaderText)
                    .copyWith(
                      shadows: appPal(context).light ? null : titleShadows(u),
                    ),
              ),
            ),
          ),
        ),
        Positioned(
          left: u * inset,
          right: u * inset,
          top: u * 34.6,
          height: u * 8.4,
          child: Center(
            child: Text(
              date != null
                  ? 'أتممت هذا المسار في\n${arabicDate(date)}'
                  : 'أكمل دروس هذا المسار لتحصل على شهادته',
              textAlign: TextAlign.center,
              textDirection: TextDirection.rtl,
              style: readex(
                u * 3.0,
                weight: 380,
                color: ck.leaderText.withValues(alpha: 0.92),
              ).copyWith(height: 1.35),
            ),
          ),
        ),
        Positioned(
          left: u * 4.9,
          top: u * 45.2,
          height: u * 3.5,
          child: Center(
            child: Directionality(
              textDirection: TextDirection.ltr,
              child: Text(
                '${cert.earned ? cert.lessons : cert.done} / ${cert.lessons}',
                style: readex(u * 3.4, weight: 600, color: ck.leaderText),
              ),
            ),
          ),
        ),
        Positioned(
          right: u * inset,
          top: u * 45.2,
          width: u * 35.4,
          height: u * 3.5,
          child: BadgeProgressBar(u: u, share: cert.share),
        ),
        Positioned(
          left: u * inset,
          right: u * inset,
          top: u * 52.3,
          height: u * 1.2,
          child: GoldDivider(u: u),
        ),
        Positioned(
          left: u * 10,
          right: u * 10,
          top: u * 57.4,
          height: u * 9.4,
          child: Opacity(
            opacity: cert.earned ? 1 : 0.5,
            child: IgnorePointer(
              ignoring: !cert.earned,
              child: LessonButton(
                u: u,
                p: lp,
                label: 'عرض الشهادة',
                glyph: LessonBtnGlyph.chevron,
                height: 9.4,
                onTap: () => _showCertificate(context, cert),
              ),
            ),
          ),
        ),
      ],
    );
  }
}

/// The certificate itself, over a veil: the gold card of the lessons with
/// Rateel's emblem, «شهادة إتمام», the learner's name, the course, the date,
/// the course emblem as the seal and the lessons. A tap anywhere closes it.
Future<void> _showCertificate(BuildContext context, _Cert cert) {
  Haptics.tap();
  final light = appPal(context).light;
  return showGeneralDialog<void>(
    context: context,
    barrierDismissible: true,
    barrierLabel: 'إغلاق',
    barrierColor: light
        ? RateelColors.readLBgEdge.withValues(alpha: 0.62)
        : RateelColors.lessonVeil,
    transitionDuration: const Duration(milliseconds: 260),
    transitionBuilder: (context, a, b, child) => FadeTransition(
      opacity: a,
      child: ScaleTransition(
        scale: Tween(
          begin: 0.96,
          end: 1.0,
        ).animate(CurvedAnimation(parent: a, curve: Curves.easeOutCubic)),
        child: child,
      ),
    ),
    pageBuilder: (context, a, b) => GestureDetector(
      onTap: () => Navigator.of(context).pop(),
      child: LayoutBuilder(
        builder: (context, box) {
          final u = box.maxHeight / 100;
          return Center(
            child: SizedBox(
              width: u * 150,
              height: u * 84,
              child: _CertificateCard(u: u, cert: cert, light: light),
            ),
          );
        },
      ),
    ),
  );
}

class _CertificateCard extends StatelessWidget {
  const _CertificateCard({
    required this.u,
    required this.cert,
    required this.light,
  });

  final double u;
  final _Cert cert;
  final bool light;

  @override
  Widget build(BuildContext context) {
    final p = LessonPal(light ? 1 : 0);
    final ink = p.c(RateelColors.leaderText, RateelColors.readLInk);
    final gold = p.c(RateelColors.gold, RateelLight.goldDeep);
    final soft = ink.withValues(alpha: 0.82);
    final name = UserProfile.name.value.trim();
    Text line(String s, double size, {Color? color, double weight = 400}) =>
        Text(
          s,
          textAlign: TextAlign.center,
          textDirection: TextDirection.rtl,
          style: readex(
            u * size,
            weight: weight,
            color: color ?? soft,
          ).copyWith(height: 1.25),
        );
    Widget fact(String label, String value) => Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        line(label, 2.8),
        SizedBox(height: u * 0.8),
        line(value, 3.6, color: ink, weight: 600),
      ],
    );
    return Material(
      type: MaterialType.transparency,
      child: CustomPaint(
        painter: GoldCardPainter(p, u, u * 3.4),
        child: ClipRRect(
          borderRadius: BorderRadius.circular(u * 3.4),
          child: Stack(
            children: [
              Positioned.fill(
                child: LatticeField(
                  p: p,
                  u: u,
                  cell: ReadMetrics.cell,
                  opacity: p.d(0.2, 0.4),
                  mask: const LinearGradient(
                    begin: Alignment.topCenter,
                    end: Alignment.bottomCenter,
                    colors: [Color(0x00000000), Color(0xFF000000)],
                    stops: [0.6, 1.0],
                  ),
                ),
              ),
              // Inner frame: a second thin gold line, as a printed certificate.
              Positioned.fill(
                child: Padding(
                  padding: EdgeInsets.all(u * 2.2),
                  child: DecoratedBox(
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(u * 2.2),
                      border: Border.all(
                        color: gold.withValues(alpha: 0.55),
                        width: math.max(1.0, u * 0.18),
                      ),
                    ),
                  ),
                ),
              ),
              Positioned(
                left: 0,
                right: 0,
                top: u * 4.2,
                height: u * 13,
                child: Image.asset(
                  'assets/ui/splash/emblem.webp',
                  height: u * 13,
                ),
              ),
              Positioned(
                left: 0,
                right: 0,
                top: u * 17.6,
                child: line('شهادة إتمام', 6.4, color: ink, weight: 700),
              ),
              Positioned(
                left: u * 45,
                right: u * 45,
                top: u * 28.0,
                height: u * 3,
                child: GoldDivider(u: u),
              ),
              Positioned(
                left: 0,
                right: 0,
                top: u * 32.4,
                child: line('تشهد رتّل بأنّ', 3.4),
              ),
              Positioned(
                left: u * 10,
                right: u * 10,
                top: u * 37.0,
                height: u * 8.4,
                child: Center(
                  child: FittedBox(
                    fit: BoxFit.scaleDown,
                    child: line(
                      name.isEmpty ? 'المتعلّم' : name,
                      6.2,
                      color: gold,
                      weight: 700,
                    ),
                  ),
                ),
              ),
              Positioned(
                left: 0,
                right: 0,
                top: u * 46.4,
                child: line('أتمّ بنجاح مسار', 3.4),
              ),
              Positioned(
                left: u * 10,
                right: u * 10,
                top: u * 51.2,
                child: line(cert.course.title, 5.0, color: ink, weight: 700),
              ),
              // Bottom row (RTL): the date on the right, the course emblem as
              // the seal in the middle, the lessons on the left.
              Positioned(
                left: u * 14,
                right: u * 14,
                top: u * 61.0,
                height: u * 17,
                child: Row(
                  textDirection: TextDirection.rtl,
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    fact('التاريخ', arabicDate(cert.date ?? DateTime.now())),
                    Image.asset(cert.art, height: u * 17),
                    fact('الدروس', '${cert.lessons}'),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
