import sys,glob,collections,os
from PIL import Image
S=sys.argv[1]
mx=collections.defaultdict(lambda:{'phone':(0,0),'tablet':(0,0),'src':None,'screens':set()})
for f in glob.glob(S+'/log*.txt'):
    for line in open(f):
        p=line.strip().split('|')
        if len(p)<7: continue
        dev,sid,th,_,src,isz,dsz=p[:7]
        iw,ih=map(int,isz.split('x')); dw,dh=map(int,dsz.split('x'))
        r=mx[src]; r['src']=(iw,ih); r['screens'].add(sid)
        cw,chh=r[dev]
        r[dev]=(max(cw,dw),max(chh,dh))
rows=[]
tot_now=tot_fit=0
for src,r in mx.items():
    iw,ih=r['src']; tw,th=r['tablet']; pw,ph=r['phone']
    need=max(tw,pw)  # largest width needed on screen (device pixels)
    ratio=iw/need if need else 0
    now=iw*ih*4/1e6
    fitw=min(iw,max(need,1)); fit=fitw*(ih*fitw/iw)*4/1e6
    tot_now+=now; tot_fit+=fit
    rows.append((now-fit,src,iw,ih,pw,ph,tw,th,ratio,len(r['screens'])))
rows.sort(reverse=True)
print(f'{len(rows)} images painted; decoded now {tot_now:.0f} MB, at the largest on-screen size {tot_fit:.0f} MB')
print('saved_MB | file | source | phone max | tablet max | source/needed')
for d,src,iw,ih,pw,ph,tw,th,ratio,n in rows[:40]:
    print(f'{d:6.1f} | {src} | {iw}x{ih} | {pw}x{ph} | {tw}x{th} | {ratio:.1f}')
# assets never painted in the crawl
allimg=[f for f in glob.glob('/home/user/Rateel/app_flutter/assets/**/*.*',recursive=True) if f.endswith(('.webp','.png','.jpg'))]
painted={s for s in mx}
missing=[f.replace('/home/user/Rateel/app_flutter/','') for f in allimg if f.replace('/home/user/Rateel/app_flutter/','') not in painted]
print('not painted in the crawl:',len(missing))
