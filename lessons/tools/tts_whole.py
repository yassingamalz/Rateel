"""Voice of a whole lesson in ONE request (Google counts the requests, not their length; and the timbre stays the same all along).
  tts_whole.py <script.json> [--parts=1] [--from=file.wav]
Run it in the lesson's folder with the python of ~/lessons-venv. It asks for all the pieces with pauses between them, hears them again, cuts them where the text says,
and writes audio/orus-<step>-n.wav (and -x.wav) and align.json (already with the true start of the words). Every piece is compared with its text: read the lines marked LOOK.
--parts=2 or 3 for a lesson over about 3 minutes of voice. --from = cut again a file already made (no request). The whole files stay in whole/ (not in git).
Voice (owner, 2026-12-25, for the whole channel): Orus, gemini-3.8-flash-tts, the style in its OWN field (STYLE, always word for word the same). In the text only the words to say:
an instruction written there is read aloud. The whole take is cleaned once (CLEAN) and then cut. --model=gemini-2.5-... = the old call, only to compare."""
import base64, difflib, json, os, re, subprocess, sys, urllib.error, urllib.request, numpy as np
o = {a[2:].split("=")[0]: a.split("=", 1)[1] for a in sys.argv[2:] if "=" in a}; D = json.load(open(sys.argv[1])); MODEL = o.get("model", "gemini-3.8-flash-tts"); SR = 24000
STYLE = "calm, warm teacher of the Quran; clear, reverent, medium-slow pace"; CLEAN = "afftdn=nr=8:nf=-45,loudnorm=I=-17:TP=-1.5"
def post(url, body):
    try: return json.load(urllib.request.urlopen(urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/" + url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]}), timeout=600))
    except urllib.error.HTTPError as e: sys.exit(f"{MODEL} {e.code}: {e.read().decode('utf8', 'ignore')[:1600]}")   # 429: the message says which limit it is
def pcm_of(b): return b[b.find(b"data") + 8:] if b[:4] == b"RIFF" else b
def speak(texts, model=MODEL):
    """pcm 24 kHz mono of the texts, one after the other with a pause between them: the voice of the channel"""
    r = post("interactions", {"model": model, "input": [{"type": "user_input", "content": [{"type": "text", "text": "\n<long pause>\n".join(texts), "annotations": [{"type": "speech_metadata", "style": STYLE}]}]}],
                              "response_format": {"type": "audio"}, "generation_config": {"speech_config": [{"voice": "Orus"}]}})
    d = [c["data"] for s in r.get("steps", []) for c in s.get("content") or [] if c.get("data")]
    if not d: sys.exit(f"no sound: {json.dumps(r)[:800]}")
    return b"".join(pcm_of(base64.b64decode(x)) for x in d)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import burst
bare = lambda w: re.sub("[أإآٱ]", "ا", re.sub("[^\u0621-\u064a\u0671]", "", re.sub("[\u0640\u064b-\u0670]", "", w))).replace("ى", "ي").replace("ة", "ه")
P = [(f"orus-{s['id']}-{k}", s[f]) for s in D["steps"] for k, f in (("n", "narration"), ("x", "explanation")) if s.get(f)]
def ask(ps, out):
    if not MODEL.startswith("gemini-2.5"): pcm = speak([p[1] for p in ps]); print(out, round(len(pcm) / 2 / SR, 1), "s"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", out], input=pcm, check=True); return
    t = "اقرأ بصوت معلم هادئ ودافئ، بوضوح وبسرعة متوسطة، واسكت ثانيتين كاملتين بين كل فقرة والتي بعدها:\n\n" + "\n\n".join(p[1] for p in ps)
    b = {"contents": [{"parts": [{"text": t}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Orus"}}}}}
    r = post(f"models/{MODEL}:generateContent", b)
    c = r["candidates"][0]
    if "content" not in c: sys.exit(f"no sound: {c.get('finishReason')} {c.get('finishMessage', '')}")
    pcm = base64.b64decode(c["content"]["parts"][0]["inlineData"]["data"]); pcm = pcm[pcm.find(b"data") + 8:] if pcm[:4] == b"RIFF" else pcm
    print(out, c.get("finishReason"), round(len(pcm) / 2 / SR, 1), "s"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", out], input=pcm, check=True)
def clean(f):
    """the whole take cleaned once, so that every piece keeps the same level"""
    g = f[:-4] + ".clean.wav"; subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", f, "-af", CLEAN, "-ar", str(SR), "-ac", "1", g], check=True); return g
def cut(ps, f, R, m):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    s, _ = m.transcribe(a, language="ar", word_timestamps=True, condition_on_previous_text=False); H = [(w.word.strip(), float(w.start), float(w.end)) for x in s for w in x.words if bare(w.word)]
    T = [(i, bare(w)) for i, p in enumerate(ps) for w in p[1].split() if bare(w)]; hb = [bare(h[0]) for h in H]
    # which piece does every heard word belong to
    own = [None] * len(H)
    for tag, i0, i1, j0, j1 in difflib.SequenceMatcher(None, [w for _, w in T], hb, False).get_opcodes():
        for j in range(j0, j1): own[j] = T[min(i0 + (j - j0), max(i0, i1 - 1), len(T) - 1)][0]
    db = np.sqrt(np.convolve(a ** 2, np.ones(480) / 480, "same"))[::160]; q = db > .035 * np.percentile(db, 95); run = np.zeros(len(q) + 1)   # 10 ms steps: is there sound?
    n = 0; Z = []
    for i, v in enumerate(q): n = 0 if v else n + 1; Z.append(n)
    B = [0.]
    for i in range(1, len(ps)):   # the longest silence between the last word of a piece and the first of the next
        l = [j for j, v in enumerate(own) if v is not None and v < i]; r = [j for j, v in enumerate(own) if v is not None and v >= i]
        if not l or not r: sys.exit(f"piece {ps[i][0]} not found in the voice: listen to {f}")
        x0, x1 = int(max(0, H[l[-1]][1] * 100)), int(min(len(q) - 1, H[r[0]][2] * 100 + 40)); e = x0 + int(np.argmax([z if j - z > B[-1] * 100 else 0 for j, z in enumerate(Z[x0:x1 + 1], x0)]))   # never the pause already used for the piece before (a piece of one word)
        B.append((e - Z[e] / 2) / 100)
    B.append(len(a) / 16000)
    for i, (k, text) in enumerate(ps):
        c, d = int(B[i] * 100), int(B[i + 1] * 100); on = np.where(q[c:d])[0]
        if not len(on): sys.exit("empty piece " + k)
        s0, s1 = max(B[i], (c + on[0]) / 100 - .05), min(B[i + 1], (c + on[-1]) / 100 + .12); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{s0:.3f}", "-to", f"{s1:.3f}", "-i", f, f"audio/{k}.wav"], check=True); W = []
        y, b = burst.clean(np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"audio/{k}.wav", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32), SR)
        if b: print("burst taken out", k, b); s1 = s0 + len(y) / SR; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", f"audio/{k}.wav"], input=y.tobytes(), check=True)
        own_ok = lambda j, i: own[j] is None or own[j] == i   # a word of the piece before or after is not of this one
        for j, (w, x, y) in enumerate(H):
            if own_ok(j, i) and s0 - .3 < (x + y) / 2 < s1 + .3:
                g = int(max(x, s0) * 100)
                while g < min(len(q) - 1, int(y * 100) - 12) and not q[g:g + 6].any(): g += 1   # a start that falls in a silence goes to where the sound begins
                W.append((w, round(max(0, g / 100 - s0), 2), round(min(y, s1) - s0, 2)))
        R[k] = dict(dur=round(s1 - s0, 3), words=W); z = difflib.SequenceMatcher(None, [bare(w) for w in text.split() if bare(w)], [bare(w[0]) for w in W], False).ratio()
        print("LOOK" if z < .8 else "ok  ", k, f"{s1 - s0:.1f} s", f"same as the text {z:.0%}", "" if z > .95 else "| heard: " + " ".join(w[0] for w in W))
if __name__ == "__main__":
    from faster_whisper import WhisperModel
    os.makedirs("audio", exist_ok=True); os.makedirs("whole", exist_ok=True); n = int(o.get("parts", 1)); L = np.cumsum([0] + [len(p[1]) for p in P]); G = [[p for p, x in zip(P, L) if min(n - 1, int(x / L[-1] * n)) == g] for g in range(n)]; F = o["from"].split(",") if "from" in o else [f"whole/{MODEL}-{g}.wav" for g in range(n)]
    for g, f in zip(G, F): "from" in o or os.path.exists(f) or ask(g, f)
    m = WhisperModel("large-v3-turbo", compute_type="int8", cpu_threads=3); R = json.load(open("align.json")) if os.path.exists("align.json") else {}
    for g, f in zip(G, F): cut(g, clean(f), R, m)
    json.dump(R, open("align.json", "w"), ensure_ascii=False, indent=0)
