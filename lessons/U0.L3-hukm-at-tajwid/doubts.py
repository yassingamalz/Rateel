"""is it the word of the script or the one whisper wrote? scores both texts on the same sound"""
import subprocess, sys, numpy as np
from faster_whisper import WhisperModel
from faster_whisper.tokenizer import Tokenizer
rd = lambda f: np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
m = WhisperModel("large-v3-turbo", compute_type="int8", cpu_threads=2); tk = Tokenizer(m.hf_tokenizer, m.model.is_multilingual, task="transcribe", language="ar")
Q = {"s14-mawazin-n": (4.9, 10.6, ["وفي تطويل المدود والغنن، يلتزم القارئ موازين الأئمة.", "وفي تطويل المدود والغنى، يلتزم القارئ موازين الأئمة."]),
 "s16-summary-n": (13., 19.6, ["ثانيا، المخارج والصفات التي تغير الحرف: الالتزام بها واجب.", "ثانيا، المحارج والصفات التي تغير الحرف: الالتزام بها واجب."]),
 "s09-ta-tah-n": (0, 7.1, ["ومن ذلك ترقيق الطاء حتى تصير تاء، أو تفخيم التاء حتى تصير طاء.", "ومن ذلك ترقيق الطائي حتى تصير تاء، أو تفخيم التائي حتى تصير طاء.", "ومن ذلك ترقيق التاء حتى تصير تاء، أو تفخيم التاء حتى تصير تاء."]),
 "s10-tazyini-n": (5.3, 11.8, ["كترقيق الراء المفتوحة والمضمومة، وعدم تبيين الهمس والتفشي.", "كترقيق الراء المفتوحة والمضمومة، وعدم تبين الهمس والتفشي."])}
for k, (a, b, V) in Q.items():
    x = rd(f"audio/orus-{k}.wav")[int(a * 16000):int(b * 16000)]; fe = m.feature_extractor(x)[:, :3000]; enc = m.encode(np.pad(fe, ((0,0),(0,3000-fe.shape[1]))))
    print(k, [w.text for w in m.transcribe(x, language="ar", beam_size=5)[0]])
    for v in V: t = tk.encode(" " + v); p = np.log(np.array(m.model.align(enc, tk.sot_sequence, [t], 3000)[0].text_token_probs) + 1e-9); print("   ", round(float(p.sum()), 1), v)
