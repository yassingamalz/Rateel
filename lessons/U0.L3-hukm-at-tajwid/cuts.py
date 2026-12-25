import subprocess,sys,numpy as np,cv2
rd=lambda f,a,b: np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-ss",str(a),"-to",str(b),"-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
for f,a,b in (("002049",8.6,14.2),("002054",27.8,32.8)):
    x=rd(f"audio/husary-{f}.mp3",a,b); e=20*np.log10(np.sqrt(np.convolve(x**2,np.ones(800)/800,"same")[::800])+1e-6); print(f," ".join(f"{a+i*.05:.2f}:{v:.0f}" for i,v in enumerate(e)))
    n=512; w=np.hanning(n); s=np.array([np.abs(np.fft.rfft(x[i:i+n]*w))for i in range(0,len(x)-n,80)]).T[:220][::-1]; s=20*np.log10(s+1e-4); im=np.uint8(np.clip((s+40)/75,0,1)*255); im=cv2.applyColorMap(cv2.resize(im,(1900,440)),cv2.COLORMAP_INFERNO)
    for k in range(int((b-a)*10)+1): X=int(k*.1/(b-a)*1900); cv2.line(im,(X,0),(X,14 if k%5 else 40),(255,255,255),1); k%5==0 and cv2.putText(im,f"{a+k*.1:.1f}",(X+3,38),0,.5,(255,255,255),1)
    cv2.imwrite(f"/tmp/claude-0/s/742482672483/scratchpad/sp{f}.png",im)
