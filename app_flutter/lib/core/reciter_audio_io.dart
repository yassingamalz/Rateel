import 'dart:io';

import 'package:path_provider/path_provider.dart';

/// [rel] in the app's support folder, downloaded from [url] the first time.
/// Returns (absolute path, bytes), or null without network.
Future<(String, List<int>)?> cached(String rel, String url) async {
  try {
    final dir = await getApplicationSupportDirectory();
    final f = File('${dir.path}/$rel');
    if (await f.exists() && await f.length() > 0) {
      return (f.path, await f.readAsBytes());
    }
    final client = HttpClient()
      ..connectionTimeout = const Duration(seconds: 6)
      ..userAgent = 'Rateel';
    try {
      final req = await client.getUrl(Uri.parse(url));
      final res = await req.close().timeout(const Duration(seconds: 20));
      if (res.statusCode != 200) return null;
      final bytes = <int>[];
      await for (final c in res.timeout(const Duration(seconds: 30))) {
        bytes.addAll(c);
      }
      if (bytes.isEmpty) return null;
      await f.parent.create(recursive: true);
      final tmp = File('${f.path}.part');
      await tmp.writeAsBytes(bytes, flush: true);
      await tmp.rename(f.path);
      return (f.path, bytes);
    } finally {
      client.close(force: true);
    }
  } catch (_) {
    return null;
  }
}
