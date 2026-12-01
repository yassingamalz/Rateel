# Lesson 10.2 «أَحْكَامُ الْمِيمِ السَّاكِنَةِ»: script and shot list (DRAFT)

**Status:** draft script, 2026-12-01 (Claude, decision page round 7: «copioni dal libro», preparation for the Higgsfield
week). Not approved; **needs the owner's ✅ and a qualified reviewer** for the tashkīl and the rulings (rule 1.6).
**Source, only:** «التجويد المصور», ch. 10, book pp. 258–269 (PDF 4–15), transcription in
`master:docs/content/sources/musawwar/10-ahkam-al-mim-wal-nun.md`.
**Verses:** Uthmani text from the quran.com API v4 (`/quran/verses/uthmani`), verse keys checked by search; recitation
al-Ḥuṣarī Muʿallim, fragments cut at the quran.com word segments (rule 3.5). Segment times are **to measure** at build
time (`scripts/lessons/build-10-2.py`, same format as `build-10-1.py`).
**Format:** the 10.1 steps (`intro`, `definition`, `concept`, `listen`, `quiz`, `compare`, `levels`, `summary`) so the
same engine (glassy app version, or the v4 «morph» video if the owner approves it) renders it without new step types,
except `marks` (new: three muṣḥaf marks side by side) and `mistakes` (new: four cards).

Length: 21 steps, about 4:30 as a linear video.

## Steps

| # | id | type | On screen | Narration (free voice) | Verse (Ḥuṣarī) |
|---|---|---|---|---|---|
| 1 | s01-intro | intro | title «أَحْكَامُ الْمِيمِ السَّاكِنَةِ», subtitle «الدَّرْسُ الثَّانِي مِنْ أَحْكَامِ النُّونِ وَالْمِيمِ» | أَهْلًا بِكَ فِي الدَّرْسِ الثَّانِي مِنْ أَحْكَامِ النُّونِ وَالْمِيمِ. مَوْضُوعُنَا الْيَوْمَ: الْمِيمُ السَّاكِنَةُ. | — |
| 2 | s02-what | definition | «مْ» large, the sukūn lights up | الْمِيمُ السَّاكِنَةُ هِيَ الْمِيمُ الَّتِي عَلَيْهَا سُكُونٌ، وَلَهَا ثَلَاثَةُ أَحْكَامٍ بِحَسَبِ الْحَرْفِ الَّذِي يَأْتِي بَعْدَهَا. | — |
| 3 | s03-three | levels (3 rows) | الْإِدْغَامُ · الْإِخْفَاءُ · الْإِظْهَارُ | أَحْكَامُ الْمِيمِ السَّاكِنَةِ ثَلَاثَةٌ: الْإِدْغَامُ، وَالْإِخْفَاءُ، وَالْإِظْهَارُ. | — |
| 4 | s04-idgham | concept | «مْ + م = مّ», chip «م» | الْحُكْمُ الْأَوَّلُ: الْإِدْغَامُ. تُدْغَمُ الْمِيمُ السَّاكِنَةُ إِذَا أَتَى بَعْدَهَا حَرْفٌ وَاحِدٌ، وَهُوَ الْمِيمُ، مَعَ تَطْوِيلِ الْغُنَّةِ أَكْمَلَ مَا تَكُونُ. | — |
| 5 | s05-listen-baqara | listen | words, «لَكُم مَّا» lit | اسْتَمِعْ إِلَى الشَّيْخِ الْحُصَرِيِّ، وَانْتَبِهْ إِلَى الْمِيمِ الْمُدْغَمَةِ. | 2:29 fragment «خَلَقَ لَكُم مَّا فِى ٱلْأَرْضِ» |
| 6 | s06-listen-yunus | listen | «مَّا لَهُم مِّنَ ٱللَّهِ», «لَهُم مِّنَ» lit | وَهٰذَا مِثَالٌ آخَرُ مِنْ سُورَةِ يُونُسَ. | 10:27 fragment «مَّا لَهُم مِّنَ ٱللَّهِ مِنْ عَاصِمٍ» |
| 7 | s07-quiz-idgham | quiz | — | سُؤَالٌ: مَتَى تُدْغَمُ الْمِيمُ السَّاكِنَةُ؟ | options: «إِذَا أَتَى بَعْدَهَا مِيمٌ» ✓ · «إِذَا أَتَى بَعْدَهَا بَاءٌ» · «إِذَا أَتَى بَعْدَهَا وَاوٌ» |
| 8 | s08-ikhfa-def | definition | «الْإِخْفَاءُ» — لُغَةً: السَّتْرُ | الْحُكْمُ الثَّانِي: الْإِخْفَاءُ. وَهُوَ لُغَةً: السَّتْرُ. وَاصْطِلَاحًا: نُطْقٌ بِحَرْفٍ بِصِفَةٍ بَيْنَ الْإِظْهَارِ وَالْإِدْغَامِ، عَارٍ عَنِ التَّشْدِيدِ، مَعَ بَقَاءِ الْغُنَّةِ فِي الْحَرْفِ الْأَوَّلِ. | — |
| 9 | s09-ikhfa | concept | «مْ + ب», lips image (closed, no gap) | تُخْفَى الْمِيمُ السَّاكِنَةُ بِغُنَّةٍ إِذَا أَتَى بَعْدَهَا حَرْفٌ وَاحِدٌ، وَهُوَ الْبَاءُ. وَتَنْطَبِقُ الشَّفَتَانِ دُونَ فُرْجَةٍ. | — |
| 10 | s10-listen-fil | listen | «تَرْمِيهِم بِحِجَارَةٍ», «تَرْمِيهِم بِـ» lit | اسْتَمِعْ إِلَى الْإِخْفَاءِ الشَّفَوِيِّ فِي سُورَةِ الْفِيلِ. | 105:4 «تَرْمِيهِم بِحِجَارَةٍ مِّن سِجِّيلٍ» |
| 11 | s11-listen-baqara8 | listen | «وَمَا هُم بِمُؤْمِنِينَ» | وَمِثَالٌ آخَرُ مِنْ سُورَةِ الْبَقَرَةِ. | 2:8 fragment «وَمَا هُم بِمُؤْمِنِينَ» |
| 12 | s12-izhar | concept | «الْإِظْهَارُ» — لُغَةً: الْبَيَانُ; chips: every letter but م ب | الْحُكْمُ الثَّالِثُ: الْإِظْهَارُ، وَهُوَ لُغَةً: الْبَيَانُ. تُظْهَرُ الْمِيمُ السَّاكِنَةُ إِذَا أَتَى بَعْدَهَا أَيُّ حَرْفٍ مِنْ حُرُوفِ الْهِجَاءِ، إِلَّا الْمِيمَ وَالْبَاءَ. | — |
| 13 | s13-listen-izhar | listen | «أَمْ لَمْ تُنذِرْهُمْ لَا يُؤْمِنُونَ» | اسْتَمِعْ إِلَى الْإِظْهَارِ الشَّفَوِيِّ. | 2:6 fragment «أَمْ لَمْ تُنذِرْهُمْ لَا يُؤْمِنُونَ» |
| 14 | s14-tanbih | concept (warning) | «و · ف», «هُمْ فِيهَا» | تَنْبِيهٌ: لِيَحْذَرِ الْقَارِئُ مِنْ إِخْفَاءِ الْمِيمِ السَّاكِنَةِ إِذَا أَتَى بَعْدَهَا وَاوٌ أَوْ فَاءٌ، لِاتِّحَادِ مَخْرَجِ الْمِيمِ مَعَ الْوَاوِ، وَقُرْبِهِ مِنَ الْفَاءِ. | 2:39 fragment «هُمْ فِيهَا خَـٰلِدُونَ»; 2:255 fragment «أَيْدِيهِمْ وَمَا خَلْفَهُمْ» |
| 15 | s15-quiz-tanbih | quiz | — | سُؤَالٌ: مَا حُكْمُ الْمِيمِ فِي «هُمْ فِيهَا»؟ | «الْإِظْهَارُ» ✓ · «الْإِخْفَاءُ» · «الْإِدْغَامُ» |
| 16 | s16-compare | compare (3 cards) | the book's table p. 265 | فِي الْإِظْهَارِ: يَخْرُجُ الْحَرْفَانِ بِارْتِفَاعَتَيْنِ، وَصَوْتُ الْأَوَّلِ ظَاهِرٌ. وَفِي الْإِخْفَاءِ: بِارْتِفَاعَةٍ وَاحِدَةٍ، وَصَوْتُ الْأَوَّلِ ظَاهِرٌ. وَفِي الْإِدْغَامِ: بِارْتِفَاعَةٍ وَاحِدَةٍ، وَيَتَحَوَّلُ الْأَوَّلُ إِلَى الثَّانِي. | — |
| 17 | s17-marks | marks (new) | three muṣḥaf marks: «لَكُم مَّا» (no sukūn + shadda), «تَرْمِيهِم بِحِجَارَةٍ» (no sukūn, no shadda), «هُمْ فِيهَا» (head of khāʾ ۡ) | وَفِي ضَبْطِ الْمُصْحَفِ: عَلَامَةُ الْإِدْغَامِ تَجْرِيدُ الْمِيمِ مِنَ السُّكُونِ وَتَشْدِيدُ الْحَرْفِ التَّالِي، وَعَلَامَةُ الْإِخْفَاءِ تَجْرِيدُهَا مِنَ السُّكُونِ دُونَ تَشْدِيدٍ، وَعَلَامَةُ الْإِظْهَارِ رَأْسُ الْخَاءِ فَوْقَ الْمِيمِ. | — (text rendered with the muṣḥaf marks: the font must show ۡ, check Amiri Quran) |
| 18 | s18-quiz-marks | quiz | the three words, which one is ikhfāʾ? | سُؤَالٌ: فِي أَيِّ مِثَالٍ إِخْفَاءٌ شَفَوِيٌّ؟ | «تَرْمِيهِم بِحِجَارَةٍ» ✓ · «لَكُم مَّا» · «هُمْ فِيهَا» |
| 19 | s19-mistakes | mistakes (new, 4 cards) | the four mistakes, one example each | وَمِنْ أَبْرَزِ الْأَخْطَاءِ: إِطَالَةُ الْغُنَّةِ عِنْدَ الْإِظْهَارِ، وَتَقْصِيرُهَا عِنْدَ الْإِدْغَامِ وَالْإِخْفَاءِ، وَتَرْكُ فُرْجَةٍ بَيْنَ الشَّفَتَيْنِ عِنْدَ الْإِخْفَاءِ، وَإِخْفَاؤُهَا عِنْدَ الْوَاوِ وَالْفَاءِ. | examples (text only): «أَنْعَمْتَ» (1:7), «لَكُم مَّا», «هُم بِٱلسَّاهِرَةِ» (79:14), «عَلَيْهِمْ وَلَا» (1:7) |
| 20 | s20-repeat | repeat (app only) | 105:4 | دَوْرُكَ الْآنَ! اسْتَمِعْ، ثُمَّ رَدِّدْ، وَأَخْفِ الْمِيمَ عِنْدَ الْبَاءِ بِغُنَّةٍ، وَشَفَتَاكَ مُنْطَبِقَتَانِ. | 105:4 |
| 21 | s21-summary | summary | 4 points | أَحْسَنْتَ! تَعَلَّمْتَ الْيَوْمَ: أَوَّلًا، لِلْمِيمِ السَّاكِنَةِ ثَلَاثَةُ أَحْكَامٍ. ثَانِيًا، تُدْغَمُ فِي الْمِيمِ بِغُنَّةٍ كَامِلَةٍ. ثَالِثًا، تُخْفَى عِنْدَ الْبَاءِ بِغُنَّةٍ. رَابِعًا، تُظْهَرُ عِنْدَ بَاقِي الْحُرُوفِ، وَاحْذَرْ إِخْفَاءَهَا عِنْدَ الْوَاوِ وَالْفَاءِ. بَارَكَ اللَّهُ فِيكَ. | — |

Notes for the reviewer
- Step 4 / 21: the book says the idghām ghunna is lengthened «أكملَ ما تكون» (p. 259, footnote to p. 317); step 21
  says «بِغُنَّةٍ كَامِلَةٍ» for brevity — **check**: keep «أَكْمَلَ مَا تَكُونُ» if the reviewer prefers the book's words.
- Step 9: «وَتَنْطَبِقُ الشَّفَتَانِ دُونَ فُرْجَةٍ» summarises the picture caption of p. 261 («بانطباقهما … دون مجافاة ولا
  كزّ») and mistake 3 of p. 269.
- Step 2 is not a sentence of the book (the book goes straight to the three rulings, p. 258): a one-line bridge.
- The quran.com Uthmani text writes the sukūn as «ْ»; the muṣḥaf mark «ۡ» (head of khāʾ) of step 17 must be shown with a
  muṣḥaf-style text (e.g. the book's spelling, already in the transcription) and checked by the reviewer.

## Shot list (who makes what), video version

Same split as 10.1 v4 (`docs/production/motion/README.md` on `lesson/10-1`): **all Arabic text, letters, marks, chips,
bars and cards are code**; AI images / clips are text-free backgrounds and organic motion only.

| Steps | Layer | Made by | Prompt / note |
|---|---|---|---|
| 1, 21 | opening / closing skyline | reuse 10.1 `i03` (ChatGPT) | — |
| 2–7, 12–16 | neutral backgrounds | reuse 10.1 `i04` / `i17` waves | — |
| 8–11 | lips closed, side view, no face (only mouth silhouette, stylised) | ChatGPT still → Higgsfield / Flow clip (lips close softly, 3 s loop) | prompt L10-2-A below |
| 17 | open muṣḥaf under an arch (text-free page) | reuse 10.1 `i16` | — |
| 19 | four small card backgrounds | code | — |
| listen steps | listening backgrounds | reuse 10.1 `i07` / `i13` | — |

Prompt L10-2-A (ChatGPT image, then the start frame of a Higgsfield / Flow clip):
```
Flat 2D vector illustration, Rateel lesson style (deep emerald green background, soft gold rim light, subtle Islamic
geometric pattern far in the background). A stylised human mouth in pure side profile, only the lips and a hint of the
chin, no nose, no eyes, no face: an abstract anatomical diagram, not a portrait. Lips gently closed and touching along
their whole length, no gap, relaxed (not pressed). A faint warm glow behind the lips suggests the nasal sound. No text,
no letters, no Arabic writing. 16:9, 1920x1080, clean edges, generous empty space on the left for on-screen text.
```
Clip (Higgsfield / Flow, start frame = the image): «the lips stay closed, a soft warm glow pulses once behind them, very
slow, 3 seconds, no camera move, no text».

## Next
1. Owner's ✅ on the style (10.1 v4, decision page r7 Q5) and on this script; qualified review of the Arabic.
2. `scripts/lessons/build-10-2.py` (segments of 2:29, 10:27, 105:4, 2:8, 2:6, 2:39, 2:255 from quran.com), free-voice
   audio + Whisper check, render.
