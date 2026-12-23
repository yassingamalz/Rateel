import onnxruntime as ort, numpy as np, cv2, os
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),"../models/rife49.onnx")
_s=None
def sess():
    global _s
    if _s is None:
        o=ort.SessionOptions(); o.intra_op_num_threads=int(os.environ.get("RT","4")); _s=ort.InferenceSession(M,o,providers=["CPUExecutionProvider"])
    return _s
def mid(a,b,t):
    """a,b: float32 BGR HxWx3 0..1 -> interpolated frame"""
    h,w=a.shape[:2]; H=(h+63)//64*64; W=(w+63)//64*64
    f=lambda x: np.pad(x[...,::-1],((0,H-h),(0,W-w),(0,0)),mode="edge").transpose(2,0,1)[None].astype(np.float32)
    s=sess(); n=[i.name for i in s.get_inputs()]
    r=s.run(None,{n[0]:f(a),n[1]:f(b),n[2]:np.array([t],np.float32)})[0][0]
    return np.clip(r.transpose(1,2,0)[:h,:w,::-1],0,1)
