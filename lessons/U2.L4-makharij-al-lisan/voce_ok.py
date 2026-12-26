"""Gemini hears every piece alone and writes what it hears with all the vowels; then it is told the text and says where the voice is wrong. voce_ok.py [part of a name ...]"""
import base64, json, os, sys, urllib.request; from concurrent.futures import ThreadPoolExecutor as T
D = json.load(open("script.json")); J = [(f"{s['id']}-{q}", s[f]) for s in D["steps"] for q, f in (("n", "narration"), ("x", "explanation")) if s.get(f)]; A = sys.argv[1:]; J = [j for j in J if not A or any(a in j[0] for a in A)]
def hear(j):
    w = base64.b64encode(open(f"audio/orus-{j[0]}.wav", "rb").read()).decode(); q = "This is an Arabic recording by a Tajweed teacher. Final words before a stop are meant to be with sukun. The text he should say is:\n" + j[1] + "\nListen strictly, word by word. List ONLY words where the recording clearly differs from the text: wrong consonant, wrong or missing vowel, vowel wrongly added at a stop, word skipped or repeated, noise or strange pause (give the second). If there is none write OK. One line each, no comments."
    b = dict(contents=[dict(parts=[dict(inlineData=dict(mimeType="audio/wav", data=w)), dict(text=q)])]); r = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent", json.dumps(b).encode(), {"Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    try: return "".join(p.get("text", "") for p in json.load(urllib.request.urlopen(r, timeout=150))["candidates"][0]["content"]["parts"])
    except Exception as e: return repr(e)[:80]
with T(8) as p: [print(j[0], "->", r.strip()) for j, r in zip(J, p.map(hear, J))]
