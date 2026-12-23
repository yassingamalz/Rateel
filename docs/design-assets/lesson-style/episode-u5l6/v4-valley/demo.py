import sys,cv2,json,math,numpy as np; sys.path.insert(0,'../epF'); import mF as E, world as WD
F=np.float32; W,H=1920,1080; hx=WD.hx; X=np.arange(W,dtype=F)[None]; Y=np.arange(H,dtype=F)[:,None]; T='../sb/txt/'; ME=json.load(open(T+'meta.json')); rng=np.random.default_rng(3)
GO,CR,HOT,MI=hx('#FFC65C'),hx('#F3E6C4'),hx('#FFE9A8'),hx('#9FE3BE'); D0,D1,D2,D3=map(hx,('#04170F','#0A3324','#17563C','#2A7A55'))
AMB=hx('#F2A33A')
def lit(o,m):   # warm light: turns the green towards amber instead of adding yellow
    m=np.clip(m,0,1)[...,None]; o[:]=o*(1-m*.92)+(AMB*(.55+.45*m)+HOT*np.clip(m-.55,0,1)*.55)*m
def glow(o,x,y,rx,ry,c,a): lit(o,np.exp(-((X-x)/rx)**2-((Y-y)/ry)**2)*a)
def grade(s,lx=1,ly=-1,keep=.0,warm=1.,win=1.):
    """my elements in the light of the valley: deep green body, shade away from the light, thin golden rim, lit windows stay gold"""
    a=s[...,3:]; c=s[...,:3]/np.maximum(a,1e-3); L=(c@F((.11,.59,.30)))[...,None]; w=np.clip((c[...,2:3]-c[...,:1]-.18)*9,0,1)*np.clip((L-.66)*7,0,1)*win
    h=s.shape[0]; g=np.linspace(1.05,.55,h,dtype=F)[:,None,None]; t=np.clip(L*1.05,0,1); b=np.where(t<.5,D0*(1-2*t)+D1*2*t,D1*(2-2*t)+D3*(2*t-1))*g*1.15; b=b*(1-keep)+np.clip(c*(.80*g)*F((.62,.82,1.02)),0,1)*keep
    al=a[...,0]; k=max(2.,min(s.shape[:2])*.012); sh=cv2.warpAffine(al,F([[1,0,-lx*k],[0,1,-ly*k]]),(s.shape[1],h)); rim=np.clip(al-sh,0,1); q=cv2.GaussianBlur(np.clip(al-cv2.warpAffine(cv2.GaussianBlur(al,(0,0),k*3),F([[1,0,-lx*k*4],[0,1,-ly*k*4]]),(s.shape[1],h)),0,1),(0,0),k)
    o=b+(q[...,None]*.20*warm)*GO; r=(rim*.62*warm)[...,None]; o=o*(1-r)+GO*r; o=o*(1-w)+HOT*w; return np.dstack([np.clip(o,0,1)*a,al]).astype(F)
def el(o,sh,i,x,yb,h,flip=False,air=0.,**k):
    a=WD.sheet(E,sh)[i] if sh!='one' else E.img(i); q=h/a.shape[0]; a=cv2.resize(a,None,fx=q,fy=q,interpolation=cv2.INTER_AREA if q<1 else cv2.INTER_LINEAR); a=np.clip(a[:,::-1] if flip else a,0,1).astype(F); s=grade(a,**k); s[...,:3]=s[...,:3]*(1-air)+D2*s[...,3:]*air; WD.put(o,s,x-s.shape[1]/2,yb-h)
def layer(o,b,a,sd,c0,c1,gx,rim=.35,dep=260):
    y=WD.hill(X[0]+sd*300,b,a,sd); d=Y-y[None]; m=np.clip(d+.5,0,1)[...,None]; k=np.clip(d/dep,0,1)[...,None]; li=np.exp(-((X-gx)/420)**2); c=c0*(1-k)+c1*k; c=c+(np.exp(-np.maximum(d,0)/46)*li*.30)[...,None]*GO; r=(np.clip(1.6-np.abs(d-2)/1.6,0,1)*(.12+li)*rim)[...,None]; c=c*(1-r)+GO*r; o[:]=o*(1-m)+c*m
def stone(o,x,y,w,h,lx,seed=0):
    r=np.random.default_rng(seed); a=np.linspace(0,math.pi,40); p=np.stack([x-np.cos(a)*w*(1+.06*np.sin(a*3+seed)),y-np.sin(a)**.72*h*(1+.10*np.sin(a*2.3+seed))],1); p=np.vstack([p,[[x+w,y+60],[x-w,y+60]]]); M=np.zeros((H,W),F); cv2.fillPoly(M,[(p*8).astype(np.int32)],1.,cv2.LINE_AA,3)
    d=np.clip((Y-(y-h))/(h*1.3),0,1); li=np.clip(.5+lx*(X-x)/w*.6,0,1); c=(D1*1.05)*(1-d)[...,None]+D0*d[...,None]; c=c+((1-d)**2*li*.10)[...,None]*GO; sh=cv2.warpAffine(M,F([[1,0,-lx*4],[0,1,4.5]]),(W,H)); rim=(np.clip(M-sh,0,1)*li)[...,None]*.8; c=c*(1-rim)+GO*rim; o[:]=o*(1-M[...,None])+c*M[...,None]
def grass(o,x,y,h,n,seed,lit=.5,blur=0):
    r=np.random.default_rng(seed); M=np.zeros((H,W,4),F)
    for i in range(n):
        a=(i/(n-1)-.5)*2; l=h*(1-.45*a*a)*r.uniform(.8,1.1); t=np.linspace(0,1,24); xx=x+a*l*.62*t**1.6+(i-n/2)*4; yy=y-l*(t-.18*abs(a)*t*t); wd=(1-t)**.8*h*.035+1; p=np.vstack([np.stack([xx-wd,yy],1),np.stack([xx+wd,yy],1)[::-1]]); c=D1*(1-lit)+(hx('#6E8F3C')*(1-.3*abs(a)))*lit; cv2.fillPoly(M,[(p*8).astype(np.int32)],tuple(float(v) for v in c)+(1.,),cv2.LINE_AA,3)
    if blur: M=cv2.GaussianBlur(M,(0,0),blur)
    o[:]=o*(1-M[...,3:])+M[...,:3]
def tx(o,id,x,y,col,sc=1.,gl=.35):
    A=cv2.imread(T+id+'.png',-1)[...,3].astype(F)/255; q=sc/2; a=cv2.resize(A,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); M=np.zeros((H,W,3),F); WD.put(M,np.dstack([np.repeat(a[...,None],3,2),a]),x-a.shape[1]/2,y-a.shape[0]/2); m=M[...,0].copy(); g=cv2.GaussianBlur(m,(0,0),26)*.9+cv2.GaussianBlur(m,(0,0),9)*.35
    o*=1-(cv2.GaussianBlur(m,(0,0),40)*.35)[...,None]; lit(o,g*gl); o[:]=o*(1-m[...,None])+col*m[...,None]; return a.shape
def fin(o,n):
    o=np.clip(o,0,1.05)
    v=1-.38*np.clip(np.hypot((X-960)/1250,(Y-520)/760)-.45,0,1); o=o*v[...,None]; g=cv2.GaussianBlur(rng.standard_normal((H,W)).astype(F),(0,0),.8); o=o+(g*.012)[...,None]; cv2.imwrite(f'../sb/out/{n}.jpg',np.clip(o*255,0,255).astype(np.uint8),[1,93])
def sky(gx,gy,k=1.):
    t=np.clip(Y/760,0,1)[...,None]*np.ones((1,W,1),F); o=(hx('#0A3425')*(1-t)+hx('#1C5E42')*t).astype(F); glow(o,gx,gy,700,300,GO,.26*k); glow(o,gx,gy,300,130,GO,.62*k); return o
def ripples(o,x,y0,y1,w,n,seed=1):
    r=np.random.default_rng(seed)
    for i in range(n): y=y0+(y1-y0)*(i+.5)/n; q=w*(.35+.65*r.random())*(1-.3*i/n); xx=x+r.uniform(-.35,.35)*w; m=np.clip(1-np.abs(Y-y)/(2.6+1.6*i/n),0,1)*np.clip((1-((X-xx)/q)**2)*2,0,1); o[:]=o+(m*.42)[...,None]*GO*F((.7,.9,1))
def stars(o,n=70):
    for x,y,z in rng.random((n,3)): WD.disc(o,x*W,y*430,1+1.6*z**3,HOT,.25+.6*z)
def city():
    o=sky(960,640); stars(o); layer(o,640,34,1.1,D3*.72,D2*.8,960); 
    for i,x,h in ((1,560,150),(2,1390,190),(3,1250,100)): el(o,'city',i,x,668,h,air=.35,lx=1 if x<960 else -1)
    for i,x,h in ((0,700,110),(5,1120,100)): el(o,'trees',i,x,672,h,air=.35,lx=1 if x<960 else -1)
    layer(o,735,38,2.7,D2*.75,D1,960)
    el(o,'city',0,330,772,330,lx=1); el(o,'city',4,1590,772,240,lx=-1); el(o,'trees',2,590,790,190,lx=1); el(o,'trees',3,1330,790,230,lx=-1,keep=.25); el(o,'trees',1,1800,800,250,lx=-1); el(o,'trees',1,90,800,240,lx=1)
    layer(o,850,30,4.4,D1,D0,960)
    # river of light
    t=np.linspace(0,1.25,240); cx=960+150*np.sin(t*7.2)*t**.8*(1.1-t*.2)+(-70*t); yy=650+390*t**1.35; w=4+120*t**1.5; P=np.vstack([np.stack([cx-w,yy],1),np.stack([cx+w,yy],1)[::-1]]); M=np.zeros((H,W),F); cv2.fillPoly(M,[(P*8).astype(np.int32)],1.,cv2.LINE_AA,3); k=np.clip((Y-660)/360,0,1)[...,None]; k2=np.clip((Y-860)/260,0,1)[...,None]; c=(HOT*(1-k)+hx('#EDB04E')*k)*(1-k2)+hx('#5DAE86')*k2; lit(o,cv2.GaussianBlur(M,(0,0),38)*np.clip(1.1-(Y-650)/420,0,1)*.75); sh=.95+.05*np.sin((X-np.interp(Y[:,0],yy,cx)[:,None])/np.interp(Y[:,0],yy,w)[:,None]*7+Y/60); o=o*(1-M[...,None])+(c*sh[...,None])*M[...,None]
    stone(o,200,1010,330,150,1,1); stone(o,520,1060,170,90,1,2); stone(o,1740,1010,340,160,-1,3); stone(o,1420,1060,180,95,-1,4); grass(o,90,890,150,9,1,.45); grass(o,1830,880,160,9,2,.45); grass(o,30,1120,330,9,3,.75,7); grass(o,1900,1130,300,9,5,.7,7)
    tx(o,'nun',1180,300,GO); tx(o,'mim',780,290,CR); fin(o,'1-citta')
def lake():
    o=sky(1000,650,.8); stars(o); layer(o,640,30,2.1,D3*.7,D2*.7,700); el(o,'trees',0,1010,668,150,air=.3,lx=-1); el(o,'trees',5,1130,668,120,air=.3,lx=-1); layer(o,700,20,3.3,D2*.75,D1,700); el(o,'city',5,1520,728,300,lx=-1); el(o,'trees',3,1770,740,300,lx=-1,keep=.25); el(o,'trees',1,1310,735,190,lx=-1); el(o,'trees',2,150,742,330,lx=1); el(o,'trees',0,360,742,200,lx=1)
    d=np.clip((Y-742)/338,0,1)[...,None]; m=np.clip(Y-742,0,1)[...,None]; o=o*(1-m)+(hx('#1B5F47')*(1-d)+hx('#06231A')*d)*m; glow(o,700,742,300,16,GO,.35); ripples(o,700,770,1000,260,8); ripples(o,1520,760,860,110,4,4)
    x,y=700,655; g0=Y-800; o*=1-(.6*np.clip(1.2-np.abs(X-x)/235,0,1)*np.clip((g0+14)/10,0,1)*np.exp(-np.maximum(g0,0)/42))[...,None]; glow(o,x,575,170,150,GO,.55); s=E.img('boat'); k=560/s.shape[1]; el(o,'one','boat',x,y+s.shape[0]*k/2,s.shape[0]*k,lx=1,keep=.8); ripples(o,x,812,900,120,5,7)
    stone(o,120,1040,300,170,1,5); stone(o,1800,1040,320,180,-1,6); stone(o,1500,1075,150,80,-1,8); grass(o,330,960,150,8,7,.5); grass(o,1640,970,170,8,8,.5); grass(o,20,1130,330,9,9,.75,7); grass(o,1900,1130,320,9,10,.7,7); tx(o,'nuns',1240,320,GO); fin(o,'2-lago')
def sea():
    t=np.clip(Y/H,0,1)[...,None]*np.ones((1,W,1),F); o=(hx('#1E6B52')*(1-t)+hx('#062019')*t).astype(F); glow(o,960,-90,700,300,GO,.62)
    for x,w,a in ((620,120,.16),(860,170,.20),(1130,130,.17),(1370,90,.12)): q=(X-(x+(x-960)*.55*Y/H))/(w*(1+.8*Y/H)); lit(o,np.exp(-q**4)*a*1.5*np.clip(1-Y/900,0,1)**1.3)
    layer(o,800,40,1.7,D2*.8,D1,960,.25)
    for i,x,h in ((0,330,260),(2,470,330),(1,1590,230),(2,1450,290)): el(o,'sea',i,x,835,h,air=.45,lx=1 if x<960 else -1)
    layer(o,890,34,3.4,D1*1.15,D0,960,.45); stone(o,250,985,260,150,1,11); stone(o,1690,985,270,160,-1,12)
    el(o,'sea',0,190,885,340,lx=1,keep=.8); el(o,'sea',1,560,985,230,lx=1,keep=.8); el(o,'sea',2,60,960,480,lx=1); el(o,'sea',0,1730,870,330,lx=-1,keep=.8,flip=True); el(o,'sea',2,1870,960,520,lx=-1); el(o,'sea',1,1400,990,210,lx=-1,keep=.8,flip=True)
    layer(o,1000,20,5.2,D1*.9,D0,960,.5,120); stone(o,760,1070,120,64,1,13); stone(o,1130,1075,150,70,-1,14); el(o,'sea',4,930,1050,90,lx=1,keep=.8); el(o,'sea',5,420,190,54,lx=1,keep=.5); el(o,'sea',5,520,235,44,lx=1,keep=.5); el(o,'sea',6,1600,260,56,lx=-1,keep=.5,flip=True); grass(o,1000,1090,130,8,15,.5)
    tx(o,'mim',1180,360,GO); tx(o,'ba',770,400,CR); 
    for R_,a in ((190,.30),(270,.18)): o+=(np.clip(2.2-np.abs(np.hypot(X-1190,(Y-440))-R_),0,1)*a*.0)[...,None]*GO
    fin(o,'3-mare')
def hall():
    o=(np.ones((H,W,1),F)*hx('#0C3B2A')).astype(F); g=np.clip(Y/H,0,1)[...,None]; o*=.75+.5*g
    def arch(cx,w,top,base,col,inner,rim,dark):
        u=np.abs(X-cx)/w; y=np.where(u<1,top+(base-top)*.42*(1-np.sqrt(np.clip(1-u**1.7,0,1)))-40*np.clip(1-u*4,0,1)**1.5,9e3); d=Y-y; m=(np.clip(d+.5,0,1)*(Y<base))[...,None]; e=np.minimum(d,(w-np.abs(X-cx))*1.); r=(np.exp(-np.maximum(e,0)/3.2)*(e>-1)*(Y<base)*(u<1))[...,None]*rim; s=(np.exp(-np.maximum(e,0)/34)*(e>0)*(u<1)*(Y<base)*dark)[...,None]; o[:]=o*(1-m)+inner*m; o[:]=o*(1-s*.55)+AMB*.55*s*.55; o[:]=o*(1-r)+GO*r
    arch(690,640,40,860,None,hx('#0E4530'),.55,.5); arch(690,150,585,850,None,hx('#0C3E2B'),.7,.7); glow(o,690,850,230,150,GO,.75); glow(o,690,850,560,80,GO,.22)
    f=np.clip((Y-852)/228,0,1)[...,None]; m=np.clip(Y-852,0,1)[...,None]; o=o*(1-m)+(hx('#124A34')*(1-f)+hx('#04170F')*f)*m; glow(o,690,870,420,40,GO,.30)
    for y in (900,960,1035): lit(o,np.clip(1-np.abs(Y-y)/1.5,0,1)*np.exp(-((X-690)/700)**2)*.5)
    for x,y,h in ((130,330,470),(1810,300,440)): glow(o,x,y-40,170,170,GO,.42); el(o,'hall',0,x,y+60,h,keep=1.,warm=.5)
    glow(o,1290,740,230,170,GO,.62); s=E.img('reciter'); h=s.shape[0]*760/s.shape[1]; el(o,'one','reciter',1490,745+h/2,h,lx=-1,ly=-.2,keep=.9,win=0.); glow(o,1262,730,120,40,HOT,.30)
    # verse with the new highlight
    x,y=700,385; A=cv2.imread(T+'v.png',-1)[...,3].astype(F)/255; B=cv2.imread(T+'vf.png',-1)[...,3].astype(F)/255; q=.5; A=cv2.resize(A,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); B=cv2.resize(B,(A.shape[1],A.shape[0]),interpolation=cv2.INTER_AREA); L0=x-A.shape[1]/2; T0=y-A.shape[0]/2; full=np.zeros((H,W),F); foc=full.copy()
    ys,xs=int(T0),int(L0); full[ys:ys+A.shape[0],xs:xs+A.shape[1]]=A; foc[ys:ys+A.shape[0],xs:xs+A.shape[1]]=B; w=ME['v']['words']; bnd=lambda i:(L0+w[i][0],L0+w[i][0]+w[i][2])
    o*=1-(cv2.GaussianBlur(full,(0,0),60)*.8)[...,None].clip(0,.45)
    n0,n1=bnd(1); done=np.clip((X-n1)/12,0,1); now=np.clip((X-n0)/12,0,1)*(1-done); fut=1-done-now
    g=cv2.GaussianBlur(full*now,(0,0),24)*1.5+cv2.GaussianBlur(full*now,(0,0),7)*.5; lit(o,g*.75); o+=(cv2.GaussianBlur(foc*now,(0,0),20)*.9)[...,None]*MI*.5
    col=(GO*.80)*done[...,None]+HOT*now[...,None]+(CR*.50+D3*.30)*fut[...,None]; o=o*(1-full[...,None])+col*full[...,None]; f_=(foc*now)[...,None]; o=o*(1-f_)+MI*f_
    xs_=np.where(foc.max(0)>.4)[0]; nx=float(xs_[xs_>n0].mean()); bx=float(xs_[xs_<n0].mean()); u=np.linspace(0,1,400); sx=bnd(0)[1]; 
    xx=sx+(bx-sx)*u; yy=y+128+16*np.sin(u*9)+0*u; wd=2+7*np.sin(np.clip(u*1.02,0,1)*math.pi)**.5; k=u<=.86; P=np.vstack([np.stack([xx,yy-wd],1)[k],np.stack([xx,yy+wd],1)[k][::-1]]); M=np.zeros((H,W),F); cv2.fillPoly(M,[(P*8).astype(np.int32)],1.,cv2.LINE_AA,3); lit(o,cv2.GaussianBlur(M,(0,0),14)*.95); o=o*(1-M[...,None])+HOT*M[...,None]; e=np.where(k)[0][-1]; glow(o,xx[e],yy[e],34,26,GO,.9); WD.disc(o,float(xx[e]),float(yy[e]),10,HOT)
    fin(o,'4-sala')
import os
{'city':city,'lake':lake,'sea':sea,'hall':hall}[sys.argv[1]]()
