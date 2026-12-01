import 'dart:io';

Future<bool> hasNetwork() async {
  try {
    final r = await InternetAddress.lookup(
      'www.youtube.com',
    ).timeout(const Duration(seconds: 4));
    return r.isNotEmpty && r.first.rawAddress.isNotEmpty;
  } catch (_) {
    return false;
  }
}
