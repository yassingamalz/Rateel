import 'dart:io';
import 'dart:ui' as ui;

import 'package:flutter/rendering.dart' show RenderRepaintBoundary;
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:rateel/certificates/certificate_art.dart';

/// Certificates (2026-12-02): the vector certificate renders at A4 300 dpi
/// and becomes a one-page PDF. `CERT_OUT=<dir>` also writes the PNG and the
/// PDF there (to look at them).
void main() {
  testWidgets('certificate renders at 3508 px and makes a PDF', (tester) async {
    final font = File('assets/fonts/ReadexPro.ttf');
    if (font.existsSync()) {
      await (FontLoader('ReadexPro')..addFont(
            Future.value(ByteData.sublistView(font.readAsBytesSync())),
          ))
          .load();
    }
    final key = GlobalKey();
    await tester.pumpWidget(
      Directionality(
        textDirection: TextDirection.rtl,
        child: Center(
          child: FittedBox(
            child: RepaintBoundary(
              key: key,
              child: const CertificateArt(
                name: 'Yassin',
                course: 'أساسيات التجويد',
                date: '2 ديسمبر 2026',
                lessons: '14',
              ),
            ),
          ),
        ),
      ),
    );
    // The logo images decode before the export.
    await tester.runAsync(() async {
      final ctx = key.currentContext!;
      for (final a in [CertificateArt.emblem, CertificateArt.emblemInner]) {
        await precacheImage(AssetImage(a), ctx);
      }
    });
    await tester.pump();
    await tester.runAsync(() async {
      final boundary =
          key.currentContext!.findRenderObject()! as RenderRepaintBoundary;
      final img = await boundary.toImage(pixelRatio: certificateExportRatio);
      expect(img.width, 3508);
      final png = (await img.toByteData(format: ui.ImageByteFormat.png))!.buffer
          .asUint8List();
      final pdf = await certificatePdf(png);
      expect(String.fromCharCodes(pdf.take(4)), '%PDF');
      final out = Platform.environment['CERT_OUT'];
      if (out != null) {
        File('$out/certificate.png').writeAsBytesSync(png);
        File('$out/certificate.pdf').writeAsBytesSync(pdf);
      }
    });
  });
}
