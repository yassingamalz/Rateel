import sys,numpy as np,cv2; T=float(sys.argv[1]); d=float(sys.argv[2]); sys.argv=['x']
import mF as mA; p=None; o=[]
for f in range(round((T-.12)*25),round((T+d+.2)*25)+1):
    if f/25>T+.3 and f/25<T+d-.2: p=None; continue
    x=cv2.resize(mA.frame(f/25),(480,270)).astype(float)
    if p is not None: o.append((round(f/25,2),round(float(np.abs(x-p).mean()),2)))
    p=x
print(T,o)
