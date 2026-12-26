# U2.L2 «مَخْرَجُ الْجَوْفِ» (N. 10): story and mouth (first proposal 2026-12-25, waits for the owner)
Source: the book, chapter 6 pp. 94-96, 103-105, 120; chapter 5 pp. 86-91; chapter 11 (letters of madd, «نُوحِيهَا»). Voice: `mkscript.py` -> `script.json`.

**In one sentence:** one open way, three shapes of the mouth.
**As one physical action:** one water in one channel; the smooth stone in its bed lies flat (ا), rises in the middle (ي), rises at the far end while the two stones of the mouth come near (و). The water changes shape and never stops. Channel cut open, from right to left as in the head: stone = tongue, bed = floor of the mouth, stones at the left = lips.
**Picture to remember:** the three shapes side by side, channel above and head below.
**Place:** the same valley, down at the channel, in the evening (U2.L1: before dawn to day). New: reeds, oleander, clay jars, vine arbour for al-Husary, basin where the channel ends for the questions; first stars at the end. Sign: the five doves, that come down to the edge of the channel.

| Step | Heard | Seen |
|---|---|---|
| intro | one way, why three letters? | doves come down, title |
| qanat | one water, a stone that moves | channel, the stone takes three shapes, the water runs on |
| alif, ya, waw | what tongue, jaw, lips do | channel -> head, the same shape in both |
| nuhiha | the word with all three, and the vowel before each | the mouth goes from one to the other without resting |
| muqaddar | د has a place, the alif has none | light on the tip for د; for ا the light looks for a place and finds none |
| dayyiq | ي و without madd | the same mouth, open and narrow |
| q1 دِين | after two other subjects | |
| 1:5, 114:5 | al-Husary | the head in the round window |
| q2 خَوْف / وَلَد / سُوق | after two recitations | |
| anta | silent mouth: which letter? | three shapes, time to answer, then the letter |

## Reasons said
- Three letters from one way: the tongue changes the shape (book p. 96).
- مخرج محقَّق / مقدَّر: book p. 86; the words «does not rest on any part of the mouth»: غاية المريد p. 124, shamela.ws/book/7311/162.
- **The alif is always sakin**: Ibn al-Jazari, التمهيد في علم التجويد, ch. 7 (hidden letters): «ولا يتحرك أبدا… ولا يعتمد اللسان عند النطق بها على عضو من أعضاء الفم، إنما يخرج من هواء الفم»; read on 2026-12-25 at fatihsyuhud.org/2013/04/bab-6-7-8-9-tajwid-aljazari.html (a copy on the web, not the printed book). He puts the two facts side by side, he does not write «because»: the voice says the same, without «because». (The link through p. 88, a moving letter = two parts that move away, is ours: not said.)
- Same words of Makki b. Abi Talib quoted in a forum (mtafsir.net, thread 45567): «ولا تقع الألف إلا ساكنة أبدا»; not seen in his book.

## Movement test (`moto.py`), 2026-12-25
- New positions in `engine/organs.py`: `yaa`, `waa`. With the old `ya` the way was 1.8 mm on the painting and 1.1 mm without madd (`yal`): nobody could see the difference. Now 3.8 against 1.6 mm (ي, tongue to palate) and 6.7 against 2.1 mm (و, lips). The older `ya`, `waw` are not touched (published lessons). The exact millimetres are ours, to make it visible: the book gives only «more» and «less» (p. 96).
- `waa`: the hump stands farther back than in `yaa` (أقصى / وسط). Jaw a little down in ي (p. 89-91).
- From one letter to the next in 1.5 s without passing through rest; soft palate up from the first sound to the last; no voice in the nose; fastest 6.4 mm a frame (U2.L1: 8.2).
- Measured on the finished file: sound and movement begin on the same frame, or one apart, for the opening of وَ and يَ.
- To be seen by a teacher: `story/tavola-bocca.jpg`.

## Recitation, cases not explained yet (to tell the owner)
114:5 whole and 1:5 whole, from the first letter. نّ with ghunna (unit 5); madd before the stop in «النَّاسِ» and «نَسْتَعِينُ», longer (unit 6); ص heavy (unit 3). «ٱلَّذِي يُوَسۡوِسُ» is a case of THIS lesson: ي of madd and ي with a vowel, one after the other. None of the others is said in the voice.

## Difficult words explained by the voice
أَقْصَى اللِّسَانِ · مِنْ جِنْسِهَا · مَخْرَجٌ مُحَقَّقٌ · مَخْرَجٌ مُقَدَّرٌ · ابن الجزري (who he is).

## Places and pictures (2026-12-25, approved by the owner on 2026-12-26: «Procedi con i consigli», all the advised answers of round r1)
- Painted with ChatGPT: `tools/u2l2bg.list` (sky, bank, hollow, arbour, basin), `tools/u2l2.list` (covered channel = roof and bed, stone, two lips, trays). First channel (one wall only) and first sky (no evening in it) were painted again: the way needs a roof, because the way of the voice has the palate over it.
- `scenes.py`: `duct(o, t, shape)` draws the channel; `SHAPES` = alif, yaa, waa, yal, wawl; two shapes mix with `mixs`. The same water passes everywhere, so it runs faster where the way is narrow. Never closed.
- `lesson.py` holds only the entrance, the name and the three shapes for now; `ingresso.py` joins them with the sounds (`out/ingresso.mp4`, 32.5 s). `art.py` makes the real frames in `story/`.
- Camera from the valley to the channel `DV = 3.4` s (U2.L1: 2.2).
- Page of the questions: https://claude.ai/artifact/9uyAw5kvKCtmohhtRg2eje (slug 482e66ee-dab3-4bd5-8924-fde873ee7d35), answers in `answers/r1`.
- Text of the voice read again by ChatGPT; taken: water = sound and stone = tongue said at once; «لَا يَعْتَمِدُ» in place of «لَا يَلْمِسُ» (as Ibn al-Jazari writes); «سَكَنَتَا وَقَبْلَهُمَا فَتْحَةْ». To say in the film: small front lips are not needed, the head shows them.

## The whole lesson (2026-12-26), 5:56
- **Voice**: one take of Orus (`whole/`, not in git), cut in 16 pieces; `voce.py` puts in the letters آ إِي أُو يَ وَ of the approved movement test, lengthens the pauses for the camera and for the answers of the viewer, and writes `voce.json` (seconds of the letters). «سَتَرَى فَمًا» was heard wrongly: now «سَتَرَى الْفَمَ بِلَا صَوْتْ», said again.
- **Places**: valley -> channel -> head with the small channel -> bank (نُوحِيهَا, three small channels) -> head (د has a point, ا has none) -> channel (the way gets narrow) -> head (إِي/يَ, أُو/وَ) -> basin (question 1) -> arbour (1:5 once, 114:5 twice) -> basin (question 2) -> head (your turn) -> valley under the stars.
- The small channel follows the mouth: `like(p)` reads the position of the tongue as a mixture of the five shapes.
- In question «your turn» the channel is hidden until the answer: it would tell it.
- New positions `kaf`, `sad` in `engine/organs.py` (only for the recitation). In quick words the short َ is `fathas` (small opening): with the full `fatha` the tongue ran 18 mm a frame, now 8.6 at most.
- The three signs that come to the ا and fall: Ibn al-Jazari's «لَا تَقْبَلُ حَرَكَةً أَبَدًا». His name is written, he is not drawn.
- Checks: `check.py`, `sync.py`, `salti.py`, `../tools/quizfit.py`, `../engine/check_gaps.py`, `../tools/under.py`.

## Video approved, 2026-12-26
The owner, in chat: «Fantastico. Fai la copertina» (round r2 on the page not filled in: advised answers kept, camera 3.4 s). His question: why no path is seen between the small islands, though steps are heard. Answer: six in a row touch and hide the stones; not a decision. `entry(spaced=True)` made; offered for this video too (round r3).
Covers: `cover-scenes.py` from `cover-src/` (a = round opening with the stone, b = three tablets with ا ي و, c = tunnel with three falls).

## Corrections, 2026-12-26 (owner)
Paths between the small islands seen (`spaced=True`); channel full to the left edge (outside the lips it goes on under the open sky) and the water now runs right to left like the voice (it ran the other way: `duct`, sign of the time); 22 clips of 32 made again. Cover: A, the stone repainted as a grey rock.
The owner's yes to film, cover, day and hour: 2026-12-26. On Drive and YouTube (14lvqjs-tvc), scheduled for 2027-01-07 17:00 Italian time.
