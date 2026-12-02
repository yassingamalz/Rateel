# Flutter app: lessons learned

Rules learned while building the screens. Read with `DECISIONS.md` before any work; add a line here in the same
commit whenever the owner corrects the way of working. Newest at the bottom of each section.

## References
- **ChatGPT references are visual only** (owner, 2026-11-21). Layout, colours, shapes, sizes and motion come
  from the reference; **texts and data always come from the app** (`src/assets/data/*.json`, later the real
  backend): titles, descriptions, counts, progress, levels. If the reference shows different wording or numbers
  (e.g. screen 03: course 3 description, the «0%» with a 30% bar), keep the app's data and do not flag it as a
  defect.
- **New references are generated from the app, not from the old ChatGPT references** (owner, 2026-11-25): ChatGPT
  drifted out of the app's style when given the old `lesson-production` images. Every prompt for a new screen
  attaches **screenshots of the approved Flutter app** (`docs/flutter/app-references/`, captured from `master` at
  1844x853) and says «same style as the attached app screenshots, do not invent a new style». Old ChatGPT images
  may still be attached only for the layout idea, after the app screenshots, and the prompt says so. Refresh the
  screenshots when a new screen is approved.
- Values in a reference that are only an example (progress 30%) are not design: progress starts from the real
  value (0% for a new user).

## Critic
- **Ask the owner before launching the critic** (owner, 2026-11-24): it consumes a lot. Propose the critic
  round, say why, and wait for a yes; never start it on your own.
- The critic gets **no list of accepted differences**: it scores the whole screen one to one, placeholders
  included. Only owner-approved (✅) decisions are skipped (`CRITIC.md`, 2026-11-20).
- Any deviation from the reference is **asked before it is built**, not built and listed afterwards.
- Re-run the critic on the latest build: captures from an older build give stale findings.
- **Critic at phone size only (915×412)** (owner, 2026-11-24, screen 11): no desktop critic; the owner tests on the
  phone. Always check brightness of round elements (avatars, discs, medals), that every text uses the app's
  standard type styles, and the optical position of every text.

## Building
- **Verify element by element with numbers before showing anything** (owner, 2026-11-24, screen 11): boxes of every
  element (±4 px at 853), gradient and line profiles, zoomed side-by-side per region. Whole-screen looks hide errors.
- `Image(repeat: ...)` needs `fit: BoxFit.none`, or the default `scaleDown` shrinks the tile to the box height.
- Readex Pro sets Arabic low in its line box: in pills and buttons, centre the text optically
  (screen 03: lift 0.45u), and check it in a zoomed comparison.
- Flutter web needs mouse drag enabled explicitly for horizontal scrolling (`ScrollBehavior.dragDevices`).
- Ornaments that should run "under" the side rail: let the screen's Stack overflow (`Clip.none`); the rail panel
  is opaque and drawn on top, with its shadow.
- Traced SVGs from the owner keep their colours; small edits (trim the viewBox, split a sub-path to change its
  opacity) are logged in `ASSETS.md`.
- `flutter_svg` ignores SVG filters: assets with glows (e.g. CR-11) are spares, not used.

- **Performance** (owner, 2026-11-24: "animations feel heavy"): no endless animation may rebuild more than the element
  it animates; one controller per small `AnimatedBuilder`; `RepaintBoundary` around repeated items and static
  backgrounds; no blur on live content or platform views. Diagnosis and fix plan: `PERFORMANCE.md`.

## Assets from the owner
- Evaluate PNG and SVG separately: the SVG "reconstructions" can differ from the PNG (shape, fill). Use the one
  closest to the reference; SVGs with masks, CSS `<style>` or filters do not render correctly in flutter_svg.
- A critic's prompt can be wrong about the reference: before replacing an asset, zoom the reference (screen 03:
  the emblem's pages are dark with a gold rim, not filled).
- Check text in pills on the phone screenshots too: a few px of padding difference shows on small screens.

## Build
- APK: `tools/flutter-review/build-apk.sh`; keep `org.gradle.workers.max=1` (proxy rate limits).

## Phone checks (2026-11-21)
- Every size is in u, **line widths too**: a 4 px rim designed at 853 px height is 0.47u; fixed pixels become
  very thick on a phone (≈ 410 logical px high).
- The phone's system text zoom must not change the layout: the app ignores it (`withNoTextScaling`); text size
  will be an in-app setting.
- Check every build also at phone size: `viewport 915×412, deviceScaleFactor 2.625` (Playwright).
- Every APK gets a higher version (`build-apk.sh`) so it updates the installed app.

## Web build in the cloud container (2026-11-22)
- Build the review web app with `flutter build web --release --no-web-resources-cdn`: the default build loads
  CanvasKit from gstatic.com, which the headless browser cannot reach here (blank page).
- The APK version is the commit count on HEAD: in a shallow clone it is tiny (1.0.5) and the phone refuses to
  update an app with a higher version. Run `git fetch --depth=1000 origin <branch>` before `build-apk.sh`
  (2026-11-22).
- `CrossAxisAlignment.end` in a Column under RTL puts children on the LEFT: use `start` for right-aligned Arabic.
- A screen opened by a review link (initial routes) has nobody awaiting its route result: signal completions through
  the shared notifiers (`unitCompleted`), not only through `Navigator.pop(result)`.
- Signed numbers inside Arabic text («+10 نقطة») flip to «10+» in RTL: wrap them in an LTR isolate (`⁦+10⁩`)
  (screen 22, 2026-11-26).
- Amiri Quran sets tall line boxes (harakat): give the verse a box of ~2× the font size and `height` ≈ 1.3, or a
  `FittedBox` silently shrinks it (screen 22).
- **Appending to a doc from a script: read first, then open for writing** (2026-11-29, screen 13). `open(p,'w').write(open(p).read()+x)`
  truncates the file before reading it: `DECISIONS.md`, `STYLE-CONFLICTS.md` and `ASSETS.md` were emptied in two commits and rebuilt
  from the history. After any scripted doc edit, check `git diff --stat` (no large deletions) before committing.
- **Generated assets are vectors (SVG) from 2026-11-29** (owner). Ask ChatGPT for a clean SVG: flat shapes and linear/radial
  gradients only, no embedded raster, no filters / blur / masks (flutter_svg ignores them), transparent background. For an
  element of a reference, crop it from the reference and attach the crop with «recreate exactly» (works better than describing it).
- **Critic captures go into the repo as JPG (quality 85), not PNG** (2026-11-29): phone captures at ×2.625 are ~1.5 MB each as PNG and
  made the mode-B patch zip 60 MB (limit 30 MB per file).
- **Files sent to the owner stay under 30 MB each** (owner, 2026-11-29): a larger zip / bundle is split into parts
  (`split -b 28M`) with a LEGGIMI on how to join them (`cat` / `copy /b`). **Exception: the APK is always sent as ONE file,
  never split** (owner, 2026-11-29: «dammelo unico»; APK 1.0.739 was 35 MB and went through as one file).
- **APK build when Maven Central fails through the proxy** (2026-11-29, APK 1.0.739): Central answered 404 (earlier 429), and the
  plugin portal redirects there too. Run `tools/flutter-review/build-apk.sh` once (it installs the SDKs and writes the version in
  `android/local.properties`), then in `app_flutter/android`: `./gradlew assembleRelease --init-script
  ../../tools/flutter-review/central-mirror.gradle -Ptarget-platform=android-arm64 -Pdart-defines=<base64 of RATEEL_VERSION=1.0.N>`.
  The init script puts Google's mirror **first** in `pluginManagement` (the plugin portal stays, after it), adds it to
  `dependencyResolutionManagement` and only **rewrites** Central URLs in project repositories (adding a project repository breaks
  «prefer settings repositories»). Pass it per build; do not write it into `~/.gradle` (refused by the session's permissions).
  Check the result with `aapt dump badging` (versionName).
- **Screenshots for the owner must look like the phone APK** (owner, 2026-11-29). No Android emulator in the cloud container (no
  KVM): capture the web build at the owner's phone size (the owner's screenshots are **2400×1080**, DPR 2.625, with an
  **80 px black camera cut-out** on the left: app area ≈ 884×411 logical), same fonts and assets (checked 2026-11-29 on 03 dark:
  mean difference ~4/255 per pixel against the owner's phone screenshot, layout identical), and say what can still differ (native splash, video player, system bars / camera cut-out, sounds).
- **Review aids need a review build** (2026-11-30, E3): build the web app for captures with `--dart-define=RATEEL_REVIEW=true`,
  or every `?…` link is ignored (blank captures of the wrong screen). APKs from `build-apk.sh` are review builds unless `--store`.
- **A new learner starts at zero** (owner, 2026-11-30): points, badges and achievements are real and saved; captures of 13 / 27
  that need the old mock add `?demo=1`.
- **Questions and priorities for the owner go on a decision page** (owner, 2026-11-30: «tieni standard il modo in cui abbiamo fatto
  l'artefatto»), never as a bare list in the chat, which the owner found hard to follow. Model: https://claude.ai/artifact/XBENwKmvJ8eZai8vFHo9fD.
  Each question shows the real app capture it is about (copied from the review page) with a red box on the spot, then «Cosa succede»
  and «Perché conta» in plain Italian, radio options with Claude's pick marked «consiglio», a note field; beside it the priority list
  (drag / arrows, fai / dopo / no). Answers are saved in the page's db (`plan/owner`); read them with the artifact data tool. When the
  owner says «vai» without saving, go with the «consiglio» answers and log them as such.
- **Icons side by side must look the same size** (owner, 2026-11-30): never put icons of different shapes in one box with `contain`
  (a wide book shrinks, a narrow flame looks light). Give each the same bounding-box area, or measure it against its neighbours on
  the capture (e.g. the 13 tab icons ~40 px tall at phone size).
- **Do not re-compare approved screens with their references** (owner, 2026-12-02: «abbiamo già confermato»). When asked what is
  missing, look for screens that do not exist yet (menu items that open 14, dialogs that should be pages, states never drawn).
- **New screens reuse the app's own buttons** (owner, 2026-12-02, offline state of 07: «i pulsanti devono matchare l'applicativo nel colore, nel shadow… nello stile»). Use the button family of the screen it lives in (lessons: the glass `LessonPill` of «تخطي»; popups and pages: their existing buttons); the main action may take the **gold fill** on the same pill (`LessonPill.goldFill`: only the colour changes; rim, glow and shadow stay those of the family, owner 2026-12-02).
- **Text never touches a line or an ornament** (owner, 2026-12-02, rate popup: «la scrittura tocca il listello»). Check the zoomed capture of every title: harakat and shadda above (e.g. «رتّل») and descenders below (ر، ي، ؟) need clear space from arcs, star rows and gold dividers; move the text, not the ornament, when a new title is taller than the approved one.
- **Read the stream page's latest answers before every step** (owner, 2026-12-02: «c'erano altre modifiche che ti avevo passato nel file dell'artefatto, perché non le hai sistemate?»): list the page's `answers` collection, apply every saved note and say which were applied.
- **Match a reference one to one, stacking order included** (owner, 2026-12-02, level-up: the medal in front of the card with its shadow): overlay the reference at its own size (50 %) and measure before showing.
- **No Western exclamation marks in Arabic titles** (owner, 2026-12-02, «مستوى جديد!»): write the title without «!».
