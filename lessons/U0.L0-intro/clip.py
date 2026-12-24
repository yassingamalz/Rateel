"""A short piece in movement for the owner: clip.py <part> <parts>"""
import sys; k, n = int(sys.argv[1]), int(sys.argv[2]); sys.argv = ["story.py"]
from story import *
import subprocess
D = 12.; N = int(D * 25); A, B, C_ = (2550, 1410, .355), (POS[5][0], POS[5][1] + 40, 1.0), (POS[6][0], POS[6][1] + 40, 1.0); mix = lambda a, b, e: tuple(x * (1 - e) + y * e for x, y in zip(a, b))
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "25", "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-threads", "1", "-pix_fmt", "yuv420p", f"clips/m{k}.mp4"], stdin=subprocess.PIPE); cv2.setNumThreads(1); ez = WO.ez
for f in range(N * k // n, N * (k + 1) // n):
    t = f / 25; cam = mix(mix(A, B, ez((t - .8) / 3.2)), C_, ez((t - 6.8) / 2.6)); M.draw(o, cam, t, 4.2 + 1.25 * ez((t - 1.2) / 3) + 1.1 * ez((t - 6.2) / 3.4))
    for j, t0, t1 in ((5, 3.9, 6.4), (6, 9.3, 99)):
        a = ez((t - t0) / .7) * (1 - ez((t - t1) / .5))
        if a > .01: M.name(o, f"n{j}", 960 + (POS[j][0] - cam[0]) * cam[2], 955 + 40 * (1 - ez((t - t0) / .9)), t, 130, a)
    p.stdin.write(np.uint8(np.clip(o, 0, 1) * 255).tobytes())
p.stdin.close(); p.wait()
