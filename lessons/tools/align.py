import sys,glob,json,subprocess,numpy as np,os
from faster_whisper import WhisperModel
m=WhisperModel('large-v3-turbo',compute_type='int8',cpu_threads=3)
D=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'U5.L6.json')); T={f"orus-{s['id']}-n":s['narration'] for s in D['steps']}; T.update({f"orus-{s['id']}-x":s['explanation'] for s in D['steps'] if 'explanation' in s})
R=json.load(open('align.json')) if os.path.exists('align.json') else {}
for f in sorted(glob.glob('*.wav')+glob.glob('audio/orus*.wav')):
    k=os.path.basename(f)[:-4]
    if k in R: continue
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s,_=m.transcribe(a,language='ar',word_timestamps=True,initial_prompt=T.get(k,'')[:200])
    R[k]=dict(dur=len(a)/16000,words=[(w.word.strip(),round(float(w.start),2),round(float(w.end),2)) for x in s for w in x.words])
    json.dump(R,open('align.json','w'),ensure_ascii=False,indent=0); print(k,R[k]['dur'],' '.join(f"{w}@{a}" for w,a,b in R[k]['words']),flush=True)
