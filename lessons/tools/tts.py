"""Voice of a lesson piece by piece: tts.py <script.json>. Skips the files that are there. One request for each piece: for a whole lesson use tts_whole.py (one or two requests, one timbre).
The same voice, style and cleaning as tts_whole.py (owner, 2026-12-25). It stops at a limit and never changes model by itself."""
import json, os, subprocess, sys
from tts_whole import speak, CLEAN, SR
for s in json.load(open(sys.argv[1]))["steps"]:
    for k, t in [("n", s["narration"])] + ([("x", s["explanation"])] if s.get("explanation") else []):
        out = f"orus-{s['id']}-{k}.wav"
        if os.path.exists(out): continue
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", CLEAN + ",silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse", "-ar", str(SR), out], input=speak([t]), check=True); print(out, flush=True)
