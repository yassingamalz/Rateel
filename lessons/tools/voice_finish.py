"""The finished voice of a lesson, after tts_whole.py: from the lesson's folder, voice_finish.py <heard.json> [closing step]
heard.json = {"audio/orus-s01-n.wav": [[word, from, to], ...]}: every piece heard ALONE (tts_whole.py hears the whole take, and there whisper skips first words such as «سؤال» or «وما»).
- the words of align.json are those of script.json, each at the second where it is heard; what does not match is printed (DOUBT, NOT HEARD): listen, or score it, before going on;
- a word that comes after a pause begins where the sound begins;
- in the closing the breath between the points (engine/recap.py), always in the middle of a real silence measured in the wave.
raw/ keeps the pieces as they were cut: the program can be run again."""
import difflib, json, os, re, shutil, subprocess, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import burst
SR = 24000; HEARD = json.load(open(sys.argv[1])); CLOSE = sys.argv[2] if len(sys.argv) > 2 else None; D = json.load(open("script.json")); os.makedirs("raw", exist_ok=True); R = {}
rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
wr = lambda f, x: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", f], input=x.astype(np.float32).tobytes(), check=True)
bare = lambda w: re.sub("[أإآٱ]", "ا", re.sub("[^\u0621-\u064a\u0671]", "", re.sub("[\u0640\u064b-\u0670]", "", w))).replace("ى", "ي").replace("ة", "ه")
def pauses(x, th=-42.):
    """the real silences, seconds"""
    v = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")[::240]) + 1e-9) < th; r, a = [], None
    for n, q in enumerate(list(v) + [False]):
        if q and a is None: a = n
        elif not q and a is not None: r += [(a / 100, n / 100)] * (n - a >= 18); a = None
    return r
def words(k, text, H, end):
    """the words of the script at the seconds of the words heard"""
    T = [w for w in text.split() if bare(w)]; H = [h for h in H if bare(h[0])]; W = []
    for tag, i, j, p, q in difflib.SequenceMatcher(None, [bare(w) for w in T], [bare(h[0]) for h in H], False).get_opcodes():
        if tag == "equal" or (tag == "replace" and j - i == q - p): W += [[w, h[1], h[2]] for w, h in zip(T[i:j], H[p:q])]
        elif j > i:   # another number of words: the time is shared by the letters
            a, b = (H[p][1], H[q - 1][2]) if q > p else (W[-1][2] if W else 0., H[p][1] if p < len(H) else end); n = np.cumsum([0] + [len(bare(w)) for w in T[i:j]]); W += [[w, a + (b - a) * n[m] / n[-1], a + (b - a) * n[m + 1] / n[-1]] for m, w in enumerate(T[i:j])]
        if tag != "equal": print("NOT HEARD" if tag == "delete" else "DOUBT    ", k, "|", " ".join(T[i:j]), "| heard:", " ".join(h[0] for h in H[p:q]))
    return [[w, round(max(0., a), 2), round(min(end, b), 2)] for w, a, b in W]
for s in D["steps"]:
    for q, f in (("n", "narration"), ("x", "explanation")):
        if not s.get(f): continue
        k = f"orus-{s['id']}-{q}"; os.path.exists(f"raw/{k}.wav") or shutil.copy(f"audio/{k}.wav", f"raw/{k}.wav"); x = rd(f"raw/{k}.wav"); W = words(k, s[f], HEARD[f"audio/{k}.wav"], len(x) / SR); PS = pauses(x)
        for a, b in PS:
            for i, w in enumerate(W):
                if w[1] < b - .04 and w[2] > b + .05 and i: w[1] = b; W[i - 1][2] = min(W[i - 1][2], a); break
        if CLOSE and s["id"].split("-")[0] == CLOSE:
            cuts = []; e = np.sqrt(np.convolve(x ** 2, np.ones(1200) / 1200, "same"))
            for w, d in (("اولا", .5), ("ثانيا", .9), ("ثالثا", .9), ("رابعا", .9), ("وتذكر", .9), ("ولتعرف", .9), ("بارك", 3.)):
                if w in ("رابعا", "وتذكر", "ولتعرف") and w not in [bare(v[0]) for v in W]: continue   # the last point begins with one or the other
                i = [j for j, v in enumerate(W) if bare(v[0]) == w][0]; a, b = max((p for p in PS if abs((p[0] + p[1]) / 2 - W[i][1]) < .9), key=lambda p: p[1] - p[0]); assert b - a >= .25, (w, a, b); c = int((a + b) / 2 * SR); W[i][1] = b; W[i - 1][2] = min(W[i - 1][2], a); cuts.append((c, d, i)); print("   breath before", w, "in the silence", a, b)
            m = min(((e[i:i + 4800].max(), i) for i in range(0, len(x) - 4800, 480)))[1]; room = x[m:m + 4800]; room = np.concatenate([room, room[::-1]]); out, p = [], 0
            for c, d, i in cuts:
                out += [x[p:c], np.resize(room, int(d * SR))]; p = c
                for w in W[i:]: w[1] = round(w[1] + d, 2); w[2] = round(w[2] + d, 2)
            x = np.concatenate(out + [x[p:]])
        x, b = burst.clean(x, SR); b and print("burst taken out", k, b); wr(f"audio/{k}.wav", x); R[k] = dict(dur=round(len(x) / SR, 3), words=W)
        back = [w[0] for v, w in zip(W, W[1:]) if w[1] < v[1]]; back and print("ORDER", k, back)
json.dump(R, open("align.json", "w"), ensure_ascii=False, indent=0); print(os.path.basename(os.getcwd()), len(R), "pieces", round(sum(v["dur"] for v in R.values()), 1), "s")
