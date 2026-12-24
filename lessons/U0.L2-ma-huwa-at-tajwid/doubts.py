"""is it the word of the script or the one whisper wrote? scores both texts on the same sound: doubts.py"""
import re, subprocess, numpy as np
from faster_whisper import WhisperModel
from faster_whisper.tokenizer import Tokenizer
rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
m = WhisperModel("large-v3-turbo", compute_type="int8", cpu_threads=2); tk = Tokenizer(m.hf_tokenizer, m.model.is_multilingual, task="transcribe", language="ar")
Q = {"s06-quiz-lugha-n": ["سؤال: ما معنى التجويد في اللغة؟", "سؤال: ما معل التجويد في اللغة؟"],
 "s12-tartil-n": ["ويعم الثلاثة مصطلح الترتيل، لأنه تجويد الحروف ومعرفة الوقوف، ولا غنى للقارئ عنه مهما كانت سرعة قراءته.", "ويعم الثلاثة مصطلح الترتيل، لأنه تجويد الحروف ومعرفة الوقوف، ولا غنى عنه مهما كانت سرعة قراءته.", "ويعم الثلاثة مصطلح الترتيل، لأنه تجويد الحروف ومعرفة الوقوف، ولا غنى للقارئ عنه مهما كانت سرعة القراءة.", "ويعم الثلاثة مصطلح الترتيل، لأنه تجويد الحروف ومعرفة الوقوف، ولا غنى عنه مهما كانت سرعة القراءة."],
 "s13-quiz-tadwir-x": ["التحقيق بطء، والتدوير توسط، والحدر سرعة.", "التحقيق بطء، والتدوير توسط، والحذر سرعة."],
 "s11-speeds-n": ["ثم الحدر، وهو السرعة من غير دمج للحروف.", "ثم الحذر، وهو السرعة من غير دمج للحروف."]}
for k, V in Q.items():
    x = rd(f"audio/orus-{k}.wav"); fe = m.feature_extractor(x)[:, :3000]; enc = m.encode(np.pad(fe, ((0,0),(0,3000-fe.shape[1]))))
    print(k, [w.text for w in m.transcribe(x, language="ar", beam_size=5)[0]])
    for v in V: t = tk.encode(" " + v); p = np.log(np.array(m.model.align(enc, tk.sot_sequence, [t], 3000)[0].text_token_probs) + 1e-9); print("   ", round(float(p.sum()), 1), v)
