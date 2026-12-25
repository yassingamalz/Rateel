"""what tongue, palate and lips touch in every position (mm on the painted head), and which way is open: poses.py"""
import sys; sys.path[:0]=["../engine"]; import numpy as np,organs as O,headpaint as P
from scipy.spatial import cKDTree as K_
G=O.curve(np.array([(836,411),(850,404),(866,396),(890,366),(922,345),(978,337),(1040,337),(1098,344)],float),n=20)
for n in ("rest","alif","waw","ya","meem","noon","tha","jeem","hold","swallow","nas","fatha"):
    q=P.place(O.pose(n)); T=O.curve(q["T"],True,12); k=len(P.VTOP); v=O.curve(np.vstack([q["v1"][:k],q["v1"][k:][::-1]]),True,8); d=lambda a,b:K_(b).query(a)[0].min()/5.5; print("%-8s tongue-hard palate %.1f | tongue-soft palate %.1f | ways nose, mouth"%(n,d(T,G),d(T,v[v[:,1]>335])),[round(float(w),2) for _,w in P.way(O.pose(n))])
