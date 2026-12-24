import cv2,glob,numpy as np,sys
n=int(sys.argv[1]) if len(sys.argv)>1 else 4; L=[]
for f in sorted(glob.glob('stills/*.jpg')): a=cv2.resize(cv2.imread(f),(640,360),interpolation=3); cv2.putText(a,f[7:-4],(8,26),0,.8,(120,215,255),2); L.append(a)
while len(L)%n: L.append(L[0]*0)
cv2.imwrite('sheet.jpg',np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
