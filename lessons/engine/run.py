#!/usr/bin/env python3
"""From the folder of a lesson (the one with lesson.py):
  run.py text                     draws the texts: always first, and after every change of a text
  run.py still 12 40.5 ...        single frames, stills/<seconds>.jpg (960x540); `still2` = 1920x1080
  run.py sheet [columns]          all the stills on one picture, sheet.jpg
  run.py times                    when every step starts, and every word of it
  run.py part <name> <t0> <t1>    a piece with movement, clips/<name>.mp4
  run.py preview <i> <n>          a light silent copy, 10 frames a second, 960x540 (use tools/preview.sh)
  run.py render <i> <n> | span <clip> <f0> <f1> | assemble <n>     the whole video (use tools/render.sh)"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.getcwd(), HERE]
import cv2, core as E
def main():
    c, a = sys.argv[1], sys.argv[2:]; cv2.setNumThreads(1)
    for d in ("txt", "stills", "clips", "out"): os.makedirs(d, exist_ok=True)
    if c == "sheet":
        import glob, numpy as np
        n = int(a[0]) if a else 3; im = [cv2.resize(cv2.imread(f), (640, 360), interpolation=cv2.INTER_AREA) for f in sorted(glob.glob("stills/*.jpg"))]
        while len(im) % n: im.append(im[0] * 0)
        cv2.imwrite("sheet.jpg", np.vstack([np.hstack(im[j:j + n]) for j in range(0, len(im), n)])); return
    L = E.load(); W, H, FPS = E.W, E.H, E.FPS
    def film(f0, f1, name, crf="15", preset="fast"):
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", preset, "-crf", crf, "-threads", "1", "-pix_fmt", "yuv420p", name], stdin=subprocess.PIPE)
        for f in range(f0, f1): p.stdin.write(E.frame(f / FPS).tobytes())
        p.stdin.close(); assert p.wait() == 0; print("done", name, flush=True)
    if c == "text":
        json.dump(E.JOBS, open("txt/jobs.json", "w"), ensure_ascii=False); subprocess.run(["node", os.path.join(HERE, "../tools/text6.js"), "txt/jobs.json", "txt", os.path.join(HERE, "../fonts/hafs.woff2")], check=True); print("texts", len(E.JOBS), "| seconds", round(E.TOTAL, 2))
    elif c == "times": L.print_times()
    elif c in ("still", "still2"):
        for t in a: f = E.frame(float(t)); cv2.imwrite(f"stills/{float(t):06.2f}.jpg", f if c == "still2" else cv2.resize(f, (960, 540), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 90])
    elif c == "part": film(round(float(a[1]) * FPS), round(float(a[2]) * FPS), f"clips/{a[0]}.mp4", "17")
    elif c == "plan": print("ok")
    elif c == "render": i, n = int(a[0]), int(a[1]); q = E.cuts(n); film(q[i], q[i + 1], f"clips/c{i}.mp4")
    elif c == "preview":
        i, n = int(a[0]), int(a[1]); N = int(E.TOTAL * 10); p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "960x540", "-r", "10", "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "23", "-threads", "1", "-pix_fmt", "yuv420p", f"clips/p{i:02d}.mp4"], stdin=subprocess.PIPE)
        for f in range(N * i // n, N * (i + 1) // n): p.stdin.write(cv2.resize(E.frame(f / 10), (960, 540), interpolation=cv2.INTER_AREA).tobytes())
        p.stdin.close(); assert p.wait() == 0; print("done", i, flush=True)
    elif c == "span": film(int(a[1]), int(a[2]), f"clips/new{a[0]}.mp4"); os.replace(f"clips/new{a[0]}.mp4", f"clips/c{a[0]}.mp4")
    elif c == "assemble": E.assemble(int(a[0]))
    else: sys.exit(__doc__)
if __name__ == "__main__": main()
