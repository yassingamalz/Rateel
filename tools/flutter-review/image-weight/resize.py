import sys,glob,collections,os,io,json
from PIL import Image
S,APP=sys.argv[1],'/home/user/Rateel/app_flutter/'
need=collections.defaultdict(float)
for f in glob.glob(S+'/log*.txt'):
    for line in open(f):
        p=line.strip().split('|')
        if len(p)<7: continue
        src,isz,dsz=p[4],p[5],p[6]
        iw,ih=map(int,isz.split('x')); dw,dh=map(int,dsz.split('x'))
        if iw and ih: need[src]=max(need[src],dw/iw,dh/ih)
report=[]; before=after=0; db=da=0
for src,s in sorted(need.items()):
    path=APP+src
    if not os.path.exists(path) or not src.endswith('.webp'): continue
    im=Image.open(path); iw,ih=im.size
    target=min(1.0,1.5*s)
    nw=max(128,round(iw*target))
    if nw>=iw*0.8: continue   # less than 20 % smaller: leave it
    nh=round(ih*nw/iw)
    raw=open(path,'rb').read(); lossless=b'VP8L' in raw[:64]
    out=im.convert('RGBA' if im.mode in ('RGBA','LA','P') else 'RGB').resize((nw,nh),Image.LANCZOS)
    buf=io.BytesIO()
    out.save(buf,'WEBP',lossless=lossless,quality=92 if not lossless else 100,method=6)
    before+=iw*ih*4; after+=nw*nh*4; db+=len(raw); da+=buf.tell()
    open(path,'wb').write(buf.getvalue())
    report.append((src,f'{iw}x{ih}',f'{nw}x{nh}',round(s,3)))
json.dump(report,open(S+'/resized.json','w'),indent=1)
print(len(report),'files resized; decoded',round(before/1e6),'MB ->',round(after/1e6),'MB; on disk',round(db/1e3),'KB ->',round(da/1e3),'KB')
