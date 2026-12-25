"""al-Husary: level, spectrogram and words of every file (python cuts.py <folder for the pictures>)"""
import subprocess,sys,numpy as np,cv2
from faster_whisper import WhisperModel
rd=lambda f: np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
m=WhisperModel("large-v3-turbo",compute_type="int8",cpu_threads=4)
for f in ("audhubillah","001001","001002","016098"):
    x=rd(f"audio/husary-{f}.mp3"); b=len(x)/16000; e=20*np.log10(np.sqrt(np.convolve(x**2,np.ones(800)/800,"same")[::1600])+1e-6); print(f,round(b,2)," ".join(f"{i*.1:.1f}:{v:.0f}" for i,v in enumerate(e)))
    print([(w.word,round(float(w.start),2),round(float(w.end),2)) for s in m.transcribe(x,language="ar",beam_size=5,word_timestamps=True)[0] for w in s.words])
    n=512; w=np.hanning(n); s=np.array([np.abs(np.fft.rfft(x[i:i+n]*w))for i in range(0,len(x)-n,80)]).T[:180][::-1]; im=np.uint8(np.clip((20*np.log10(s+1e-4)+40)/75,0,1)*255); im=cv2.applyColorMap(cv2.resize(im,(1900,360)),cv2.COLORMAP_INFERNO)
    for k in range(int(b*10)+1): X=int(k*.1/b*1900); cv2.line(im,(X,0),(X,14 if k%5 else 40),(255,255,255),1); k%5==0 and cv2.putText(im,f"{k*.1:.1f}",(X+3,38),0,.5,(255,255,255),1)
    cv2.imwrite(f"{sys.argv[1]}/sp{f}.png",im)
