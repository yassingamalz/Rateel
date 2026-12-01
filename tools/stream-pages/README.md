# Stream pages (one claude.ai artifact per stream)

`python3 gen.py <out>` writes `<out>/<stream>/index.html` from `pages.json` (stats, tasks, questions, links) with the look of the
decision page (`style.css`). Each page is published as its own artifact with `capabilities: {db: {}}`; the owner's answers are
saved in its db doc `answers/r1` (next round: change `doc` to `answers/r2`). Images: paths relative to the page, uploaded as the
artifact's files (or copied server side from the decision page). URLs in `docs/flutter/next-steps/README.md`.
