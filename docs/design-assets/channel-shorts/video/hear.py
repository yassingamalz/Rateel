import base64,json,os,sys,requests
from concurrent.futures import ThreadPoolExecutor
def f(p):
    m="audio/mp3" if p.endswith("mp3") else "audio/wav"
    for mod in ("gemini-3.8-flash","gemini-2.5-flash"):
        r=requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{mod}:generateContent",headers={"x-goog-api-key":os.environ["GEMINI_API_KEY"].strip()},timeout=90,json={"contents":[{"parts":[{"text":"Transcribe exactly the Arabic that is said, with full vowel signs, and give start and end second of each word. Report also any repeated, missing or strange sound."},{"inline_data":{"mime_type":m,"data":base64.b64encode(open(p,"rb").read()).decode()}}]}]})
        if r.ok: return p,mod,r.json()["candidates"][0]["content"]["parts"][0]["text"][:700]
    return p,r.status_code,r.text[:200]
with ThreadPoolExecutor(5) as e:
    for x in e.map(f,sys.argv[1:]):print(*x,"\n",sep=" | ")
