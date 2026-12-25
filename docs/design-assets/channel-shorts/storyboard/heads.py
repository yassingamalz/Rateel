import sys;sys.path.insert(0,"/tmp/claude-0/s/436457008190/scratchpad/lessons/lessons/engine")
import cv2,numpy as np,organs as O,headpaint as P
F=np.float32
def shot(name,pose,k,foc,at,voice=0,lit={},t=.3):
    o=np.ones((1920,1080,3),F)*F([.125,.145,.02]);p=dict(O.pose(pose));p["voice"]=voice
    if voice:p["folds"]=1.
    # the painting is drawn on a tall canvas, focus (painting px) stands at `at`
    x=at[0]+(P.TOOTH[0]-foc[0])*k;y=at[1]+(P.TOOTH[1]-foc[1])*k;P.head(o,x,y,P.S0*k,p,t,lit=lit)
    if voice:
        for l,q in P.way(p):
            if q>.02:O.stream(o,l,x,y,P.S0*k,t,grow=1.06,voice=1.,k=q,fold=P.FOLD,amp=.5,wide=1.)
    cv2.imwrite(name+".jpg",np.uint8(o.clip(0,1)*255),[1,92])
T=(823,441)
shot("h-rest","rest",1.5,T,(400,1180));shot("h-tha","tha",1.5,T,(400,1180),0);shot("h-tha2","tha",2.6,T,(480,1150),1,dict(tongue=.25,teeth=.35));shot("h-full","tha",.95,(1000,560),(560,1250),1)
shot("h-meem","meem",2.6,(760,470),(480,1150));shot("h-waw","waw",2.6,(760,470),(480,1150))
