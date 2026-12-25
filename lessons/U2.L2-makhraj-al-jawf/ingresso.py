"""the entrance and the way down to the channel, with its sounds (clips/c0..3.mp4, made of `run.py render i 4`) -> out/ingresso.mp4"""
import os, subprocess, sys; sys.path[:0] = [os.getcwd(), "../engine"]
import core as E
L = E.load(); T = E.TOTAL; A = [a for a in E.AU if a[2] != "voice"] + [(L.D - .5 + 38 * k, "audio/night.wav", "0.5", None) for k in range(1)] + [(L.D + 7., "audio/water.wav", "0.35", None)]; i, f = [], []
open("clips/l.txt", "w").write("".join(f"file c{k}.mp4\n" for k in range(4)))
for n, (t, p, g, tr) in enumerate(A): i += ["-i", E.path(p)]; f.append(f"[{n + 1}:a]aresample=48000,aformat=channel_layouts=stereo," + (f"atrim={tr[0]}:{tr[1]},asetpts=PTS-STARTPTS," if tr else "") + ("afade=t=in:d=2," if "water" in p or "night" in p else "") + f"volume={g},adelay={int(t * 1000)}:all=1[a{n}]")
subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "concat", "-i", "clips/l.txt"] + i + ["-filter_complex", ";".join(f) + ";" + "".join(f"[a{n}]" for n in range(len(A))) + f"amix=inputs={len(A)}:normalize=0,afade=t=out:st={T - 1.2:.2f}:d=1.2,alimiter=limit=0.8:level=false,apad[o]", "-map", "0:v", "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", str(T), "out/ingresso.mp4"], check=True); print(round(L.D, 2), T, [(round(a[0], 2), os.path.basename(a[1])) for a in A])
