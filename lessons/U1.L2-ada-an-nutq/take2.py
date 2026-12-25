"""s09 ends with «أَثْ»: in the whole take the ث could hardly be heard (its hiss 30 dB under the vowel). Other takes of that sentence only: take2.py <n> -> whole/ath-<n>.clean.wav"""
import subprocess, sys; n = sys.argv[1]; sys.argv = ["x", "script.json"]; sys.path.insert(0, "../tools"); import tts_whole as T
t = {"1": "فَتَسْمَعْ: أَثْثْثْ.", "2": "فَتَسْمَعْ: أَثّْ. أَثّْ.", "3": "فَتَسْمَعُ صَوْتَ الثَّاءْ: أَثْ… ثْثْثْ."}[n]
open(f"whole/ath-{n}.raw", "wb").write(T.speak(["وَعَلَى أَطْرَافِ الثَّنَايَا يَعْتَمِدُ طَرَفُ اللِّسَانْ، " + t])); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", f"whole/ath-{n}.raw", f"whole/ath-{n}.wav"], check=True); T.clean(f"whole/ath-{n}.wav")
