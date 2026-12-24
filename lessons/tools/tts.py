"""Voice of a lesson: tts.py <script.json> [--flash | --model=NAME]. Skips the files that are there, so it can be started again.
One model for the whole lesson (pro: 50 requests a day for the whole key, shared by all the sessions); it stops at the daily limit
and never changes model by itself, because the timbre could change. --flash or --model (gemini-3.8-flash-tts has its own daily limit) = another model, only if the coordinator says so."""
import json, os, sys, base64, subprocess, urllib.request, urllib.error, time
d=json.load(open(sys.argv[1]))
key=os.environ['GEMINI_API_KEY']
def tts(text,out):
    body={"contents":[{"parts":[{"text":"اقرأ بصوت معلم هادئ ودافئ، بوضوح وبسرعة متوسطة: "+text}]}],
          "generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Orus"}}}}}
    model="gemini-2.5-flash-preview-tts" if "--flash" in sys.argv else "gemini-2.5-pro-preview-tts"
    model=next((a[8:] for a in sys.argv if a.startswith("--model=")),model)
    for _ in range(3):
        req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":key})
        try:
            r=json.load(urllib.request.urlopen(req,timeout=180))
            pcm=base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            if pcm[:4]==b"RIFF": pcm=pcm[pcm.find(b"data")+8:]   # the 3.8 models answer with a whole wav file
            open(out+".pcm","wb").write(pcm)
            subprocess.run(["ffmpeg","-y","-loglevel","error","-f","s16le","-ar","24000","-ac","1","-i",out+".pcm","-af","silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse",out],check=True)
            os.remove(out+".pcm"); return model
        except urllib.error.HTTPError as e:
            m=e.read().decode("utf8","ignore")
            if e.code==429 and ("per_day" in m.lower() or "perday" in m.lower()): sys.exit("DAILY LIMIT of "+model+" reached: stop, tell the coordinator")
            print("fail",model,out,e.code,m[:200]); time.sleep(30)
        except Exception as e:
            print("fail",model,out,str(e)[:200]); time.sleep(5)
for s in d['steps']:
    items=[('n',s['narration'])]+([('x',s['explanation'])] if s['type']=='quiz' else [])
    for k,t in items:
        out=f"orus-{s['id']}-{k}.wav"
        if os.path.exists(out): continue
        print(out,tts(t,out),flush=True)
