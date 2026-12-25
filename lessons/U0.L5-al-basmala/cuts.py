"""energy (every .1 s) of the pieces of al-Husary, and each cut transcribed alone as it will be heard: python cuts.py [energy]"""
import subprocess, sys, numpy as np
CUT = {"009001": (0, 21.76), "041047": (0, 6.9), "112004": (0, 8.45), "001001": (0, 7.83), "113001": (0, 6.4)}
rd = lambda f, a, b, af="anull": np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-ss", str(a), "-to", str(b), "-i", f"audio/husary-{f}.mp3", "-ac", "1", "-ar", "16000", "-af", af, "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
if sys.argv[1:] == ["energy"]:
    for f, (a, b) in CUT.items(): x = rd(f, a, b); e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(1600) / 1600, "same")[::1600]) + 1e-6); print(f, " ".join(f"{a + i * .1:.1f}:{v:.0f}" for i, v in enumerate(e)))
else:
    from faster_whisper import WhisperModel
    m = WhisperModel("large-v3-turbo", compute_type="int8", cpu_threads=3); z = np.zeros(8000, np.float32)
    for f, (a, b) in CUT.items(): x = np.concatenate([z, rd(f, a, b, "afade=t=in:d=0.04"), z]); s = list(m.transcribe(x, language="ar", beam_size=5, word_timestamps=True)[0]); print(f, [(w.word, round(w.start - .5 + a, 2), round(w.end - .5 + a, 2)) for q in s for w in q.words])
