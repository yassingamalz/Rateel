import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:rateel/lessons/lesson_data.dart';
import 'package:rateel/lessons/recitation_data.dart';
import 'package:rateel/lessons/recitation_lesson_page.dart';
import 'package:rateel/lessons/recitation_recorder.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  // No audio plugin in widget tests: answer the audioplayers channels.
  setUpAll(() {
    final m = TestDefaultBinaryMessengerBinding.instance.defaultBinaryMessenger;
    for (final ch in const [
      'xyz.luan/audioplayers',
      'xyz.luan/audioplayers.global',
    ]) {
      m.setMockMethodCallHandler(MethodChannel(ch), (_) async => null);
    }
  });

  const lesson = Lesson(
    id: 'practical-lesson-1',
    title: 'تطبيقات عملية',
    description: '',
    type: LessonType.practice,
    minutes: 15,
  );

  test('screen 09: mock recitation lesson is the practice lesson of 02', () {
    final l = lessonsOf('noon-meem-practical');
    expect(l.single.id, 'practical-lesson-1');
    expect(l.single.type, LessonType.practice);
    expect(RecitationContent.lessons, contains('practical-lesson-1'));
  });

  test('screen 09: content loads سورة الناس 1–6 with rule letters', () async {
    final c = await RecitationContent.load('practical-lesson-1');
    expect(c, isNotNull);
    expect(c!.steps, hasLength(6));
    expect(c.steps.map((s) => s.ayah.ayah), [1, 2, 3, 4, 5, 6]);
    expect(c.reciter, 'الحصري');
    expect(c.ruleColour, 'green');
    for (final s in c.steps) {
      expect(s.marks, isNotEmpty);
      for (final m in s.marks) {
        expect(m.to, lessThanOrEqualTo(s.ayah.words[m.word].text.length));
      }
    }
  });

  testWidgets('screen 09: record, stop, ayah counted; denied microphone', (
    tester,
  ) async {
    tester.view.physicalSize = const Size(1844, 853);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    final fake = FakeRecorder();
    recitationRecorderFactory = () => fake;
    addTearDown(() => recitationRecorderFactory = MicRecorder.new);

    await tester.runAsync(() async {
      await tester.pumpWidget(
        const MaterialApp(home: RecitationLessonPage(lesson: lesson)),
      );
      // Content loads from the asset bundle.
      for (var i = 0; i < 20; i++) {
        await Future<void>.delayed(const Duration(milliseconds: 50));
        await tester.pump();
      }
    });
    await tester.pump(const Duration(seconds: 2));

    expect(find.text('ابدأ القراءة'), findsOneWidget);
    expect(find.text('انقر على زر الميكروفون للبدء في القراءة'), findsOneWidget);
    expect(find.text('استمع إلى القارئ'), findsOneWidget);
    expect(find.text('0/6'), findsNothing); // capsule draws its own text

    await tester.runAsync(() async {
      await tester.tap(find.text('ابدأ القراءة'));
      await Future<void>.delayed(const Duration(milliseconds: 50));
    });
    await tester.pump(const Duration(milliseconds: 300));
    expect(fake.recording, isTrue);
    expect(find.text('إيقاف'), findsOneWidget);
    expect(find.text('جارٍ التسجيل'), findsOneWidget);

    await tester.runAsync(() async {
      await tester.tap(find.text('إيقاف'));
      await Future<void>.delayed(const Duration(milliseconds: 50));
    });
    await tester.pump(const Duration(milliseconds: 300));
    expect(fake.recording, isFalse);
    expect(fake.takes, 1);
    expect(find.text('أعد القراءة'), findsOneWidget);
    expect(find.text('تلاوتك'), findsOneWidget);
    expect(find.text('قارن تلاوتك بالقارئ'), findsOneWidget);

    // Refused microphone: the card says so, nothing is recorded.
    fake.allowed = false;
    await tester.runAsync(() async {
      await tester.tap(find.text('أعد القراءة'));
      await Future<void>.delayed(const Duration(milliseconds: 50));
    });
    await tester.pump(const Duration(milliseconds: 300));
    expect(find.text('تحتاج إلى السماح باستخدام الميكروفون'), findsOneWidget);
    expect(fake.takes, 1);

    await tester.pumpWidget(const SizedBox());
    await tester.pump(const Duration(seconds: 2));
  });
}
