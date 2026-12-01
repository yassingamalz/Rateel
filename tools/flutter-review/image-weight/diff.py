import glob,os,sys
from PIL import Image, ImageChops
import numpy as np
S=sys.argv[1]; rows=[]
for f in sorted(glob.glob(S+'/before/*.png')):
    g=f.replace('/before/','/after/')
    if not os.path.exists(g): continue
    a=np.asarray(Image.open(f).convert('RGB'),dtype=np.int16); b=np.asarray(Image.open(g).convert('RGB'),dtype=np.int16)
    if a.shape!=b.shape: rows.append((999,0,os.path.basename(f))); continue
    d=np.abs(a-b).max(axis=2)
    rows.append((float((d>24).mean()*100), int(d.max()), os.path.basename(f)))
rows.sort(reverse=True)
print('captures compared:',len(rows))
print('share of pixels changed by more than 24/255 (%), max change, capture')
for r in rows[:25]: print(f'{r[0]:7.3f} {r[1]:4d} {r[2]}')
print('identical:',sum(1 for r in rows if r[1]==0))
