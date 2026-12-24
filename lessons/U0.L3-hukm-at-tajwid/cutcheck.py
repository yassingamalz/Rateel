"""the two cuts of al-Husary alone, as they will be heard, transcribed"""
import subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("large-v3-turbo", compute_type="int8", cpu_threads=3)
for f, a, b in (("002049", 9.39, 13.55), ("002054", 28.87, 31.75)):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", str(a), "-to", str(b), "-i", f"audio/husary-{f}.mp3", "-ac", "1", "-ar", "16000", "-af", "afade=t=in:d=0.04", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); x = np.concatenate([np.zeros(8000, np.float32), x, np.zeros(8000, np.float32)])
    print(f, [w.text for w in m.transcribe(x, language="ar", beam_size=5)[0]])
