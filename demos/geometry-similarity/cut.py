"""Montage of the teacher's own voice: ranges of the source (s) -> film/voice.wav + film/map.json (source time -> film time)"""
import numpy as np, subprocess, json
SR=48000
R=[ # start, end, pause after, what
(106.6,120.05,.5,'title'),(125.5,144.9,.5,'c1'),(147.3,165.25,.3,'c1'),(167.8,182.1,.5,'c2'),(184.3,198.1,.35,'c2'),(198.4,204.3,.2,'sym'),
(206.2,223.95,.6,'sym'),(233.1,235.0,.4,'ex'),(236.3,237.8,.5,'ex'),(254.1,255.3,.6,'ex'),(308.4,327.9,.6,'ex'),(333.1,337.0,.25,'ex'),(338.35,343.15,.5,'ex'),
(370.45,376.95,.05,'ex'),(377.45,381.25,.4,'rat'),(387.3,396.1,.3,'rat'),(397.9,421.2,.6,'rat'),(452.7,461.1,.3,'num'),(471.0,478.95,.4,'num'),(480.2,486.0,.3,'num'),(488.6,491.9,.4,'num'),(496.9,501.5,.4,'num'),(502.1,505.0,.4,'num'),(507.9,514.6,.5,'num'),(514.9,525.2,.7,'num'),
(538.0,572.95,.5,'ang'),(573.3,575.6,.15,'end'),(319.4,327.9,.8,'end'),
(647.5,660.3,.6,'k'),(685.0,688.0,.2,'per'),(689.8,693.5,.5,'per'),(694.3,697.7,.4,'per'),(699.3,707.7,.5,'per'),(717.0,723.2,.8,'per')]
x=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i','src/audio.m4a','-t','740','-ac','1','-ar',str(SR),'-af','highpass=f=75,afftdn=nr=10:nf=-45','-f','f32le','-'],capture_output=True).stdout,np.float32)
h=SR//100; n=len(x)//h; e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-6)
es=np.convolve(e,np.ones(3)/3,'same')
def snap(t,w=.32):   # the quietest instant near a cut
    a,b=int((t-w)*100),int((t+w)*100); c=np.maximum(es[a:b],-46)+22*np.abs(np.arange(a,b)/100-t); return (a+int(np.argmin(c)))/100
MAX=.42; out=[]; M=[]; T=.6; out.append(np.zeros(int(T*SR),np.float32)); thr=-44
for a,b,p,w in R:
    a,b=snap(a),snap(b); i0,i1=int(a*100),int(b*100); q=es[i0:i1]<thr; k=0; seg=[]; s=i0
    while k<len(q):              # long silences inside a range become MAX seconds
        if q[k]:
            j=k
            while j<len(q) and q[j]:j+=1
            if (j-k)/100>MAX+.08: seg.append((s,i0+k+int(MAX*50)));s=i0+j-int(MAX*50)
            k=j
        else:k+=1
    seg.append((s,i1))
    for s0,s1 in seg:
        y=x[s0*h:s1*h].copy(); f=min(480,len(y)//2); r=np.linspace(0,1,f,dtype=np.float32); y[:f]*=r; y[-f:]*=r[::-1]
        M.append([s0/100,s1/100,round(T,3),w]); out.append(y); T+=len(y)/SR
    z=np.zeros(int(p*SR),np.float32); out.append(z); T+=len(z)/SR
y=np.concatenate(out); y.tofile('film/v.f32'); json.dump(M,open('film/map.json','w'))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','film/v.f32','-af','loudnorm=I=-17:TP=-1.5:LRA=8','-ar',str(SR),'film/voice.wav'])
print('film',round(T,1),'noise floor',np.percentile(e[10600:58000],5),'speech',np.percentile(e[10600:58000],80))
W=[]
d=json.load(open('src/meta.ar-orig.json3'))
for ev in d['events']:
    for s in ev.get('segs') or []:
        t=(ev['tStartMs']+s.get('tOffsetMs',0))/1000; v=s['utf8'].strip()
        if v:
            for a,b,f,w in M:
                if a-.1<=t<b: W.append([round(f+max(0,t-a),2),round(t,1),v,w])
W.sort(); json.dump(W,open('film/words.json','w'),ensure_ascii=False)
last=None
for w in W:
    if w[3]!=last: print('\n##',w[3],end=' '); last=w[3]
    print('%.1f %s'%(w[0],w[2]),end=' | ')

M2=[(k,round(t,2),round(q,2)) for a,b,f,w in M for k,t,q in(('IN',f+.02,a),('OUT',f+b-a-.02,b)) if 20*np.log10(np.sqrt((y[int((t-.015)*SR):int((t+.015)*SR)]**2).mean())+1e-6)>-36]
print('\nEDGES IN SOUND',M2)
