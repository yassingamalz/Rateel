import cv2,glob,numpy as np,sys
i=[cv2.imread(x) for x in sorted(glob.glob('stills/*.jpg'))]
n=int(sys.argv[1]) if len(sys.argv)>1 else 2
while len(i)%n:i.append(i[0]*0)
cv2.imwrite('st.jpg',np.vstack([np.hstack(i[j:j+n]) for j in range(0,len(i),n)]))
