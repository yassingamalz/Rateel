# Channel and Shorts: study (started 2026-12-25)

Owner, 2026-12-25: start the Shorts now (they bring more than the lessons), close to the world of the lessons; think it
through with ChatGPT from what is already published, and customise the channel in the same direction. This is the
«channel stop» of `BACKLOG.md` on the branch `lessons`.

## Measured (YouTube Data API, 2026-12-25)
- Channel سراج الأحاديث: 3,290 subscribers, 136,224 views, 152 public videos.
- 139 vertical videos made about 134,600 views (99 %); 13 horizontal ones about 1,600.
- Vertical up to 60 s: median 483 views, best 7,010; best of all 7,509 (61 s). Nearly all are recitations of one aya.
- July-August 2024: 99 videos, about 127,600 views. Then the channel nearly stopped. 4 videos in September 2026: median 603.
- The Rateel lessons went public on 24-25 December: 4 views in all, too early to judge them.
- Watch time, retention and traffic sources are **not** readable: the key has no Analytics permission.
- Look: white picture with a black logo, aurora photo as banner, description about hadith. Nothing says tajwid or Rateel.

## What works elsewhere (API search, 5 queries, since June 2024, most viewed; not a full market study)
- How one word is pronounced, Quran Tajweed Academy: «أَعُوذُ» 11.5 M, «ٱلْحَمْدُ» 3.1 M, «ٱلضَّآلِّينَ» 760 k.
- One mistake in one letter: ض 3.8 M (10 s); ض / ظ 805 k (14 s).
- The mouth seen from inside, 5-11 s: 8.3 M, 1.7 M, 1.0 M.
- Mistakes in al-Fatiha: 959 k, 380 k, 276 k.

## Claude's proposal (🟡, nothing confirmed)
1. Main series: one word of al-Fatiha, with the moving painted head of U1.L2, 15-25 s.
2. Second series: two letters often mixed up (ض / ظ, س / ص, ح / ه).
3. Third series: an aya recited by al-Husary with its rule lit up: the bridge from today's audience to the lessons.
4. Each Short has the matching lesson as its related video (set by hand in Studio, to be checked).
5. Channel: Rateel green and gold, picture readable when small, tajwid and Qur'an in the description, course first.

Rules kept: no wrong recitation of the Qur'an, not even as an example; pronunciation content seen by a teacher.

## ChatGPT's criticism (2026-12-25, whole text: `docs/design-assets/channel-shorts/chatgpt-review.md`)
- The subscribers came to listen, not to learn: start from correct recitation with one thing to notice, not from anatomy.
- Al-Fatiha word by word runs ahead of the course; the search shows only winners; rights on al-Husary to be checked.
- Three series, one Short each per week for four weeks, then compare. Its thresholds are its own guesses.
- Name: رَتِّلْ | تعلّم التجويد. Old videos stay.

Claude accepts the order (🟡): 1 «Listen and notice», 2 «Before you read», 3 «How is it pronounced».

## Page for the owner
https://claude.ai/artifact/S7tPri1Hz9YQ3DpnNwe6c9, 12 questions, answers in db `answers/r1`. Samples (first frames, picture,
banner) in `docs/design-assets/channel-shorts/`, sources in `src/` (`comp.js` composes them, paths of the session).
Backgrounds painted by Codex. Handles without a channel on 2026-12-25: @rateel_tajweed, @rattil_tajweed, @siraajalquran.

## Owner's answers, round 1 (2026-12-25, db `answers/r1`)
- One sample for each series ✅; Orus asks, al-Husary recites ✅; picture A, the Rateel emblem ✅; new banner ✅; the sentence
  on the sadaqa jariya stays ✅; 3 Shorts a week ✅; old recitations stay and new ones may come now and then ✅.
- Look: «Il primo no» → sample 1 made again from zero (boat, basmala).
- Name: none chosen; «Si può fare come canale base e progetti?» → asked again: channel = house, رَتِّلْ = its first project.
- TikTok: «Abbiamo già tiktok» → which account, asked again.
- Teacher: «Tanto il Husary fa bene»: no teacher for the recitation; the drawing of the mouth is not covered by that.

## Samples: refused (2026-12-25)
- «Questi sono short che non renderanno mai»: they advertised a lesson to somebody who had not asked for one. Refused, all three.
- «Rumore, fruscio»: it was the bed (`water.wav`, `night.wav`) under the voice. In the pauses -17 dB with it, -71 dB without
  (`video/noise.py`, `clean.py`). **No water, wind or night bed in Shorts.** The published lessons use beds too: to be listened to again.

## Storyboards (round 3 of the page, `answers/r3`), frames in `docs/design-assets/channel-shorts/storyboard/`
**Look (owner, 2026-12-25): the same as the channel's covers and lessons**: «stroke nero no, elementi messi per bene, non troppo oro».
Flat matte teal sea, one round island centred, one large cream object, emblem above, ivory line + gold line in `cover.woff2`; gold
only on what matters, no dark outline or shadow round words, no light rays; signs on cream in ink green, the taught one in amber.
Text is centred by its measured ink; nothing important under y 1650. `storyboard/prep.py` (scenes), `storyboard/sb.js` (frames).
The first drawings (light beam on a rug, golden fork) were refused for this.

Principle: test the viewer on something they recite every day, close with a question answered by the next Short or a lesson.
- A, first: 17 times a day → 1:5 → the shadda of إِيَّاكَ → two letters in one → how many shaddas in al-Fatiha?
- B: أَعُوذُ, where is your tongue? → 113:1 → say it now → tongue and teeth → ذ and ظ, same place, what differs?
- C: at-Tawba, basmala or not? → 3 seconds → no → 9:1 → and from the middle of a sura? (lesson 5)
- Never the wrong recitation, never «90% get it wrong». A teacher must confirm: meaning and count of the shaddas (A), tongue (B).
- Most viewed Shorts looked at: known verse and a doubt on the first frame, 6-40 s. ChatGPT: `chatgpt-storyboard.md`.

## Round 3 answers (2026-12-25, db `answers/r3`)
Stories A, B, C all yes, made together (then in chat: «procedi con il video della Fatiha», so A goes first); channel = سراج الأحاديث
as the house, رَتِّلْ its project; a short touch of sound when something lights, never on the Qur'an; same videos on TikTok.

## Story A as video: `docs/design-assets/channel-shorts/fatiha/` (27 s, sent in chat, waiting for the owner)
`node text.js $LES`, then `LES=<lessons> python fatiha.py film` (about a minute). One picture without cuts: rug island → camera left →
tablet → back to the rug, so the end joins the beginning. 17 beads (2 4 4 3 4, the five prayers) light while the number is said.
Words of al-Husary 1:5 timed from quran.com (recitation 6) and seen on the spectrogram. No bed; -15 LUFS. The gate that cleans the pauses must stay
soft on Orus (it cut the last ه of «مَرَّة» once).
A teacher must confirm before publishing: «this sign keeps the meaning», and the count of the shaddas for the next Short.

**The noise the owner heard (twice, 2026-12-25): a burst of .15 s at the end of EVERY voice piece**, louder than the voice, made by
gemini-3.8-flash-tts; `tts_whole.py` takes it away, `tts.py` does not. It was in the three samples too (the bed was only part of it).
Rule for every Short: `debur.py` right after `tts.py`; `burst.py` on the pieces AND on the finished film (`fatiha.py film` now stops on it).
Transcription does not notice it. Also taken out: the `drop` touches (water sound); the old recording of al-Husary is lightly cleaned above 9 kHz.

## A, B, C as videos (2026-12-25), sound of A judged clean by the owner
The owner's message was partly garbled («chi dovrebbe ricordarsi… fai delle cose un po' reale»); read as: nobody will sit and count shaddas.
**Rule: every Short ends with something real the viewer can do at once**, not with homework.
- A (25.6 s): new ending «in your next prayer, pay attention to it», the word in the niche. The question on the count is gone.
- B (24.6 s, `lingua.py`): the mirror; behind the teeth = ز (shown as a letter only, never the wrong word), between the teeth = ذ; «try in front of the mirror».
- C (23.4 s, `tawba.py`): «you got to at-Tawba in your khatma»; three seconds; no; every other sura with the basmala (al-Husary 1:1).
  9:1 is not recited: it lasts 18 s without a pause and may not be cut.
Same engine (`fatiha.py`), texts `text.js` + `text2.js`; run `debur.py` after a new voice. Teacher: the ز / ذ drawing and sentence, the meaning of the shadda.

## Next
- [ ] Owner's yes on A (new ending), B, C.
- [ ] After the yes: upload private and scheduled, related video by hand in Studio, description, banner; the picture by hand. TikTok: the owner uploads.
- [ ] Rights on the recordings of al-Husary: not checked, for the lessons too.
