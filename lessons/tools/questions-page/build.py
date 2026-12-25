"""The questions of a lesson for the owner, as a page to answer on (owner, 2026-12-24: never in the chat).
    python3 ../tools/questions-page/build.py            from the folder of the lesson; reads questions/questions.json, writes out/questions/ (index.html, img/)
questions.json = {"title", "rounds": [the open round first, then the old ones]}; round = {"id", "name", "intro", "q": [question]};
question = {"id", "t": question, "p": [[picture of the lesson, caption]], "s": a sound to hear (mp3, optional), "c": what happens, "w": why it matters, "o": [answers], "r": index of the advised one, "end": true for the final ok}
Publish out/questions with publish_files, declare {"db": {}}; answers are read with db_get answers/<round id>. New round = same page, new round first: ids of old rounds never change."""
import json, os, shutil, subprocess
D = json.load(open("questions/questions.json")); O = "out/questions"; shutil.rmtree(O, 1); os.makedirs(O + "/img")
for r in D["rounds"]:
    for q in r["q"]:
        if q.get("s"): shutil.copy(q["s"], f"{O}/img/"); q["s"] = "img/" + os.path.basename(q["s"])
        assert q.get("end") or 0 <= q["r"] < len(q["o"])
        for p in q.get("p", []): n = "img/" + os.path.basename(p[0]); subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", p[0], "-vf", "scale=1440:-2", "-q:v", "4", f"{O}/{n}"], check=True); p[0] = n
t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tpl.html")).read()
open(O + "/index.html", "w").write(t.replace("/*TITLE*/", D["title"]).replace("/*DATA*/", json.dumps(D["rounds"], ensure_ascii=False).replace("<", "\\u003c"))); print(os.listdir(O + "/img"))
