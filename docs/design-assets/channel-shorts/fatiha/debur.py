"""takes the burst of noise out of the end of every voice piece (tts.py does not do it: only tts_whole.py does)"""
import os,sys,subprocess,glob,numpy as np;sys.path.insert(0,os.environ["LES"]+"/tools");import burst
for f in sorted(glob.glob("audio/orus-*.wav")):
    x=np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f,"-ac","1","-ar","24000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32);y,b=burst.clean(x,24000)
    if b:subprocess.run(["ffmpeg","-y","-loglevel","error","-f","f32le","-ar","24000","-ac","1","-i","-",f],input=np.float32(y).tobytes(),check=True)
    r=burst.rows(y,24000);print(f,"out:",b,"| last 0.4 s, dB:",*[int(v) for v in r[-40::4,0]])
