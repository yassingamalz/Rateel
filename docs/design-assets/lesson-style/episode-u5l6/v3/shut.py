"""Shell closing on its hinge: upper valve turns over (foreshortened), its outside appears, the light narrows to a line. p 0..1"""
import cv2, numpy as np, sys
F=np.float32
def key(p):
    im=cv2.imread(p).astype(F)/255; m=np.minimum(im[...,0],im[...,2])-im[...,1]; a=1-np.clip((m-.1)/.4,0,1); ex=np.maximum(0,m); im[...,0]-=ex*.95; im[...,2]-=ex*.95; a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)),(0,0),.7); s=np.dstack([np.clip(im,0,1)*a[...,None],a]); ys,xs=np.where(a>.5); return s[ys.min():ys.max()+1,xs.min():xs.max()+1]
O=key('../ep9/img/shell.png'); C=key('../ep9/img/shellc.png'); W=900; O=cv2.resize(O,(W,int(O.shape[0]*W/O.shape[1])),interpolation=cv2.INTER_AREA); C=cv2.resize(C,(W,int(C.shape[0]*W/C.shape[1])),interpolation=cv2.INTER_AREA); print(O.shape,C.shape)
cv2.imwrite('w/o.png',O[...,:3]*255+(1-O[...,3:])*60); cv2.imwrite('w/c.png',C[...,:3]*255+(1-C[...,3:])*60)
H=1000; ez=lambda x:(lambda x:x*x*(3-2*x))(max(0.,min(1.,x))); Y,Xg=np.mgrid[0:H,0:W].astype(F); HI=595.; CY=350
top=lambda a:np.where((a[...,3]>.5).any(0),(a[...,3]>.5).argmax(0),a.shape[0]).astype(F)
sm=lambda v:cv2.GaussianBlur(v[None],(0,0),3)[0]
TO=np.minimum(sm(top(O)),HI-6); TC=np.minimum(sm(top(C)),325.); RC=345.
pad=lambda a,y:np.pad(a,((y,H-a.shape[0]-y),(0,0),(0,0)))
PO=pad(O,0); PC=pad(C,CY); pearl=np.clip(166-np.hypot(Xg-450,Y-604),0,1)[...,None]*(Y<772)[...,None]
low=PO*np.clip(Y-(HI-22),0,1)[...,None]
low=np.where(((Y<HI)&(np.hypot(Xg-450,Y-604)>166)&(np.abs(Xg-450)<250))[...,None],low*0,low)
over=lambda b,s:b*(1-s[...,3:])+s
def shut(p):
    a=ez(p); r=a*1.12; out=np.zeros((H,W,4),F); k1=min(1.,r/.5); k2=max(0.,min(1.,(r-.5)/.5))
    c=1-.60*k1-.25*k2; w=1+.03*k1-.16*k2           # inside of the upper valve, tilting towards us
    sy=HI-(HI-Y)/c; sx=450+(Xg-450)/w; I=cv2.remap(PO,sx.astype(F),sy.astype(F),cv2.INTER_AREA,borderValue=0)*(Y<HI)[...,None]; I[...,:3]*=1-.45*a; I*=1-ez((k2-.35)/.4); out=over(out,I)
    out=over(out,low*F((1,1,1,1))); pr=PO*pearl; out=over(out,pr)
    if k2>0:                                  # its outside comes over, from the rim down
        T0=HI-(HI-TO)*.40; Tk=T0*(1-k2)+(TC+CY)*k2; Rk=(T0+16)*(1-k2)+(RC+CY)*k2; Rk=np.maximum(Rk,Tk+12)
        v=(Y-Tk[None])/(Rk-Tk)[None]; sy=TC[None]+v*(RC-TC)[None]; D=cv2.remap(C,Xg,sy.astype(F),cv2.INTER_LINEAR,borderValue=0); m=np.clip((Rk[None]-Y)+.5,0,1)*np.clip(Y-Tk[None]+1.5,0,1); D*=m[...,None]
        g=np.exp(-np.maximum(Y-Rk[None],0)/26)*(Y>Rk[None])*.45; out[...,:3]*=1-g[...,None]; out=over(out,D)
    q=ez((p-.80)/.20); out=out*(1-q)+PC*q; return out
if __name__=='__main__':
    bg=cv2.resize(cv2.imread('../ep9/img/D.png'),(1920,1080)).astype(F)/255; L=[]
    for p in (0,.3,.45,.55,.65,.75,.85,1):
        s=cv2.resize(shut(p),None,fx=.7,fy=.7,interpolation=cv2.INTER_AREA); b=bg.copy(); b[120:120+s.shape[0],645:645+s.shape[1]]=over(np.dstack([b[120:120+s.shape[0],645:645+s.shape[1]],np.ones(s.shape[:2],F)]),s)[...,:3]; L.append((b[60:860,460:1460]*255).clip(0,255).astype(np.uint8))
    cv2.imwrite('w/shut.jpg',cv2.resize(np.vstack([np.hstack(L[:4]),np.hstack(L[4:])]),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
