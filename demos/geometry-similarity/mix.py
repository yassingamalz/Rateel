"""voice + quiet places + small sounds of what is seen -> film/mix.wav (279 s, starts 2 s before the voice)"""
import numpy as np,subprocess
SR=48000;N=279*SR
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
V=np.zeros(N,np.float32);v=rd('film/voice.wav');V[2*SR:2*SR+len(v)]=v[:N-2*SR]
B=np.zeros(N,np.float32)
def bed(f,a,b,lev):
    x=rd('film/snd/%s.wav'%f);x=x*10**((lev-db(x))/20);i0,i1=int((a+2)*SR),min(N,int((b+2)*SR));n=i1-i0;y=np.tile(x,n//len(x)+1)[:n].copy();r=min(int(1.2*SR),n//3);w=np.linspace(0,1,r);y[:r]*=w;y[-r:]*=w[::-1];B[i0:i1]+=y
bed('wind',-2,36.4,-49);bed('birds',-2,36.4,-49);bed('night',35.4,229,-52);bed('wind',227.8,238.6,-51);bed('birds',227.8,238.6,-52);bed('night',237.4,273.6,-52);bed('wind',272.4,277,-47);bed('birds',272.4,277,-46)
def fx(f,t,lev,dur=None):
    x=rd('film/snd/%s.wav'%f);x=x[:int(dur*SR)] if dur else x;x=x.copy();r=min(len(x)//4,4800);x[-r:]*=np.linspace(1,0,r);p=np.abs(x).max();x*=10**(lev/20)/p;i=int((t+2)*SR);e=min(N,i+len(x));B[i:e]+=x[:e-i]
for f,t,l in [('wings',-1.7,-20),('swish',3.1,-30),('swish',.8,-32),('swish',11.3,-32),('leaves',27.75,-33),('air',28.2,-30),('swish',31.3,-30),('air',35.2,-30),('swish',48.5,-33),('swish',51.5,-33),('swish',56.8,-33),('air',58.9,-33),('swish',69.2,-31),('page',111.25,-22),('page',111.5,-25),('swish',111.7,-29),('leaves',112.0,-27),('swish',122.6,-35),('swish',131.1,-35),('swish',137.5,-35),('swish',141.6,-35),('air',185.3,-29),('chime',187.05,-33),('air',193.4,-32),('wings',228.1,-32),('swish',230.0,-40),('chime',233.4,-27),('swish',251.3,-31),('swish',259.6,-31),('swish',266.7,-31),('swish',269.0,-32),('air',272.2,-28),('wings',273.3,-25),('bird',274.0,-26)]:fx(f,t,l)
M=V+B;pk=np.abs(M).max();M*=min(1,10**(-1.5/20)/pk)
# how far the background is under the voice, wherever he speaks
h=SR//2;d=[];n=N//h;ev=[db(V[i*h:(i+1)*h]) for i in range(n)];eb=[db(B[i*h:(i+1)*h]) for i in range(n)]
g=[(a-b,i/2-2) for i,(a,b) in enumerate(zip(ev,eb)) if a>-26];print('voice over background: min %.1f at %.1f, median %.1f dB'%(*min(g),np.median([x for x,_ in g])),'| under 20:',[(round(x,1),t) for x,t in g if x<20][:12])
M.astype(np.float32).tofile('film/mix.f32');subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','film/mix.f32','film/mix.wav'])
