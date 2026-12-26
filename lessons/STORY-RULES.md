# Story rules: continuity, change, and animation that teaches (owner, 2026-12-23)

The owner's words: the elements must be in some way **common, to give a sense of continuity**, but at the same time **also change**;
and **the animations must serve the lesson**, so that lessons are understood **from the animations too**, and stay in the learner's mind.

## 1. Common and changing
| Always the same (the learner feels at home) | Changes in every lesson (never a copy) |
|---|---|
| colours, line, light, grain; flat letters, gold = what is being taught | the main action: the transformation that shows this rule |
| the moon at the beginning and at the end; the way home at the closing | which places are crossed, in what order, the hour and the light |
| the reciter with the Mushaf; the golden line under the verse | where the reciter sits, what is around |
| the **signs**: threads of light = ghunna, light in the slit = hidden, small meem = iqlab | one **object of the lesson**, seen only there (in U5.L6 the shell) |
| the stars of the summary; quiz with three answers | the shape that carries the answers (bubbles, arches, leaves, lanterns...) |

- An element of an earlier lesson may come back, but **with a reason and changed**: e.g. the shell of the iqlab seen closed in the distance when a lesson recalls it.
- Never open two lessons in a row with the same first ten seconds of action.
- The signs are one dictionary for all the lessons: `lessons/SIGNS.md`. A new sign goes there first; the same idea never gets a second sign.

## 2. The animation is the explanation
For each lesson write, before anything else:
1. **The rule in one sentence.**
2. **The rule as one physical action**: what happens to the letter happens to a thing. Hidden = it goes under something and still glows; clear = it stays whole and separate; merged = two drops become one; long = it stretches for as many beats as the voice.
3. **The one picture to remember**: the frame the learner should still see the next day. It comes back in the summary.
4. The table **word heard / thing seen**, for every step.

Tests, answered in writing in the lesson's `NOTES.md`:
- **Without sound:** would someone who sees only the pictures understand what happens to the letter?
- **Take it away:** if a movement is removed, is something of the lesson lost? If not, remove it or change it.
- **Right meaning:** does the action say exactly the rule, and nothing false? (A merged letter must not look hidden.) In doubt, ask the owner.
- **Beauty comes after:** no effect only because it is beautiful.

## 3. The owner's corrections that hold for every lesson (2026-12-24)
- **An example right after each rule**, recited by al-Husary, not only at the end (said on U5.L2, reported by its session).
- **From the next video on (U0.L6; owner, 2026-12-25): when a concept can be helped by an image, the lesson uses it.** The image must be clever or creative enough to be really tied to the concept, not a decoration beside it (the owner's examples: the ta'awwudh = a fortress that closes round the reader; the basmala = the boat that brings you to each surah). For every concept, before the story: "is there one thing one can SEE that works the way this rule works?". If yes, it carries the explanation; if not, the concept stays plain. **It does not mean more things on the screen**: one image for each concept, calm; the videos made so far are the measure («finora i video mi piacciono un sacco»).
- **A difficult word is explained** by the voice right where it is first heard, and written small with its meaning (2026-12-25; `LEARNED.md` 5b).
- **The tanwin is shown with its three signs** (fath, kasr, damm), not only the damma (same).
- **History is told concretely**: where, when, which town, on the real map (`U0.L1-al-quran/land.py`); what is not in the book carries its source.
- **Voice and picture together**: a thing appears when its word is heard.
- **Every video ends by leading to the next lesson** (owner, 2026-12-26: «mi piace»; rule from now on). The last sentence, after «بَارَكَ اللَّهُ فِيكْ», says with words what comes next, and names the place or the object where it begins; the picture gives the same indication (the light goes there, or stops just before it). The next lesson really starts from there. Done so: lesson 10 «نلتقي عند البئر، مع مخارج الحلق», lesson 11 «نلتقي عند الصخرة، مع مخارج اللسان», lesson 12 part 1: the light stops before the tip of the rock, «نلتقي هناك». The last lesson of a unit leads to the next unit. Before writing it, look in `STATUS.md` which lesson comes next. Lessons already published are not changed for this.
- **Sounds: nature first, few bells.** Birds must be heard (`engine/audio/birds.wav`, `bird.wav`), soft, under the voice; the bell is rare and soft: the engine keeps those of the right answers and keeps the others at least 45 s apart (said on the intro: «quel bing bing si sente spessissimo»). Bird sounds: National Park Service (Yellowstone, dawn chorus and American robin), public domain, nps.gov/yell sound library, cleaned.
- **Words that become something else really flow into it** (`U0.L0-intro/morph.py`), never vanish and reappear.
- **Text written on one line has one baseline**: render the whole sentence, then light its words.
- **The recitation starts at the very first letter of the words shown**, never inside a word, with 1-2 s of quiet before it; a short whole aya is best, but words are not added only to reach the beginning of the aya; how to cut it: `LEARNED.md` 2.

## 4. Rules said by the owner on 2026-12-25 (U1.L1), for every lesson
- **No name and no concept without its content** (see the next point for the part of the names that goes in the intro). A person, a book, a group or a technical word named in a lesson is explained to the learner in one or two short sentences and with a picture, the moment it is named: who (what he did), where (on the real map), when, and **why it matters to the one who learns**. Said on «المشارقة والمغاربة», al-Shatibi, Ibn al-Jazari. If there is no room to explain it, it is not named. What the book does not say carries its source, and the owner confirms it with the story. In the table «heard → seen» of `NOTES.md` every name has its explanation.
- **Concepts and names are two different things** (owner, 2026-12-25). A **concept** is always explained in the lesson, in few words. The **names of people and places** get their part in the intro («أَسْمَاءٌ وَأَمَاكِنُ», to be made: `BACKLOG.md`). Once it exists, when such a name comes back the voice says now and then something like «as we said in the introduction; if you do not remember it, go back to it», **not every time**, not to be repetitive.
- **Inside the island there are the small islands**: one for each lesson of the unit, with the object of the lesson (sketch b, 2026-12-24, `U0.L0-intro/unit/`, `engine/unit.py`). The opening of a lesson goes sea → island of the unit → small island of the lesson.
- **One really enters the island**: never a picture that is zoomed and stops. The camera travels: near things pass faster than far ones, something is alive on the way, and one goes *into* the first place of the lesson without a cut. The arrival as it was (light on the island, going down to it) was liked: it stays as the beginning of the way. **Confirmed standard: `engine/entry.py`, about 8 s (sample of U1.L1).** It changes **from unit to unit** (`style=`): unit 1 `moon`, then `stones`, `clouds`, `boat`; in all of them every small island of the unit is seen and the light becomes the moon.

## One unit, one world (owner, 2026-12-25)
- **Entrance** (`engine/entry.py`, `style="map"`): it says «we have come into this unit, and we go to this lesson». 1. All the big islands from above, about two seconds. 2. Down to the island of the unit, whole, with all its small islands, about a second and a half still. 3. The light goes to the small island of the lesson, zoom, one goes in. Never start from a detail. **From the second lesson of a unit on** (owner, 2026-12-25, on U1.L2): the island of the unit and the small islands of the lessons already seen, with the stones between them, are **lit from the first second, seen from above**; the light waits on the last small island and goes on the stones to the next one, only forwards, until the unit is closed. **First lesson of a unit:** the light goes from the big island before to the next big island. `entry.py` does both by itself.
- **Sign of the unit**: the shape in the middle after the entrance, that becomes the title. One for each unit, the same in all its lessons. **It need not be stars in the sky (owner, 2026-12-25, standard for all the units): it can be anything that belongs to the place of the unit** (an animal, water, a light, a thing of that place), born from the light of the entrance. Show the owner two or three on the real background before choosing. Unit 1: a constellation that draws ض (`core.constellation`); unit 2: five white doves that come out of the light and rise over the valley (`scenes.doves` of U2.L1), after a ع made of stars was refused. **It must make sense where it is**: in a sky stand stars, not a drop (refused by the owner on 2026-12-25). Small stars have eight points, never four (they look like crosses), no long rays (Christmas star). **The light becomes the shape without two shapes one over the other**: it shrinks until it is the heart of the star, then the rays come out (`heart=` in `entry.py`; fault seen by the owner).
- **Surroundings**: the lessons of a unit turn around the same places (unit 1: river, workshop of the letters, courtyard with the basin, porch, road), so that one feels it is one thing. **But every lesson brings something new**: another hour, another corner, another object, another story. Never a copy of the one before, never a world that has nothing to do with it.
- **What a lesson's rule is built on is explained in that lesson** (owner, 2026-12-25, U1.L1: المشارقة، المغاربة، أبجد هوز), in one or two sentences with an image, even if another video speaks of it later. Only the life of a person can wait for the video of the names.
- **Say why, not only what** (owner, 2026-12-25). When a rule can seem arbitrary, the lesson gives its reason in one or two simple sentences, with an image: people remember what they can reason about. Two kinds of reason, one is enough: **the mouth** (try to say it the other way: it is hard, or it becomes another sound) and **the science** (what the breath, the voice or the tongue really do). The owner's example: why the alif is always sakin. Not in every sentence: where it helps to understand.
  - The reason must be true and have a source (the book, or a known book of tajwid; write it in `NOTES.md`). If the scholars give it as transmitted and not explained, say that it is recited so because it was received so. Never invent a reason, and never say that ease is why the Qur'an is recited in a way: the reason helps to understand, the recitation is received.
  - Before the story, for every rule of the lesson: «why is it so?». No answer with a source: ask the owner.
  - **It holds for every next lesson** (owner, 2026-12-25, said again: ghunna, opening of the mouth, fatha, kasra: «dar motivo un po' logico alle persone»): each sign, quality or movement of the mouth says **what it is for, or what happens if it is missing**. Test on the finished script: a beginner who asks «and why?» finds the answer in the lesson. Best picture: the thing done right beside the thing done wrong.
  - Reasons already in the book (`curriculum/sources/`), to start from:

    | What | Reason | Where | Lessons |
    |---|---|---|---|
    | Ghunna | Half of the nun is made by the tongue, half by the nose: the mouth is closed and the sound finds its way through the nose. Without it the nun is not whole | ch. 06 p. 112, 123; ch. 07 l. 67; ch. 10 p. 283 | U2.L6, U3.L10, U5 |
    | Idgham with ghunna | The tongue's half moves to the place of the next letter, the nose's half stays and is heard | ch. 10 p. 283-284 | U5.L4 |
    | Fatha, damma, kasra | They are a short alif, waw and ya: the mouth opens, the lips round, the jaw goes down with the middle of the tongue up. Done halfway, one is mixed with another or with the sukun | ch. 05 p. 89-91; ch. 12 p. 378-387 | U1.L2, U1.L3, U7.L1 |
    | Letter with a vowel | It comes out by the two parts of the organ moving apart, the still letter by their meeting | ch. 05 p. 88 | U1.L3 |
    | Alif always sakin | Tongue at rest, mouth open, nothing that meets: there is nothing to move apart. The two facts stand side by side in Ibn al-Jazari, التمهيد ch. 7 («ولا يتحرك أبدا… ولا يعتمد اللسان عند النطق بها على عضو»); he does not write «because», so the voice does not say it | ch. 05; `U2.L2.../NOTES.md` | U2.L2 |
    | Names of the letters of madd | They can be stretched | ch. 11 l. 14 | U6.L1 |
- **Model of a finished lesson: U1.L1 (N. 06)**, approved by the owner on 2026-12-25 («conferma tutto quello che io vorrei vedere»): look at it before making a new one.
