import 'dart:convert';

import 'package:shared_preferences/shared_preferences.dart';

/// Certificates (owner 2026-12-02, missing screens; rail item «الشهادات»):
/// one per completed course. The date a course was first seen completed is
/// kept on the device (course `data` index → `yyyy-mm-dd`).
class CertificateStore {
  CertificateStore._();

  static const _key = 'certificates.v1';
  static SharedPreferences? _prefs;
  static final _dates = <int, String>{};

  /// Review aid `?certs=0,12`: those courses (by `data`) count as
  /// completed today.
  static Set<int> forced = {};

  static Future<void> load() async {
    try {
      final p = _prefs = await SharedPreferences.getInstance().timeout(
        const Duration(seconds: 2),
      );
      final raw = p.getString(_key);
      _dates.clear();
      if (raw != null) {
        (jsonDecode(raw) as Map<String, dynamic>).forEach(
          (k, v) => _dates[int.parse(k)] = v as String,
        );
      }
    } catch (_) {}
  }

  /// Date of the certificate of course [data] (null: not earned yet).
  static DateTime? dateOf(int data) {
    if (forced.contains(data)) return DateTime.now();
    final s = _dates[data];
    return s == null ? null : DateTime.tryParse(s);
  }

  /// A course is completed: its date is kept the first time.
  static void earned(int data) {
    if (_dates.containsKey(data)) return;
    final n = DateTime.now();
    _dates[data] =
        '${n.year}-${n.month.toString().padLeft(2, '0')}-${n.day.toString().padLeft(2, '0')}';
    try {
      _prefs?.setString(
        _key,
        jsonEncode({for (final e in _dates.entries) '${e.key}': e.value}),
      );
    } catch (_) {}
  }

  /// Settings «إعادة ضبط التقدم».
  static void clear() {
    _dates.clear();
    try {
      _prefs?.remove(_key);
    } catch (_) {}
  }
}

const _months = [
  'يناير',
  'فبراير',
  'مارس',
  'أبريل',
  'مايو',
  'يونيو',
  'يوليو',
  'أغسطس',
  'سبتمبر',
  'أكتوبر',
  'نوفمبر',
  'ديسمبر',
];

/// «12 ديسمبر 2026».
String arabicDate(DateTime d) => '${d.day} ${_months[d.month - 1]} ${d.year}';
