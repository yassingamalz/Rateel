# U5.L6 video A (painted world), same story as video B (2026-12-23)

`make.py` builds `lessonA.py` from the timeline of video B (`../v5-focus/lessonF.py`) and the painted world of `../v3/`: one script of the lesson, two looks. Added to the painted world: shell with hinge lying on the sand from the start, meem = pearl, threads of ghunna, the shaykh holding the Mushaf with both hands (`reciter.jpg`), far planes soft while the shell is the subject (from the depth map), petals and bubbles with trails.
Uses `focus.py` and `world.py` of `../v5-focus/`. mp4, fonts and audio are not in git.

Checks added 2026-12-23: `trans.py <start> <length>` measures the change between consecutive frames at the start and the end of a camera move (a single high value = a flash or a jump). It found a frame of vertical lines at 0:46 (trail computed over a jump of the hall height) and the edge of the next screen popping in (now `fade_`). Run it on every move of every lesson.
