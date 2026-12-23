import onnxruntime as ort, numpy as np, cv2, sys, glob, os
s=ort.InferenceSession(sys.argv[1],providers=['CPUExecutionProvider'])
inp=s.get_inputs()[0].name
for f in sorted(glob.glob('img/[A-Z].png')):
    out='depth/'+os.path.basename(f)
    if os.path.exists(out): continue
    im=cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2RGB)
    h,w=im.shape[:2]
    x=cv2.resize(im,(714,406)).astype(np.float32)/255.
    x=(x-[0.485,0.456,0.406])/[0.229,0.224,0.225]
    x=x.transpose(2,0,1)[None].astype(np.float32)
    d=s.run(None,{inp:x})[0][0]
    d=cv2.resize(d,(w,h))
    d=(d-d.min())/(d.max()-d.min()+1e-6)
    cv2.imwrite(out,(d*65535).astype(np.uint16))
    print(out)
