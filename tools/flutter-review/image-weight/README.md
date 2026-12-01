# Image weight study (2026-12-01, owner r5)

1. `flutter build web --profile --no-web-resources-cdn --dart-define=RATEEL_REVIEW=true -o build/web-profile`, serve it on :8766.
2. `node crawl.js <worker> <workers> <log.txt>`: opens every review state of `capture-review.js` on the owner's phone
   (884×411 @2.625) and a 12.9" tablet (1366×1024 @2), dark + light, with `?imgLog=1` (main.dart: logs every painted image
   with its decoded and on-screen size; profile / debug builds only).
3. `python3 analyze.py <dir with log*.txt>`: decoded MB now vs at the largest on-screen size, per image.
4. `python3 resize.py <dir>`: shrinks every painted WebP to 1.5× its largest on-screen size (never below 128 px, skipped
   when it would save less than 20 %), keeping lossless files lossless. Result 2026-12-01: 58 files, decoded 83 → 18 MB,
   on disk 2.3 → 0.9 MB (`resized-2026-12-01.json`).
5. `python3 diff.py <dir with before/ after/>`: pixel comparison of the review captures of two builds.
Images not painted in the crawl were left as they are. New ChatGPT images: trim, WebP, then the same rule.
