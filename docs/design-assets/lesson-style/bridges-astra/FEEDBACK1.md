# Feedback on bridges v1 (frames rendered in Chromium: bsheet.jpg, rows b1/b2/b3 at t 0, 0.8, 1.6, 2.4, 3.2, 3.76)
- The four-ways clip will now be TRIMMED: it starts at its 3.8 s (all three lines visible, cream 42 %) and ends at its
  42.96 s (before its fade to black). `start-fourways.png` and `end-fourways.png` have been replaced with those frames
  (fourways.html draw(3.8) and draw(42.96)). Update b2's end and b3's start to match them. No black frames anywhere.
- b1: good, keep.
- b2 at 1.6 s: hard-edged rectangles (the book image sliding as a slab with dark blocks beside it). No hard rectangular
  edges ever: the page should recede/melt into the green (soft mask, vignette) while the two lines travel.
- b3 at 0.8–1.6 s: a hard-edged dark disc appears and the two words are stacked vertically. Instead: the two words
  travel straight from their places in the layout (end of line 1, start of line 2) toward the centre and meet side by
  side, the rest of the text dims away, the reciter slides out right, the background eases into e.jpg (soft, no shapes).
Edit bridges.html in place (bridges_v1.html is the backup).
