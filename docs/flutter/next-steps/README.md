# Next steps, one file per stream (owner, 2026-12-01)

The owner asked for separate next-step files per stream and, **for now, to work only on the screens** (technical and
visual work on the app). The other streams wait; each file is self-contained so a session can pick it up later.

| File | Page (owner works here) | Stream | State |
|---|---|---|---|
| `screens.md` | https://claude.ai/artifact/H2CX31GUyV2RbLTw4gvoyJ | The screens left «for the future» | done for now (2026-12-02, PRs #107–#111; only «later» items) |
| `learning.md` | https://claude.ai/artifact/T697J1n4dcdnkPh8ASSBAN | **Learning path: new videos in the app, short path** | **active**, videos wired in, owner's phone round (2026-12-26) |
| `release.md` | https://claude.ai/artifact/TQrwdV3EMbxTHuGm5GzZwT | Publication: signing, store build, privacy, crash reports, CI, iOS | waiting |
| `responsive.md` | https://claude.ai/artifact/D3FazPvKSvZSB6hnVtfFwb | Tablets and other screen sizes: layouts that fill the screen instead of the phone frame | waiting (owner r8: before release) |
| `lesson-videos.md` | https://claude.ai/artifact/7fFvh1ZAc8C2xzgt9sfCJ7 | **The 66 lesson videos: review, voice, hosting, wiring into 07** | **active** (owner 2026-12-02) |
| `question-bank.md` | https://claude.ai/artifact/3duncWBgW9zf3gnoyLWXmK | The question bank: approval, store builds, new question types' data | waiting |

Rules for every stream: `CLAUDE.md`, `PROCESS.md` (plan → build → critic → owner), `LESSONS-LEARNED.md`. Ask before the critic.

**Pages (owner, 2026-12-01):** every stream also has its own artifact page (same look as the decision page), so the owner
works on the page of the stream he wants. Answers are saved in each page's db, doc `answers/r1`; read them with the artifact
data tool. Generator: `tools/stream-pages/`. The decision page https://claude.ai/artifact/XBENwKmvJ8eZai8vFHo9fD stays for
questions across streams.
