"""The YouTube cover of a video, THE STANDARD chosen by the owner (24 Dec 2026, sample U0.L0-intro/cover.jpg):
scene painted by ChatGPT on the right (tools/cover.sh), brought to the green of the film; on the left the emblem, a first line in ivory (smaller) and a second in gold (larger), round letters (fonts/cover.woff2), soft warm light, no dark outline. Bottom right free.
    python tools/cover.py scene.png cover.jpg "first line" "second line" [size of the first against the second, .66] [big] ["name of the unit"]
name of the unit = a third small line in ivory under the title, between two short golden lines (owner's idea, 2026-12-25, U2.L1).
big = words and emblem about a quarter larger (owner, 2026-12-25, on U1.L1), for scenes whose island starts after x 1240 of 1920.
The second line holds the 1-3 most important words: it always fills the same width. Every vowel sign written; look at the marks from near (none may touch) and at the whole at 246 px wide. Not for Qur'an words."""
import cv2, json, os, subprocess, sys, tempfile, numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = np.float32
src, out, l1, l2 = sys.argv[1:5]; ratio = float(sys.argv[5]) if len(sys.argv) > 5 else .66; d = tempfile.mkdtemp()
a = cv2.imread(src).astype(F) / 255; h, w = a.shape[:2]; k = max(1920 / w, 1080 / h); a = cv2.resize(a, (round(w * k), round(h * k)), interpolation=cv2.INTER_CUBIC); y, x = (a.shape[0] - 1080) // 2, (a.shape[1] - 1920) // 2; a = a[y:y + 1080, x:x + 1920]
g = a.mean(2, keepdims=True); a = (a * .93 + g * .07) * F((.93, .98, 1)); cv2.imwrite(d + "/bg.png", np.uint8(np.clip(a, 0, 1) * 255))   # the painted green is a little stronger than the sea of the film
e = cv2.imread(R + "/U0.L0-intro/emblem.webp", -1); ys, xs = np.where(e[..., 3] > 25); cv2.imwrite(d + "/emb.png", e[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
json.dump(dict(bg=d + "/bg.png", em=d + "/emb.png", font=R + "/fonts/cover.woff2", t=[l1, l2], ratio=ratio, big=len(sys.argv) > 6 and sys.argv[6] == "big", unit=sys.argv[7] if len(sys.argv) > 7 else "", out=os.path.abspath(out)), open(d + "/s.json", "w"))
subprocess.run(["node", R + "/tools/cover-letter.js", d + "/s.json"], check=True); print(out, os.path.getsize(out) // 1024, "KB")
