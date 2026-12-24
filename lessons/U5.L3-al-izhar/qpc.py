"""Words exactly as quran.com gives them in the Mushaf spelling of the font used here (field text_qpc_hafs: head of khaa, stacked / following tanween).
Writes quran.json, the only source of the Qur'an text in lesson.py."""
import json, urllib.request
W = {"2:62": (8, 10), "13:7": (13, 15), "17:51": (15, 17), "79:12": (1, 5), "92:5": (1, 4), "1:7": (3, 3), "24:21": (1, 99), "17:33": (22, 22), "2:33": (3, 3), "9:28": (26, 28), "108:2": (3, 3), "2:276": (1, 99)}
o = {}
for k, (a, b) in W.items():
    q = urllib.request.Request(f"https://api.quran.com/api/v4/verses/by_key/{k}?words=true&word_fields=text_qpc_hafs,text_uthmani", headers={"User-Agent": "lessons"})
    o[k] = {str(w["position"]): w["text_qpc_hafs"] for w in json.load(urllib.request.urlopen(q, timeout=30))["verse"]["words"] if w["char_type_name"] == "word" and a <= w["position"] <= b}
json.dump(o, open("quran.json", "w"), ensure_ascii=False, indent=1)
for k, v in o.items(): print(k, *[f"{i}:{w}" for i, w in v.items()])
