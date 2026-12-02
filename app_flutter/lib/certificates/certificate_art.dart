import 'dart:math' as math;
import 'dart:typed_data';

import 'package:material_ui/material_ui.dart';
import 'package:pdf/pdf.dart' show PdfPageFormat;
import 'package:pdf/widgets.dart' as pw;

import '../theme/rateel_theme.dart';
import 'ink_stamp.dart';

/// The certificate drawn in code after the owner's ChatGPT template
/// (2026-12-02, `docs/design-assets/certificates/certificate-template-chatgpt.png`;
/// owner: «il certificato lo devi fare tu come quel template… scaricabile»):
/// vector, so it stays sharp at any size (screen, PNG / PDF at A4 300 dpi).
/// Design canvas 1491×1055 like the template; every size below is in its
/// pixels. Cream paper with a faint girih lattice, a double gold frame, a
/// green inner line that curves in around the corner rosettes, the arch
/// emblem with «رتّل» and the Quran on its stand, the texts, and the gold seal
/// with its green ribbons.
enum CertStamp { none, date, seal }

enum CertFont { readex, ruqaa, amiri, mixed }

class CertificateArt extends StatelessWidget {
  const CertificateArt({
    super.key,
    required this.name,
    required this.course,
    required this.date,
    required this.lessons,
    this.stamp = CertStamp.date,
    this.font = CertFont.mixed,
  });

  /// Ruqaa for the big lines (title, name, course) in [CertFont.mixed].
  bool _ruqaa(bool big) =>
      font == CertFont.ruqaa || (font == CertFont.mixed && big);

  /// Lettering of the texts (owner 2026-12-02: «più stylish»): the
  /// calligraphic Aref Ruqaa, the naskh Amiri, or the app's Readex Pro.
  final CertFont font;

  /// The ink stamp (owner 2026-12-02, to choose): none, over the date, or in
  /// place of the gold seal.
  final CertStamp stamp;

  final String name;
  final String course;
  final String date;
  final String lessons;

  static const emblem = 'assets/ui/splash/emblem.webp';
  static const emblemInner = 'assets/ui/splash/emblem_inner.webp';

  static const width = 1491.0;
  static const height = 1055.0;

  static const cream = Color(0xFFFEF8EA);
  static const gold = Color(0xFFC9A13E);
  static const goldLight = Color(0xFFE6C878);
  static const goldDeep = Color(0xFFA67C22);
  static const green = Color(0xFF0E371A);

  @override
  Widget build(BuildContext context) {
    Widget text(
      String s,
      double cx,
      double cy,
      double size, {
      double maxW = 900,
      double weight = 700,
      bool fancy = true,
      bool big = false,
    }) => Positioned(
      left: cx - maxW / 2,
      width: maxW,
      top: cy - size,
      height: size * 2,
      child: Center(
        child: FittedBox(
          fit: BoxFit.scaleDown,
          child: Text(
            s,
            textDirection: TextDirection.rtl,
            style: fancy && font != CertFont.readex
                ? TextStyle(
                    fontFamily: _ruqaa(big) ? 'ArefRuqaa' : 'Amiri',
                    fontSize: size * (_ruqaa(big) ? 1.12 : 1.08),
                    fontWeight: weight >= 650
                        ? FontWeight.w700
                        : FontWeight.w400,
                    color: green,
                    height: 1.35,
                  )
                : readex(
                    size,
                    weight: weight,
                    color: green,
                  ).copyWith(height: 1.2),
          ),
        ),
      ),
    );
    // Material: plain text style (no debug underline) also over a dialog.
    return Material(
      type: MaterialType.transparency,
      child: SizedBox(
        width: width,
        height: height,
        child: Stack(
          children: [
            Positioned.fill(
              child: CustomPaint(
                painter: _PaperPainter(seal: stamp != CertStamp.seal),
              ),
            ),
            // The app's logo (owner 2026-12-02: «metti anche il logo
            // dell'applicativo»): the splash emblem, its inside filled green
            // as the light first start (30) so the cream «رتّل» reads on paper.
            Positioned(
              // Under the frame's green line (y 42), clear of the title.
              left: 745.5 - 98,
              top: 56,
              width: 196,
              height: 202,
              child: Stack(
                fit: StackFit.expand,
                children: [
                  Image.asset(
                    emblemInner,
                    fit: BoxFit.contain,
                    color: green,
                    filterQuality: FilterQuality.high,
                  ),
                  Image.asset(
                    emblem,
                    fit: BoxFit.contain,
                    filterQuality: FilterQuality.high,
                  ),
                ],
              ),
            ),
            text('شهادة إتمام', 745.5, 318, 104, weight: 800, big: true),
            text('تشهد رتّل بأنّ', 745.5, 474, 42, weight: 600),
            text(name, 745.5, 538, 48, maxW: 940, big: true),
            text('أتمّ بنجاح مسار', 745.5, 626, 40, weight: 600),
            text(course, 745.5, 690, 36, maxW: 940, big: true),
            text('التاريخ', 1136, 843, 38, maxW: 260),
            text(date, 1136, 893, 30, maxW: 250, weight: 600, fancy: false),
            text('عدد الدروس', 364, 843, 38, maxW: 260),
            text(lessons, 364, 893, 32, maxW: 250, weight: 600, fancy: false),
            // «رتّل» on the seal.
            if (stamp != CertStamp.seal)
              text('رتّل', 745.5, 868, 50, maxW: 120, weight: 800),
            if (stamp == CertStamp.seal)
              const Positioned(
                left: 745.5 - 125,
                top: 868 - 125,
                width: 250,
                height: 250,
                child: InkStamp(size: 250),
              ),
            if (stamp == CertStamp.date)
              const Positioned(
                // Over the end of the date line, as the owner's pick (B).
                left: 1122,
                top: 770,
                width: 196,
                height: 190,
                child: InkStamp(size: 196),
              ),
          ],
        ),
      ),
    );
  }
}

/// The certificate rendered at A4 landscape 300 dpi ([png], 3508 px wide)
/// as a one-page PDF, ready to print or share.
Future<Uint8List> certificatePdf(Uint8List png) {
  final doc = pw.Document(title: 'شهادة إتمام', author: 'Rateel')
    ..addPage(
      pw.Page(
        pageFormat: PdfPageFormat.a4.landscape,
        margin: pw.EdgeInsets.zero,
        build: (_) => pw.Image(pw.MemoryImage(png), fit: pw.BoxFit.fill),
      ),
    );
  return doc.save();
}

/// Pixel ratio of the export: the 1491 px canvas to 3508 px (A4, 300 dpi).
const certificateExportRatio = 3508 / CertificateArt.width;

class _PaperPainter extends CustomPainter {
  const _PaperPainter({this.seal = true});

  final bool seal;

  static const _w = CertificateArt.width, _h = CertificateArt.height;

  Paint _stroke(Color c, double w) => Paint()
    ..style = PaintingStyle.stroke
    ..strokeWidth = w
    ..color = c
    ..strokeCap = StrokeCap.round
    ..strokeJoin = StrokeJoin.round;

  @override
  void paint(Canvas canvas, Size size) {
    canvas.scale(size.width / _w, size.height / _h);
    final full = Offset.zero & const Size(_w, _h);
    canvas.drawRect(full, Paint()..color = CertificateArt.cream);
    _lattice(canvas);
    _frame(canvas);
    for (final (x, y) in const [
      (78.0, 78.0),
      (_w - 78, 78.0),
      (78.0, _h - 78),
      (_w - 78, _h - 78),
    ]) {
      _rosette(canvas, Offset(x, y));
    }
    _divider(canvas, 422);
    // Lines for the name, the course, the date and the lessons.
    final line = _stroke(CertificateArt.gold, 3);
    canvas.drawLine(const Offset(254, 578), const Offset(1236, 578), line);
    canvas.drawLine(const Offset(254, 731), const Offset(1236, 731), line);
    final thin = _stroke(CertificateArt.gold, 2.4);
    canvas.drawLine(const Offset(1012, 920), const Offset(1260, 920), thin);
    canvas.drawLine(const Offset(241, 920), const Offset(487, 920), thin);
    if (seal) _seal(canvas, const Offset(745.5, 868));
  }

  /// Faint girih: eight-pointed stars (two squares) on a 74 px grid.
  void _lattice(Canvas canvas) {
    final p = _stroke(const Color(0xFFF1E5C9), 1.4);
    const step = 74.0;
    canvas.save();
    canvas.clipRect(const Rect.fromLTRB(44, 44, _w - 44, _h - 44));
    for (var y = 0.0; y < _h + step; y += step) {
      for (var x = 0.0; x < _w + step; x += step) {
        final c = Offset(x, y);
        for (final a in const [0.0, math.pi / 4]) {
          canvas.drawPath(_square(c, 22, a), p);
        }
        canvas.drawLine(
          c + const Offset(22, 0),
          c + const Offset(step - 22, 0),
          p,
        );
        canvas.drawLine(
          c + const Offset(0, 22),
          c + const Offset(0, step - 22),
          p,
        );
      }
    }
    canvas.restore();
  }

  Path _square(Offset c, double r, double a) {
    final path = Path();
    for (var i = 0; i < 4; i++) {
      final t = a + math.pi / 4 + i * math.pi / 2;
      final pt = c + Offset(math.cos(t), math.sin(t)) * r;
      i == 0 ? path.moveTo(pt.dx, pt.dy) : path.lineTo(pt.dx, pt.dy);
    }
    return path..close();
  }

  /// Double gold frame and the green line, curved in around each corner.
  void _frame(Canvas canvas) {
    canvas.drawRect(
      const Rect.fromLTRB(12, 12, _w - 12, _h - 12),
      _stroke(CertificateArt.gold, 6),
    );
    canvas.drawRect(
      const Rect.fromLTRB(24, 24, _w - 24, _h - 24),
      _stroke(CertificateArt.goldLight, 2),
    );
    Path inset(double d, double r) {
      final path = Path()..moveTo(d + r, d);
      path.lineTo(_w - d - r, d);
      path.arcToPoint(
        Offset(_w - d, d + r),
        radius: Radius.circular(r),
        clockwise: false,
      );
      path.lineTo(_w - d, _h - d - r);
      path.arcToPoint(
        Offset(_w - d - r, _h - d),
        radius: Radius.circular(r),
        clockwise: false,
      );
      path.lineTo(d + r, _h - d);
      path.arcToPoint(
        Offset(d, _h - d - r),
        radius: Radius.circular(r),
        clockwise: false,
      );
      path.lineTo(d, d + r);
      path.arcToPoint(
        Offset(d + r, d),
        radius: Radius.circular(r),
        clockwise: false,
      );
      return path..close();
    }

    canvas.drawPath(inset(42, 112), _stroke(CertificateArt.green, 3.2));
    canvas.drawPath(inset(52, 112), _stroke(CertificateArt.gold, 1.6));
  }

  /// Corner rosette: an eight-pointed star in a ring with eight petals and
  /// a small star at the centre (the template's corner flowers).
  void _rosette(Canvas canvas, Offset c) {
    final s = _stroke(CertificateArt.gold, 3);
    canvas.drawPath(_square(c, 44, 0), s);
    canvas.drawPath(_square(c, 44, math.pi / 4), s);
    canvas.drawCircle(c, 30, _stroke(CertificateArt.gold, 2.2));
    for (var i = 0; i < 8; i++) {
      final t = i * math.pi / 4 + math.pi / 8;
      canvas.save();
      canvas.translate(c.dx, c.dy);
      canvas.rotate(t);
      canvas.drawOval(
        const Rect.fromLTWH(8, -6, 20, 12),
        _stroke(CertificateArt.gold, 2.2),
      );
      canvas.restore();
    }
    final star = Path();
    for (var i = 0; i < 16; i++) {
      final t = i * math.pi / 8 - math.pi / 2;
      final rr = i.isEven ? 9.0 : 4.5;
      final pt = c + Offset(math.cos(t), math.sin(t)) * rr;
      i == 0 ? star.moveTo(pt.dx, pt.dy) : star.lineTo(pt.dx, pt.dy);
    }
    canvas.drawPath(star..close(), Paint()..color = CertificateArt.gold);
  }

  /// Two gold lines and a diamond, under the title.
  void _divider(Canvas canvas, double y) {
    final p = _stroke(CertificateArt.gold, 2.6);
    canvas.drawLine(Offset(512, y), Offset(726, y), p);
    canvas.drawLine(Offset(765, y), Offset(978, y), p);
    final d = Path()
      ..moveTo(745.5, y - 11)
      ..lineTo(756.5, y)
      ..lineTo(745.5, y + 11)
      ..lineTo(734.5, y)
      ..close();
    canvas.drawPath(d, Paint()..color = CertificateArt.gold);
  }

  /// The seal: green ribbons, a scalloped gold disc, a lattice ring and the
  /// cream centre (the text is a widget).
  void _seal(Canvas canvas, Offset c) {
    for (final sgn in const [-1.0, 1.0]) {
      final r = Path()
        ..moveTo(c.dx + sgn * 18, c.dy + 60)
        ..lineTo(c.dx + sgn * 78, c.dy + 60)
        ..lineTo(c.dx + sgn * 104, c.dy + 148)
        ..lineTo(c.dx + sgn * 76, c.dy + 128)
        ..lineTo(c.dx + sgn * 58, c.dy + 156)
        ..close();
      canvas.drawPath(r, Paint()..color = CertificateArt.green);
      canvas.drawPath(r, _stroke(CertificateArt.gold, 3));
    }
    const n = 24;
    final scallop = Path();
    for (var i = 0; i <= n * 2; i++) {
      final t = i * math.pi / n - math.pi / 2;
      final rr = i.isEven ? 100.0 : 90.0;
      final pt = c + Offset(math.cos(t), math.sin(t)) * rr;
      i == 0 ? scallop.moveTo(pt.dx, pt.dy) : scallop.lineTo(pt.dx, pt.dy);
    }
    scallop.close();
    canvas.drawPath(
      scallop,
      Paint()
        ..shader = const RadialGradient(
          colors: [
            Color(0xFFF7DC86),
            CertificateArt.gold,
            CertificateArt.goldDeep,
          ],
          stops: [0, 0.7, 1],
        ).createShader(Rect.fromCircle(center: c, radius: 100)),
    );
    canvas.drawCircle(c, 80, _stroke(CertificateArt.goldDeep, 3));
    // Lattice ring: small diamonds between two circles.
    for (var i = 0; i < 28; i++) {
      final t = i * 2 * math.pi / 28;
      final d = Offset(math.cos(t), math.sin(t));
      final m = c + d * 70;
      final q = Path()
        ..moveTo(m.dx + d.dx * 7, m.dy + d.dy * 7)
        ..lineTo(m.dx - d.dy * 4, m.dy + d.dx * 4)
        ..lineTo(m.dx - d.dx * 7, m.dy - d.dy * 7)
        ..lineTo(m.dx + d.dy * 4, m.dy - d.dx * 4)
        ..close();
      canvas.drawPath(q, _stroke(CertificateArt.goldDeep, 1.6));
    }
    canvas.drawCircle(c, 60, _stroke(CertificateArt.goldDeep, 3));
    canvas.drawCircle(c, 57, Paint()..color = const Color(0xFFFFF3D2));
  }

  @override
  bool shouldRepaint(covariant CustomPainter oldDelegate) => false;
}
