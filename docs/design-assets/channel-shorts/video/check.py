"""checks on the FINISHED files: size, length, loudness, picture jumps, mouth and voice together, what one hears"""
import subprocess,sys,numpy as np,json
from concurrent.futures import ThreadPoolExecutor
def one(n):
    f=f"out/short-{n}.mp4";o=[f, subprocess.run(f"ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames:format=duration,size -of csv=p=0 {f}".split(),stdout=subprocess.PIPE,text=True).stdout.replace("\n"," ")]
    e=subprocess.run(f"ffmpeg -nostdin -i {f} -vn -af ebur128=peak=true -f null -".split(),stderr=subprocess.PIPE,text=True).stderr[-700:]
    o+=[l.strip() for l in e.splitlines() if l.strip().startswith(("I:","Peak:"))]
    p=subprocess.run(f"ffmpeg -nostdin -loglevel error -i {f} -vf scale=108:192 -f rawvideo -pix_fmt gray -".split(),stdout=subprocess.PIPE).stdout;a=np.frombuffer(p,np.uint8).reshape(-1,192,108).astype(float)
    d=np.abs(np.diff(a,axis=0)).mean((1,2));o.append("biggest frame changes "+str([(round((i+1)/30,2),round(d[i],2)) for i in np.argsort(-d)[:5]])+" median %.2f, still frames %d"%(np.median(d),(d<.01).sum()))
    x=np.frombuffer(subprocess.run(f"ffmpeg -nostdin -loglevel error -i {f} -vn -ac 1 -ar 16000 -f f32le -".split(),stdout=subprocess.PIPE).stdout,np.float32);q=np.array([np.sqrt((x[i:i+320]**2).mean()) for i in range(0,len(x)-320,320)])>.035
    r=[];s=None
    for i,k in enumerate(np.r_[q,False]):
        if k and s is None:s=i
        if not k and s is not None:
            if r and s-r[-1][1]<12:r[-1][1]=i
            else:r.append([s,i])
            s=None
    o.append("speech "+str([(round(a*.02,2),round(b*.02,2)) for a,b in r]));return "\n  ".join(o)
with ThreadPoolExecutor(3) as e:print(*e.map(one,sys.argv[1:]),sep="\n")
