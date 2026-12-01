# Next steps: tablets and screen sizes (waiting; owner r8: «the frame for now, adapting later, before release»)

**Today** (PR #102): on 4:3 tablets the phone layout is drawn inside a frame (bands above and below); phones from 16:9 to
21:9 and text size 90–110 % are checked by the golden tests (`test/goldens/`).

**Goal:** screens that fill a tablet instead of the frame.
1. Inventory sheet: every screen at 1024×768 and 1280×800 without the frame (dark + light), what breaks (titles under other
   elements, short panels, sparse grids). First captures: `decision page shots6/*-t1024.jpg`.
2. Layout rules per family: course / unit / lesson grids (more rows), lesson screens 07 / 08 / 09 / 10 / 22 (taller panels,
   larger Arabic), 13 / 27 / 29 / 11 (side panel wider), overlays 24 / 25 / 28 (centred, max width).
3. One breakpoint helper in `lib/core/` (aspect ratio, not width alone); the frame stays as a fallback for screens not adapted.
4. Goldens at tablet sizes for every adapted screen; review page captures for the owner.
5. Order: 03, 05, 06, then the lessons, then the rest.
