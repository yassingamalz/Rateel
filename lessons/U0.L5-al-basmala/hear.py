"""al-Husary and the narrator as they are heard in the finished video: each recitation cut out of out/full.mp4 and transcribed alone"""
import os, subprocess, sys, numpy as np; sys.path[:0] = [os.getcwd(), "../engine"]; import core as E
from faster_whisper import WhisperModel
L = E.load(); m = WhisperModel("large-v3-turbo", compute_type="int8", cpu_threads=4)
for t, f, g, tr in E.AU:
    if "husary" not in f: continue
    d = tr[1] - tr[0]; x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", f"{t - .4:.2f}", "-t", f"{d + .8:.2f}", "-i", "out/full.mp4", "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); db = lambda v: 20 * np.log10(np.sqrt((v ** 2).mean()) + 1e-9)
    print(f"{int(t // 60)}:{t % 60:04.1f}", f[13:19], "before %.0f dB, voice %.0f, after %.0f" % (db(x[:5600]), db(x[6400:-6400]), db(x[-4800:])), " ".join(s.text for s in m.transcribe(x, language="ar", beam_size=5)[0]), flush=True)
