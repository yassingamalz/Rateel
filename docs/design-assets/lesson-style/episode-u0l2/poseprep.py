"""Align each pose variant B to its key frame A (ECC homography), build the blend mask (where B differs, optional region)."""
import cv2, numpy as np, sys
SW, SH = 1664, 936
REG = {"k03b": (1050, 0, 1664, 420), "k06b": (1250, 380, 1664, 936), "k07b": (480, 280, 1420, 936),
       "k12b": (1350, 0, 1664, 936), "k15b": None, "k16b": None}
def ld(p): return cv2.resize(cv2.imread(p), (SW, SH), interpolation=cv2.INTER_AREA)
for b in sys.argv[1:]:
    a = b[:3]; A = ld(f"kf/{a}.png"); B = ld(f"pose/{b}.png")
    ga = cv2.cvtColor(cv2.resize(A, (832, 468)), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    gb = cv2.cvtColor(cv2.resize(B, (832, 468)), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    Wm = np.eye(3, dtype=np.float32)
    if b in ("k04b",): raise_ok = False
    try:
        if b == "k04b": raise cv2.error("skip")
        _, Wm = cv2.findTransformECC(ga, gb, Wm, cv2.MOTION_HOMOGRAPHY, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-5), None, 5)
    except cv2.error as e: print(b, "ECC fail", e)
    S = np.diag([2, 2, 1]).astype(np.float32); Wf = S @ Wm @ np.linalg.inv(S)
    Bal = cv2.warpPerspective(B, Wf, (SW, SH), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    d = np.abs(cv2.GaussianBlur(A, (0, 0), 2).astype(np.float32) - cv2.GaussianBlur(Bal, (0, 0), 2).astype(np.float32)).max(axis=2)
    m = (d > 28).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    m = cv2.dilate(m, np.ones((25, 25), np.uint8))
    r = REG.get(b)
    if r:
        z = np.zeros_like(m); x0, y0, x1, y1 = r; z[y0:y1, x0:x1] = 1; m = m * z
    mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 9)
    cv2.imwrite(f"pose/al/{b}.png", Bal); cv2.imwrite(f"pose/al/{b}-m.png", (mf * 255).astype(np.uint8))
    print(b, "shift", np.round(Wf[:2, 2], 1), "mask%", round(float(mf.mean()) * 100, 1))
