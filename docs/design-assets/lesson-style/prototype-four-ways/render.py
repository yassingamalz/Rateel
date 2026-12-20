import cv2,numpy as np,subprocess,json,sys
from scipy.spatial import cKDTree
W,H=1280,720;FPS=25
im=cv2.imread('base.png').astype(np.float32)/255
water=np.load('water.npy');P=np.load('path.npy');S=np.load('pathS.npy')
core=cv2.GaussianBlur(cv2.dilate(water,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.2)
halo=cv2.GaussianBlur(water.astype(np.float32),(0,0),14)*1.6
alpha0=np.clip(core+halo,0,1)
reg=alpha0>0.01
yy,xx=np.nonzero(reg);tree=cKDTree(P);dd,idx=tree.query(np.c_[xx,yy]);Smap=np.zeros((H,W),np.float32);Smap[yy,xx]=S[idx]
Dperp=np.full((H,W),999,np.float32);Dperp[yy,xx]=dd
dt=cv2.distanceTransform(water,cv2.DIST_L2,5);hwp=np.array([dt[int(round(y)),int(round(x))] for x,y in P]);hwp=np.convolve(np.pad(hwp,(15,15),'edge'),np.ones(31)/31,'valid')
HW=np.zeros((H,W),np.float32);HW[yy,xx]=np.maximum(hwp[idx],2)
Ltot=float(np.sum(np.hypot(*np.diff(P,axis=0).T)))
cap=HW-np.sqrt(np.maximum(HW**2-np.minimum(Dperp,HW)**2,0))  # 0 at centre, HW at bank
# dry plate
hsv=cv2.cvtColor((im*255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32)
g=hsv.copy();g[...,0]=74;g[...,1]=np.minimum(g[...,1]*0.75,150);g[...,2]=g[...,2]*0.42
green=cv2.cvtColor(g.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)/255
bed=np.zeros_like(im);bed[:]=np.array([0x22,0x2e,0x0b])/255*0.9   # BGR of #0b2e22
tex=cv2.GaussianBlur(im,(0,0),2)
bedc=bed*0.8+tex*0.12
dry=im*(1-alpha0[...,None])+green*alpha0[...,None]
dry=dry*(1-core[...,None])+bedc*core[...,None]
cv2.imwrite('dry.png',(dry*255).astype(np.uint8))
def ease(x):x=np.clip(x,0,1);return x*x*(3-2*x)
# gaps: list of (t0,dur,kind) kind 'open' (from centre) or 'fill' (downstream flow)
G={1:dict(c=0.228,w=0.075),2:dict(c=0.455,w=0.08)}
EV=json.load(open('events.json'))
def gap_interval(g,t):
  c,w=G[g]['c'],G[g]['w'];L=R=c;state='closed'
  for e in EV['gaps'][str(g)]:
    t0,d,k=e
    if t<t0: break
    p=ease((t-t0)/d)
    if k=='open': L,R=c-w/2*p,c+w/2*p
    else: L,R=(c-w/2)+w*p,c+w/2
  if R-L<1e-4: return None
  return L,R
def V(s,t,halo=False):
  v=np.ones_like(s)
  for g in G:
    iv=gap_interval(g,t)
    if iv is None: continue
    L,R=iv
    d=np.maximum(L-s,s-R)*Ltot   # px outside the gap (>0 = water side)
    if halo: v=np.minimum(v,np.clip(0.5+d/40,0,1))
    else: v=np.minimum(v,np.clip(0.5+(d-cap)/3,0,1))
  return v
stones=[(548+i*70,652) for i in range(4)]
def draw_stones(t):
  lay=np.zeros((H,W,3),np.float32);a=np.zeros((H,W),np.float32);glow=np.zeros((H,W,3),np.float32)
  app=ease((t-EV['stones_in'])/1.2)
  if app<=0: return lay,a,glow
  for i,(x,y) in enumerate(stones):
    lit=ease((t-EV['stone'][i])/1.0) if t>=EV['stone'][i] else 0
    m=np.zeros((H,W),np.float32);cv2.ellipse(m,(x,y),(26,12),0,0,360,1,-1,cv2.LINE_AA)
    hl=np.zeros((H,W),np.float32);cv2.ellipse(hl,(x-3,y-4),(17,6),0,0,360,1,-1,cv2.LINE_AA);hl=cv2.GaussianBlur(hl,(0,0),2)*m
    base=np.array([0x2c,0x3a,0x12])/255;top=np.array([0x44,0x5a,0x2a])/255
    warm=np.array([0x5a,0xc4,0xf0])/255;warmt=np.array([0x9a,0xe3,0xff])/255
    col=base*(1-lit)+warm*0.55*lit;tc=top*(1-lit)+warmt*lit
    c=col[None,None,:]*(1-hl[...,None])+tc[None,None,:]*hl[...,None]
    lay=lay*(1-m[...,None])+c*m[...,None];a=np.maximum(a,m)
    if lit>0:
      gm=np.zeros((H,W),np.float32);cv2.ellipse(gm,(x,y+2),(26,12),0,0,360,1,-1,cv2.LINE_AA)
      glow+=cv2.GaussianBlur(gm,(0,0),10)[...,None]*warm[None,None,:]*0.55*lit
  sh=np.zeros((H,W),np.float32)
  for x,y in stones: cv2.ellipse(sh,(x+3,y+8),(22,6),0,0,360,1,-1,cv2.LINE_AA)
  sh=cv2.GaussianBlur(sh,(0,0),3)*0.35*app
  return lay,a*app,glow*app,
def frame(t):
  vc=V(Smap,t);vh=V(Smap,t,True)
  shimmer=1+0.07*np.sin(2*np.pi*(Smap*16-t*0.45))
  A=np.maximum(core*vc,np.clip(alpha0-core,0,1)*vh)[...,None]
  wimg=np.clip(im*(1+(shimmer-1)[...,None]*core[...,None]),0,1)
  f=dry*(1-A)+wimg*A
  r=draw_stones(t);lay,a,glow=r[0],r[1],r[2]
  f=f*(1-a[...,None])+lay*a[...,None];f=1-(1-f)*(1-glow)
  # camera: slow push-in and drift
  T=EV['dur'];u=ease(t/T)
  sc=1.0+0.07*u;cx=640-18*u;cy=440
  M=np.array([[sc,0,(1-sc)*cx],[0,sc,(1-sc)*cy]],np.float32)
  f=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
  # fade in/out
  k=min(1,t/0.8,(T-t)/0.8);f=f*k
  return (np.clip(f,0,1)*255).astype(np.uint8)
if len(sys.argv)>1 and sys.argv[1]=='probe':
  for t in [float(x) for x in sys.argv[2].split(',')]: cv2.imwrite(f'probe_{t:05.2f}.jpg',frame(t))
  sys.exit()
T=EV['dur'];n=int(T*FPS)
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','voice_padded.wav','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-af','apad','-t',str(T),'-movflags','+faststart','scene-4-modi.mp4'],stdin=subprocess.PIPE)
for i in range(n): p.stdin.write(frame(i/FPS).tobytes())
p.stdin.close();p.wait()
