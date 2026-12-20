# Morph bridges between lesson scenes (GPT-6.3-Astra, 2026-12-20)

The owner does not want dissolves between scenes. Each bridge starts on the exact last frame of one clip and ends on
the exact first frame of the next, so the clips are joined with hard cuts (ffmpeg concat, no xfade):
`bridges.html?b1` page 16:98 → Fātiḥa page (ornament drawn in), `?b2` Fātiḥa → four-ways (1:1 and 1:2 fly to their
lines, the page melts into the green, reciter slides in), `?b3` four-ways → close-up (الرَّجِيمْ + بِسْمِ travel to the
centre). The four-ways clip is trimmed to 3.8–42.96 s (its own fades to black are cut); its narration is laid at
+34.4 s so the intro plays over b2. Full assembly order: opening (20.2) | b1 (4.0) | fatiha (10) | b2 (4.0) |
four-ways (39.16) | b3 (3.8) | lettere (9) = 90.2 s. Boundary PNGs are regenerated from the clips; video not committed.
