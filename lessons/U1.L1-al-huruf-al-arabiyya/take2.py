"""other takes of the abjad piece only (take2.py <n>) -> whole/abjad-<n>.wav, cleaned like the whole take"""
import subprocess, sys; n = sys.argv[1]; sys.argv = ["x", "script.json"]; sys.path.insert(0, "../tools"); import tts_whole as T
t = [s["narration"] for s in T.D["steps"] if s["id"] == "s12-abjad"][0]
if n == "2": t = t.replace("كَلَمُنْ", "كَلَمُـنْ")
if n == "3": t = t.replace("، ", "،\n").replace(": ", ":\n")
open(f"whole/abjad-{n}.raw", "wb").write(T.speak([t])); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", f"whole/abjad-{n}.raw", f"whole/abjad-{n}.wav"], check=True); T.clean(f"whole/abjad-{n}.wav")
