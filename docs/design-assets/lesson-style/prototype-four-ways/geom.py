import cv2,numpy as np,networkx as nx
from skimage.morphology import skeletonize
from scipy.spatial import cKDTree
W,H=1280,720
im=cv2.resize(cv2.imread('s06.png'),(W,H),interpolation=cv2.INTER_AREA)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);h,s,v=cv2.split(hsv)
m=((h>=12)&(h<=35)&(s>90)&(v>150)).astype(np.uint8)
n,lab,st,cen=cv2.connectedComponentsWithStats(m)
order=np.argsort(-st[1:,4])+1
big=[i for i in order[:4]]
# river comps: those whose bbox top >= 0.38H (exclude sun)
riv=[i for i in order[:8] if st[i][1]+st[i][3]>0.5*H and st[i][4]>2000]
print([st[i] for i in riv])
water=np.isin(lab,riv).astype(np.uint8)
# remove the mihrab arch region (top right) from water
ax0,ay0=int(1440*W/1672),int(330*H/941); ax1,ay1=int(1580*W/1672),int(425*H/941)
water[ay0:ay1,ax0:ax1]=0
water=cv2.morphologyEx(water,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
paths=[]
for i in riv:
  cm=((lab==i)&(water>0)).astype(np.uint8)
  if cm.sum()<500: continue
  sk=skeletonize(cm>0)
  ys,xs=np.nonzero(sk);G=nx.Graph()
  pts=set(zip(xs,ys))
  for x,y in pts:
    for dx in(-1,0,1):
      for dy in(-1,0,1):
        if (dx or dy) and (x+dx,y+dy) in pts: G.add_edge((x,y),(x+dx,y+dy),weight=np.hypot(dx,dy))
  G=G.subgraph(max(nx.connected_components(G),key=len))
  # longest path approx: double BFS
  a=list(G.nodes)[0];d=nx.single_source_dijkstra_path_length(G,a);b=max(d,key=d.get)
  d2,p=nx.single_source_dijkstra(G,b);c=max(d2,key=d2.get);path=np.array(p[c],float)
  paths.append(path)
# orient: river starts at right (arch) ends at mosque (left top). order components: right comp first
paths.sort(key=lambda p:-p[:,0].mean()); print([ (p[:,0].min(),p[:,0].max(),len(p)) for p in paths])
P0=paths[0]
if P0[0,0]<P0[-1,0]: P0=P0[::-1]
chain=[P0];juncs=[]
for Q in paths[1:]:
  e=chain[-1][-1]
  if np.hypot(*(Q[0]-e))>np.hypot(*(Q[-1]-e)): Q=Q[::-1]
  juncs.append(sum(len(c) for c in chain));chain.append(Q)
P=np.vstack(chain)
# smooth
k=9;Ps=np.vstack([np.convolve(np.pad(P[:,j],(k,k),'edge'),np.ones(2*k+1)/(2*k+1),'valid') for j in(0,1)]).T
seg=np.hypot(*np.diff(Ps,axis=0).T);S=np.concatenate([[0],np.cumsum(seg)]);S/=S[-1]
print('len',len(Ps),'start',Ps[0],'end',Ps[-1],'juncs',[round(S[j],3) for j in juncs])
np.save('path.npy',Ps);np.save('pathS.npy',S);np.save('water.npy',water);cv2.imwrite('base.png',im)
vis=im.copy()
for i in range(0,len(Ps),40):
  cv2.circle(vis,tuple(int(x) for x in Ps[i]),4,(255,0,255),-1);cv2.putText(vis,f"{S[i]:.2f}",tuple(int(x)+5 for x in Ps[i]),0,0.4,(255,255,255),1)
cv2.imwrite('path_vis.jpg',vis)
