"""draft_align.py <script.json> : align.json with ESTIMATED word times (speed measured on the voice of U5.L6), so that the stills of a lesson
can be made before there is a voice. In phase 2 delete it and make the real one with tools/align.py."""
import json, re, sys
BARE = re.compile("[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed]")
def words(text):
    t = .0; out = []
    for w in text.split():
        n = len(re.sub(r"[.،:؟؛«»]", "", BARE.sub("", w))); d = max(.18, .125 * n); out.append([w, round(t, 2), round(t + d, 2)]); t += d + (.5 if re.search(r"[.،:؟؛]$", w) else 0)
    return dict(dur=round(t, 2), words=out, draft=True)
if __name__ == "__main__":
    A = {}
    for s in json.load(open(sys.argv[1]))["steps"]:
        A[f"orus-{s['id']}-n"] = words(s["narration"])
        if s.get("explanation"): A[f"orus-{s['id']}-x"] = words(s["explanation"])
    json.dump(A, open("align.json", "w"), ensure_ascii=False, indent=0); print(len(A), "pieces,", round(sum(v["dur"] for v in A.values())), "seconds of voice (estimate)")
