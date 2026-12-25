import sys;L="/tmp/claude-0/s/436457008190/scratchpad/lessons/lessons";sys.path.insert(0,L+"/engine")
import cv2,numpy as np,organs as O,headpaint as P
from fontTools.ttLib import TTFont
for f in("cover","hafs"):c=TTFont(f"{L}/fonts/{f}.woff2").getBestCmap();print(f,[d in c for d in(0x661,0x667,0x31,0x37,0x663)])
F=np.float32
cov=cv2.imread([__import__("glob").glob(L+"/U1.L3*/cover.jpg")][0][0]);tg=np.median(cov[20:200,20:400].reshape(-1,3),0);print("cover bgr",tg)
for n,s,cy in(("rug",1.22,.68),("slab",1.1,.67),("arch",1.2,.68),("tawba",1.32,.6)):
    i=cv2.resize(cv2.imread(n+".png"),(1080,1920),interpolation=cv2.INTER_CUBIC).astype(F)
    m=F([[s,0,540-s*(535 if n in("slab","arch") else 540)],[0,s,cy*1920*(1-s)-(95 if n=='tawba' else 0)]])
    mg=((i[...,2]>i[...,1]+45)&(i[...,0]>i[...,1]+45)).astype(F) if n=="arch" else None
    i=cv2.warpAffine(i,m,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);bg=np.median(i[:300].reshape(-1,3),0);w=np.zeros((1920,1080),np.uint8);w[285:785]=(np.abs(i[285:785]-bg).max(2)>14)*255;w=cv2.dilate(w,np.ones((9,9)));i=cv2.inpaint(i.clip(0,255).astype(np.uint8),w,5,cv2.INPAINT_TELEA).astype(F) if n!='tawba' else i;i+=tg-bg;i=i.clip(0,255)
    if n!="arch":
        cv2.imwrite(f"s-{n}.png",i.astype(np.uint8));continue
    mg=cv2.dilate(mg,np.ones((5,5)));mg=cv2.GaussianBlur(cv2.warpAffine(mg,m,(1080,1920)),(0,0),1.1)[...,None];ys,xs=np.where(mg[...,0]>.5);print("opening",xs.min(),xs.max(),ys.min(),ys.max());cx,yb=(xs.min()+xs.max())/2,ys.max()
    # magenta spill out of the edge
    for nm,pose,k,foc,at,vo in(("rest","rest",.62,(985,470),(cx-28,yb-285),0),("tha","tha",.62,(985,470),(cx-28,yb-285),1),("zoom","tha",1.5,(835,440),(cx-120,yb-270),1)):
        o=np.ones((1920,1080,3),F)*(tg/255*.95).astype(F);p=dict(O.pose(pose));p["voice"]=vo
        if vo:p["folds"]=1.
        x=at[0]+(P.TOOTH[0]-foc[0])*k;y=at[1]+(P.TOOTH[1]-foc[1])*k;P.head(o,x,y,P.S0*k,p,.3,lit=dict(tongue=.12) if nm=="zoom" else {})
        if vo:
            for l,q in P.way(p):
                if q>.02:O.stream(o,l,x,y,P.S0*k,.3,grow=1.06,voice=1.,k=q,fold=P.FOLD,amp=.5,wide=1.)
        cv2.imwrite(f"s-{nm}.png",(i*(1-mg)+o.clip(0,1)*255*mg).astype(np.uint8))
b=cv2.imread(L+"/engine/img/l5boat.png",-1);cv2.imwrite("hull.png",b[134:711,49:1004]);cv2.imwrite("sail.png",b[356:664,1046:1652]);q=cv2.imread(L+"/engine/img/l5sail.png",-1);cv2.imwrite("cloth.png",q[359:581,345:1334])
e=cv2.imread(L+"/U0.L0-intro/emblem.webp",-1);ys,xs=np.where(e[...,3]>25);cv2.imwrite("emb.png",e[ys.min():ys.max()+1,xs.min():xs.max()+1])
