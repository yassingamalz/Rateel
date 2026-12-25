import numpy as np,subprocess,sys;sys.argv=["x"];import os
os.environ.setdefault("SRC","");os.environ.setdefault("LES","/tmp/claude-0/s/436457008190/scratchpad/lessons/lessons");import shorts as Z
F=np.float32;N=int(17.0*48000);v=np.zeros(N,F);ac=lambda x:np.sqrt(np.mean(x[np.abs(x)>.02]**2))
for t,f,a,b in Z.VO[2]:
    x=Z.rd("audio/"+f,a,b);x*=.125/ac(x);e=np.sqrt(np.convolve(x**2,np.ones(1440)/1440,"same"));g=(e>.0035).astype(F);g=np.convolve(np.maximum.reduce([np.roll(g,k) for k in range(-7200,7201,480)]),np.ones(2400)/2400,"same");x=x*F(np.clip(g,0,1));x[:960]*=np.linspace(0,1,960);x[-4800:]*=np.linspace(1,0,4800);i=int(t*48000);x=x[:N-i];v[i:i+len(x)]+=x
v*=min(1.6,.84/np.abs(v).max());subprocess.run("ffmpeg -nostdin -y -loglevel error -f f32le -ar 48000 -ac 1 -i - audio-clean.wav".split(),input=v.tobytes(),check=True)
