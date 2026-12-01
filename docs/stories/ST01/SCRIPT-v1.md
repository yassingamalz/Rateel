# ST01 «كَيْفَ بَدَأَتِ الْحِكَايَةُ؟»: narration script v1 (DRAFT)

**Status:** draft, 2026-12-01 (Claude, decision page round 7: pilot story before the Higgsfield week). **Not approved.**
Needs: the owner's ✅, a qualified religious reviewer, and the quoted sentences checked word by word against the
printed Ṣaḥīḥ al-Bukhārī (the online check was not possible from this session).
**Rule (owner, r7–r8):** no people in ST01 (it is the revelation itself); the voice tells, the image shows places, light and objects (`../VISUAL-BIBLE.md`).
**Target:** 55 s. Narration in Arabic (free voice until the voice is chosen); the Quran is **recited by a reciter**
(al-Ḥuṣarī), never by the synthetic voice; Quranic text on screen is typeset by code from the quran.com Uthmani text,
never drawn by the AI.

## Sources (what each sentence rests on)
- **S1** Ṣaḥīḥ al-Bukhārī, كتاب بدء الوحي, hadith 3 (ʿĀʾisha): the seclusion in the cave of Ḥirāʾ («وَكَانَ يَخْلُو بِغَارِ
  حِرَاءٍ فَيَتَحَنَّثُ فِيهِ — وَهُوَ التَّعَبُّدُ — اللَّيَالِيَ ذَوَاتِ الْعَدَدِ»), the coming of the angel with «اقْرَأْ», the return
  to Khadīja «يَرْجُفُ فُؤَادُهُ», and her words «كَلَّا وَاللَّهِ مَا يُخْزِيكَ اللَّهُ أَبَدًا». Also in Ṣaḥīḥ Muslim (كتاب الإيمان).
- **S2** Quran 96:1–3 (the first verses revealed, per S1).
- Not in the sources, so **not said**: the date, the time of night, what the cave looked like, any gesture or feeling
  beyond «يَرْجُفُ فُؤَادُهُ».

## Script

| Scene | Time | Image (no people) | Narration / audio | Rests on |
|---|---|---|---|---|
| SC01 | 0–8 s | mountains near Makka before dawn, a far cave mouth on a ridge (SC08 / SC01 «mountain dawn» without the figure) | قَبْلَ أَكْثَرَ مِنْ أَرْبَعَةَ عَشَرَ قَرْنًا، كَانَ النَّبِيُّ ﷺ يَخْلُو فِي غَارِ حِرَاءٍ، يَتَعَبَّدُ اللَّيَالِيَ ذَوَاتِ الْعَدَدِ. | S1 |
| SC02 | 8–16 s | the empty cave (SC03 «empty cave new»), still | حَتَّى جَاءَهُ الْحَقُّ وَهُوَ فِي غَارِ حِرَاءٍ، فَجَاءَهُ الْمَلَكُ فَقَالَ: اقْرَأْ. | S1 |
| SC03 | 16–34 s | white-gold light slowly crossing the rock (symbolic, no being shown); the verses typeset by code, word by word with the recitation | (narration) فَكَانَ أَوَّلَ مَا نَزَلَ مِنَ الْقُرْآنِ: — then **al-Ḥuṣarī recites 96:1–3** ﴿ٱقْرَأْ بِٱسْمِ رَبِّكَ ٱلَّذِى خَلَقَ ۝ خَلَقَ ٱلْإِنسَـٰنَ مِنْ عَلَقٍ ۝ ٱقْرَأْ وَرَبُّكَ ٱلْأَكْرَمُ﴾ | S1, S2 |
| SC04 | 34–45 s | a quiet room at night: woven textiles, an oil lamp, a closed door (SC04 «without traveler»; no person) | فَرَجَعَ بِهَا إِلَى خَدِيجَةَ رَضِيَ اللَّهُ عَنْهَا يَرْجُفُ فُؤَادُهُ، فَقَالَتْ: كَلَّا وَاللَّهِ، مَا يُخْزِيكَ اللَّهُ أَبَدًا. | S1 |
| SC05 | 45–55 s | morning over a mountain road, light reaching a far town (SC08 «sunrise valley») | وَمِنْ هُنَاكَ بَدَأَتْ رِحْلَةُ الْقُرْآنِ: يَتَلَقَّاهُ النَّبِيُّ ﷺ، وَيُعَلِّمُهُ أَصْحَابَهُ، جِيلًا بَعْدَ جِيلٍ… حَتَّى وَصَلَ إِلَيْكَ. | bridge to ST02 / ST05, no historical claim beyond the transmission |
| end | 55–58 s | logo card «حِكَايَاتُ رَتِّل» (code) | — | — |

Timing: the Ḥuṣarī **murattal** recitation of 96:1–3 is about 15 s (the Muʿallim one is longer); measure and trim the
narration pauses, not the recitation.

## Shots for the Higgsfield week (all text-free, no people)
| Shot | Start image | Motion (clip prompt) |
|---|---|---|
| SC01 | mountain dawn, new image without the figure (prompt to write from `SCENE-PROMPTS-v2.md`, figure removed) | «very slow push-in toward the far cave mouth, mist drifting in the valley, first light on the ridge; no people, no text; 6 s» |
| SC02 | `assets/SC03-empty-cave-new.webp` | «static camera inside the empty cave, dust motes in a thin beam of moonlight; no people, no text; 6 s» |
| SC03 | same cave, later light | «white-gold light slowly spreads across the rock wall, gentle, sacred, no shape or figure in the light; no text; 8 s» (×2 for the length) |
| SC04 | `assets/SC04-illumination-without-traveler-draft.webp` or a new room image | «an oil lamp flame flickers softly in a quiet room with woven textiles; the camera does not move; no people; 6 s» |
| SC05 | `assets/SC08-sunrise-valley.webp` | «slow aerial drift over a mountain road at sunrise toward a distant town; no people, no text; 8 s» |
