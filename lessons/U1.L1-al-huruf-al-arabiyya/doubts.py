"""the words of the abjad heard again: which spelling does the recogniser find more likely, on the whole piece (doubts.py <model> <file>)"""
import json, subprocess, sys, numpy as np
from faster_whisper import WhisperModel
from faster_whisper.tokenizer import Tokenizer
m = WhisperModel(sys.argv[1], compute_type="int8", cpu_threads=2); tk = Tokenizer(m.hf_tokenizer, m.model.is_multilingual, task="transcribe", language="ar")
x = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", sys.argv[2], "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
fe = m.feature_extractor(x)[:, :3000]; enc = m.encode(np.pad(fe, ((0, 0), (0, 3000 - fe.shape[1]))))
B = "وأما الحروف الأبجدية فتبدأ بهذه الكلمات أبجد، هوز، حطي، كلمن. ثم يختلف الترتيب. فعند المشارقة سعفص، قرشت، ثخذ، ضظغ. وعند المغاربة صعفض، قرست، ثخذ، ظغش."
sc = lambda c: float(np.log(np.array(m.model.align(enc, tk.sot_sequence, [tk.encode(" " + c)], 3000)[0].text_token_probs) + 1e-9).sum()); b = sc(B); print(sys.argv[1], "right text", round(b, 1))
for a, c in (("سعفص", "صعفص"), ("سعفص", "سعفس"), ("قرشت", "قرست"), ("ضظغ", "ضضغ"), ("ضظغ", "ظظغ"), ("صعفض", "سعفض"), ("صعفض", "صعفص"), ("قرست", "قرشت"), ("ظغش", "ضغش"), ("ظغش", "ظغس"), ("كلمن", "كلم"), ("حطي", "حتي")): print(a, "->", c, round(sc(B.replace(a, c)) - b, 1))
