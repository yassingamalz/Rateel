"""voice_pro.py <0|1>: one half of the voice with the pro model into whole/, same words as tts_whole.py --parts=2, but it prints the whole reason of a refusal. Then tts_whole.py cuts the files without asking again."""
import json,os,sys,base64,subprocess,urllib.request,urllib.error,numpy as np
g=int(sys.argv[1]); n=2
D=json.load(open('script.json')); P=[(f"orus-{s['id']}-{k}",s[f]) for s in D["steps"] for k,f in (("n","narration"),("x","explanation")) if s.get(f)]
L=np.cumsum([0]+[len(p[1]) for p in P]); G=[p for p,x in zip(P,L) if min(n-1,int(x/L[-1]*n))==g]
t="اقرأ بصوت معلم هادئ ودافئ، بوضوح وبسرعة متوسطة، واسكت ثانيتين كاملتين بين كل فقرة والتي بعدها:\n\n"+"\n\n".join(p[1] for p in G)
b={"contents":[{"parts":[{"text":t}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Orus"}}}}}
M="gemini-2.5-pro-preview-tts"
try: r=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{M}:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":os.environ["GEMINI_API_KEY"]}),timeout=560))
except urllib.error.HTTPError as e: sys.exit(f"{e.code} {e.read().decode()[380:2200]}")
c=r["candidates"][0]; print(c.get("finishReason"),r.get("usageMetadata"))
if "content" not in c: sys.exit("empty")
pcm=base64.b64decode(c["content"]["parts"][0]["inlineData"]["data"]); os.makedirs("whole",exist_ok=True)
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","s16le","-ar","24000","-ac","1","-i","-",f"whole/{M}-{g}.wav"],input=pcm,check=True); print(len(pcm)/48000,"s")
