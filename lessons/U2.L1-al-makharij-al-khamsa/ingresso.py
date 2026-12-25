"""the entrance alone with its sounds (clips/entry.mp4, made of `run.py part`) -> out/ingresso.mp4"""
import os, subprocess, sys; sys.path[:0] = [os.getcwd(), "../engine"]
import core as E
L = E.load(); T = 13.6; A = [a for a in E.AU if a[0] < T and a[2] != "voice"]; i, f = [], []
for n, (t, p, g, tr) in enumerate(A): i += ["-i", E.path(p)]; f.append(f"[{n + 1}:a]aresample=48000,aformat=channel_layouts=stereo," + (f"atrim={tr[0]}:{tr[1]},asetpts=PTS-STARTPTS," if tr else "") + f"volume={g},adelay={int(t * 1000)}:all=1[a{n}]")
subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", "clips/entry.mp4"] + i + ["-filter_complex", ";".join(f) + ";" + "".join(f"[a{n}]" for n in range(len(A))) + f"amix=inputs={len(A)}:normalize=0,afade=t=out:st={T - .8:.2f}:d=0.8,alimiter=limit=0.8:level=false,apad[o]", "-map", "0:v", "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", str(T), "out/ingresso.mp4"], check=True); print([(round(a[0], 2), os.path.basename(a[1])) for a in A])
