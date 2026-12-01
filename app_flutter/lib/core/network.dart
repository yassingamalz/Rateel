/// Is the network reachable? (owner 2026-12-02, offline states). On the phone
/// a DNS lookup of the video host; on the web the browser's own state.
library;

import 'network_io.dart' if (dart.library.js_interop) 'network_web.dart'
    as impl;

/// Review aid: `?video=offline` forces «no network» until a retry.
bool forceOffline = false;

Future<bool> hasNetwork() async {
  if (forceOffline) return false;
  return impl.hasNetwork();
}
