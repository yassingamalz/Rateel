"""every word before a stop (comma, full stop, end): did the voice stop on the letter, or say its vowel?"""
import json,re,sys,subprocess,numpy as np
from faster_whisper import WhisperModel
from faster_whisper.tokenizer import Tokenizer
R=""; k,n=int(sys.argv[1]),int(sys.argv[2])   # run it in the folder of the lesson: stops.py <i> <n>
rd=lambda f: np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
cl=lambda w: re.sub("[\u0640\u064b-\u0670]","",w)
m=WhisperModel("large-v3-turbo",compute_type="int8",cpu_threads=2); D=json.load(open(R+"script.json")); J=[(s["id"]+"-"+q,s[f]) for s in D["steps"] for q,f in(("n","narration"),("x","explanation")) if s.get(f)]
tk=Tokenizer(m.hf_tokenizer,m.model.is_multilingual,task="transcribe",language="ar")
for name,text in J[k::n]:
    x=rd(R+f"audio/orus-{name}.wav")[:480000]; fe=m.feature_extractor(x)[:, :3000]; enc=m.encode(np.pad(fe,((0,0),(0,3000-fe.shape[1])))); W=text.split(); C=[cl(w) for w in W]
    def sc(c): t=tk.encode(" "+" ".join(c)); return float(np.log(np.array(m.model.align(enc,tk.sot_sequence,[t],3000)[0].text_token_probs)+1e-9).sum())
    b=sc(C)
    for i,w in enumerate(W):
        if not re.search("[،.:؟]$",w): continue
        g=re.sub("[،.:؟]$","",w); st=cl(g); p=w[-1]
        if st[-1] in "اىويء": continue
        base=st[:-1]+"ه" if st[-1]=="ة" else st
        o={v:round(sc(C[:i]+[(st[:-1]+"ت" if st[-1]=="ة" else st)+v+p]+C[i+1:])-b,1) for v in("و","ي","ا","ين")}
        q=max(o,key=o.get)
        print("LOOK" if o[q]>-4 else "ok",name,g,q,o[q],flush=True)
