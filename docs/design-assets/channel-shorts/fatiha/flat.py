import sys;sys.path.insert(0,sys.argv[1]);import burst,subprocess,numpy as np
rd=lambda f:np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f,"-vn","-ac","1","-ar","24000","-f","f32le","-"],capture_output=True).stdout,np.float32)
for f in sys.argv[2:]:
    r=burst.rows(rd(f),24000);top=np.percentile(r[:,0],95);o=[];a=None
    on=(r[:,0]>top-32)&(r[:,1]>.12)
    for i,q in enumerate(list(on)+[False]):
        if q and a is None:a=i
        elif not q and a is not None:
            if i-a>=3:o.append(f"{a/100:.2f}-{i/100:.2f} lev {r[a:i,0].max()-top:.0f} flat {r[a:i,1].mean():.2f} lo/hi {r[a:i,2].mean():.0f}")
            a=None
    print(f,"voice %.0f"%top,*o,sep="\n   ")
