"""A short film with its sound out of a lesson, to show one passage: first  run.py part <name> <from> <to>  (seconds), then  clip.py <out.mp4> <from> <to> <name> [<name2> ...].  Also lists jumps between frames."""
import subprocess, sys, numpy as np; sys.path[:0] = ["../engine", "."]; OUT, A0, A1, *N = sys.argv[1:]; A0, A1 = float(A0), float(A1); sys.argv = ["x"]
import core as E
E.load(); ins, fl = [], []; D = A1 - A0; A = [q for q in E.AU if q[0] < A1]
for i, (t, a, g, tr) in enumerate(A):
    ins += ["-i", E.path(a)]; v = "loudnorm=I=-17:TP=-2:LRA=9,aresample=48000," if g == "voice" else f"volume={g},"; at = f"atrim={tr[0]:.3f}:{tr[1]:.3f},asetpts=PTS-STARTPTS," if tr else ""; fl.append(f"[{i + 1}:a]aresample=48000,aformat=channel_layouts=stereo,{at}{v}adelay={int(t * 1000)}:all=1[a{i}]")
fl.append("".join(f"[a{i}]" for i in range(len(A))) + f"amix=inputs={len(A)}:normalize=0:duration=longest,alimiter=limit=0.8:level=false,atrim={A0}:{A1},asetpts=PTS-STARTPTS,afade=t=out:st={D - .5:.3f}:d=0.5[o]"); open("clips/pl.txt", "w").write("".join(f"file '{n}.mp4'\n" for n in N))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "clips/pl.txt"] + ins + ["-filter_complex", ";".join(fl), "-map", "0:v", "-map", "[o]", "-t", str(D), "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
b = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", OUT, "-vf", "scale=480:270", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout; a = np.frombuffer(b, np.uint8).reshape(-1, 270, 480).astype(float); d = [abs(x - y).mean() for x, y in zip(a, a[1:])]
print(len(a), "frames | jumps", [(round(A0 + (i + 1) / 25, 2), round(d[i], 1)) for i in range(2, len(d) - 2) if d[i] > 1.8 * max(np.median(d[max(0, i - 4):i + 5]), .6)])
