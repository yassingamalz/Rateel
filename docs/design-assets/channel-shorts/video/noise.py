import subprocess,numpy as np,glob
def rd(f):return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-i",f,"-ac","1","-ar","48000","-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32)
def spec(x):
    w=np.hanning(1024);return np.array([np.abs(np.fft.rfft(x[i:i+1024]*w))**2 for i in range(0,len(x)-1024,480)])
fr=np.fft.rfftfreq(1024,1/48000)
db=lambda q:10*np.log10(q+1e-12)
for f in ["out/2.wav","audio-clean.wav"]:
    x=rd(f);P=spec(x);e=db(P.sum(1)/1024);hi=db(P[:,(fr>4000)].sum(1)/1024);act=e>e.max()-25
    gap=~act
    print(f"{f:26s} voice {np.median(e[act]):6.1f} | in the gaps: all {np.median(e[gap]) if gap.any() else 0:6.1f}, >4k {np.median(hi[gap]) if gap.any() else 0:6.1f}, loudest gap >4k {np.percentile(hi[gap],98) if gap.any() else 0:6.1f}")
