#!/usr/bin/env python3
"""Upload a finished lesson to the owner's YouTube channel (سراج الأحاديث, @siraajalahadith).

  python -I lessons/tools/youtube.py check                          # which channel the key opens (reads only)
  python -I lessons/tools/youtube.py plan   U0.L0-intro VIDEO.mp4   # texts, cover, playlist, limits (no network)
  python -I lessons/tools/youtube.py upload U0.L0-intro VIDEO.mp4   # private video + cover + playlist
  python -I lessons/tools/youtube.py renew  U0.L3-... VIDEO.mp4     # a new version of a PRIVATE video: new link, takes its place in the playlist; the old one is kept, private, without its hour of release; then `schedule` again
  python -I lessons/tools/youtube.py publish U0.L0-intro            # makes the uploaded video public
  python -I lessons/tools/youtube.py schedule U1.L2-... 2026-12-28T16:00:00Z   # YouTube itself makes the uploaded private video public at that time (UTC); run again to move it
  python -I lessons/tools/youtube.py title   U0.L3-...              # puts the title of the sheet on the video already uploaded, nothing else
  python -I lessons/tools/youtube.py comment U0.L0-intro            # first comment of the sheet, once the video is public

Texts from <lesson>/youtube.md, cover from <lesson>/cover.jpg. Every write first checks that the key is for CHANNEL.
Finished steps are kept in lessons/youtube.json, so running `upload` again goes on and never uploads twice.
Upload and publish only after the owner's yes. The first comment is written by `comment`, pinned by hand (no API for it).
Env: YOUTUBE_CLIENT_ID, YOUTUBE_CLIENT_SECRET, YOUTUBE_REFRESH_TOKEN_SIRAAJ (never printed). Needs `requests`.
"""
import json, os, re, sys, time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "youtube.json"
CHANNEL = "UCTeqEQcoghYTQMYG3J5s0hQ"
API = "https://www.googleapis.com/youtube/v3"
UP = "https://www.googleapis.com/upload/youtube/v3"
CHUNK = 8 << 20
PLAYLIST_TEXT = ("دورة «رَتِّلْ» لتعلّم التجويد من الصفر، خطوة بخطوة وبالترتيب.\n"
                 "جميع الدروس برواية حفص عن عاصم.")


def ok(r, what):
    if r.status_code not in (200, 201, 204):
        sys.exit(f"{what} refused ({r.status_code}): {r.text[:500]}")
    return r


def login():
    names = ("YOUTUBE_CLIENT_ID", "YOUTUBE_CLIENT_SECRET", "YOUTUBE_REFRESH_TOKEN_SIRAAJ")
    miss = [n for n in names if not os.environ.get(n, "").strip()]
    if miss:
        sys.exit("missing variables: " + ", ".join(miss))
    cid, sec, tok = (os.environ[n].strip() for n in names)
    r = ok(requests.post("https://oauth2.googleapis.com/token", timeout=30, data={
        "client_id": cid, "client_secret": sec, "refresh_token": tok, "grant_type": "refresh_token"}), "key")
    h = {"Authorization": "Bearer " + r.json()["access_token"]}
    items = ok(requests.get(f"{API}/channels", params={"part": "snippet", "mine": "true"}, headers=h, timeout=30),
               "channel").json().get("items") or []
    got = items[0]["id"] if items else None
    if got != CHANNEL:
        sys.exit(f"WRONG CHANNEL: the key is for {items[0]['snippet']['title'] if items else 'no channel'} ({got}); nothing written")
    print("channel ok:", items[0]["snippet"]["title"])
    return h


def sheet(lesson):
    t = (ROOT / lesson / "youtube.md").read_text()

    def block(name):
        m = re.search(rf"^## {name}.*?^```\n(.*?)\n```", t, re.S | re.M)
        return m.group(1).strip() if m else sys.exit(f"{lesson}/youtube.md: no block «{name}»")
    m = re.search(r"Playlist «(.+?)», position (\d+)", t)
    s = {"title": block("Title"), "description": block("Description"),
         "tags": [x.strip() for x in block("Tags").split(",") if x.strip()],
         "playlist": m.group(1), "position": int(m.group(2)) - 1}
    bad = []
    if len(s["title"]) > 100: bad.append("title over 100 letters")
    if len(s["description"].encode()) > 5000: bad.append("description over 5000 bytes")
    if sum(len(x) + 2 * (" " in x) for x in s["tags"]) + len(s["tags"]) - 1 > 500: bad.append("tags over 500 letters")
    if re.search(r"[<>]", s["title"] + s["description"]): bad.append("< or > in the texts")
    if "حفص عن عاصم" not in s["description"]: bad.append("the description does not say «حفص عن عاصم» (owner, 2026-12-24)")
    if not (ROOT / lesson / "cover.jpg").is_file(): bad.append("no cover.jpg")
    if bad:
        sys.exit(f"{lesson}: " + "; ".join(bad))
    return s


def load():
    return json.loads(STATE.read_text()) if STATE.is_file() else {}


def save(st):
    STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1) + "\n")


def send(h, s, f):
    size = f.stat().st_size
    body = {"snippet": {"title": s["title"], "description": s["description"], "tags": s["tags"], "categoryId": "27",
                        "defaultLanguage": "ar", "defaultAudioLanguage": "ar"},
            "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False,
                       "embeddable": True}}
    r = ok(requests.post(f"{UP}/videos", params={"uploadType": "resumable", "part": "snippet,status"}, json=body, timeout=60,
                         headers={**h, "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)}), "upload")
    loc, sent, fails = r.headers["Location"], 0, 0
    with open(f, "rb") as fh:
        while True:
            fh.seek(sent)
            data = fh.read(CHUNK)
            try:
                r = requests.put(loc, data=data, timeout=300,
                                 headers={**h, "Content-Range": f"bytes {sent}-{sent + len(data) - 1}/{size}"})
                if r.status_code >= 500:
                    raise requests.RequestException(r.status_code)
            except requests.RequestException:
                fails += 1
                if fails > 5:
                    sys.exit("upload interrupted: look in Studio before trying again")
                time.sleep(2 ** fails)
                r = requests.put(loc, headers={**h, "Content-Range": f"bytes */{size}"}, timeout=60)  # where are we?
            if r.status_code in (200, 201):
                return r.json()["id"]
            if r.status_code != 308:
                sys.exit(f"upload failed ({r.status_code}): {r.text[:500]}")
            rng = r.headers.get("Range")
            sent = int(rng.split("-")[1]) + 1 if rng else 0
            print(f"  {sent / size:.0%}", flush=True)


def playlist(h, name):
    token = None
    while True:
        r = ok(requests.get(f"{API}/playlists", headers=h, timeout=30, params={
            "part": "snippet", "mine": "true", "maxResults": 50, "pageToken": token}), "playlists").json()
        for p in r.get("items", []):
            if p["snippet"]["title"].strip() == name:
                return p["id"]
        token = r.get("nextPageToken")
        if not token:
            break
    r = ok(requests.post(f"{API}/playlists", params={"part": "snippet,status"}, headers=h, timeout=30, json={
        "snippet": {"title": name, "description": PLAYLIST_TEXT, "defaultLanguage": "ar"},
        "status": {"privacyStatus": "public"}}), "new playlist")
    print("playlist made:", name)
    return r.json()["id"]


def main():
    a = sys.argv[1:]
    if a == ["check"]:
        login()
        return
    if len(a) == 3 and a[0] in ("plan", "upload", "renew"):
        cmd, lesson, f = a[0], a[1].strip("/"), Path(a[2])
        s = sheet(lesson)
        if not f.is_file():
            sys.exit(f"no video {f}")
        if cmd == "plan":
            print(f"{s['title']}\n\n{s['description']}\n\ntags: {', '.join(s['tags'])}\nplaylist: {s['playlist']}, position "
                  f"{s['position'] + 1}\n  {PLAYLIST_TEXT}\nvideo: {f.name}, {f.stat().st_size} bytes; first private")
            return
        h, st = login(), load()
        e = st.setdefault(lesson, {})
        if cmd == "renew" and "video" in e and not e.get("renewing"):
            v = ok(requests.get(f"{API}/videos", params={"part": "status", "id": e["video"]}, headers=h, timeout=30), "old video").json()["items"]
            if v and v[0]["status"]["privacyStatus"] != "private":
                sys.exit("the video on YouTube is not private: the owner decides first")
            st[lesson] = e = {"old": e.get("old", []) + [e["video"]], "renewing": True}  # upload goes on as for a new one
            save(st)
        if "video" not in e:
            e["video"] = send(h, s, f)
            save(st)
        if not e.get("cover"):
            ok(requests.post(f"{UP}/thumbnails/set", params={"videoId": e["video"]}, timeout=120,
                             headers={**h, "Content-Type": "image/jpeg"}, data=(ROOT / lesson / "cover.jpg").read_bytes()), "cover")
            e["cover"] = True
            save(st)
        if not e.get("playlist"):
            pid = playlist(h, s["playlist"])
            # position among the lessons already there: they come in the order of the course
            before = sum(1 for k, v in st.items() if k != lesson and v.get("playlist") == pid and sheet(k)["position"] < s["position"])
            ok(requests.post(f"{API}/playlistItems", params={"part": "snippet"}, headers=h, timeout=30, json={"snippet": {
                "playlistId": pid, "position": before,
                "resourceId": {"kind": "youtube#video", "videoId": e["video"]}}}), "playlist item")
            e["playlist"] = pid
            save(st)
        if e.get("renewing"):
            for old in e["old"]:   # only its place in the playlist: the old video itself is not deleted
                w = ok(requests.get(f"{API}/videos", params={"part": "status", "id": old}, headers=h, timeout=30), "old status").json()["items"]
                if w and w[0]["status"].get("publishAt"):   # or it would come out too, at its old time
                    now = ok(requests.put(f"{API}/videos", params={"part": "status"}, headers=h, timeout=30, json={
                        "id": old, "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False,
                                              "embeddable": True, "publicStatsViewable": True}}), "old time off").json()["status"]
                    print("old video", old, now["privacyStatus"], "time:", now.get("publishAt", "none"))
                q = ok(requests.get(f"{API}/playlistItems", headers=h, timeout=30, params={
                    "part": "id", "playlistId": e["playlist"], "videoId": old}), "old item").json().get("items", [])
                for i in q:
                    ok(requests.delete(f"{API}/playlistItems", params={"id": i["id"]}, headers=h, timeout=30), "old item out")
            del e["renewing"]
            save(st)
        print(f"private: https://youtu.be/{e['video']}")
    elif len(a) == 2 and a[0] == "publish":
        st, lesson = load(), a[1].strip("/")
        if "video" not in st.get(lesson, {}):
            sys.exit(f"{lesson}: not uploaded")
        h = login()
        r = ok(requests.put(f"{API}/videos", params={"part": "status"}, headers=h, timeout=30, json={
            "id": st[lesson]["video"], "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False,
                                                  "containsSyntheticMedia": False, "embeddable": True,
                                                  # an update resets what it leaves out: without this the statistics get hidden
                                                  "publicStatsViewable": True}}), "publish")
        print(r.json()["status"]["privacyStatus"], f"https://youtu.be/{st[lesson]['video']}")
    elif len(a) == 3 and a[0] == "schedule":
        from datetime import datetime, timezone
        st, lesson, when = load(), a[1].strip("/"), a[2]
        if "video" not in st.get(lesson, {}):
            sys.exit(f"{lesson}: not uploaded")
        if not when.endswith("Z") or datetime.fromisoformat(when.replace("Z", "+00:00")) <= datetime.now(timezone.utc):
            sys.exit("the time must be in the future and in UTC, like 2026-12-28T16:00:00Z")
        h, v = login(), st[lesson]["video"]
        now = ok(requests.get(f"{API}/videos", params={"part": "status", "id": v}, headers=h, timeout=30), "video").json()["items"][0]["status"]
        if now["privacyStatus"] != "private":
            sys.exit("the video is not private: it cannot be scheduled")
        r = ok(requests.put(f"{API}/videos", params={"part": "status"}, headers=h, timeout=30, json={
            "id": v, "status": {"privacyStatus": "private", "publishAt": when, "selfDeclaredMadeForKids": False,
                                "containsSyntheticMedia": False, "embeddable": True, "publicStatsViewable": True}}), "schedule").json()["status"]
        if not r.get("publishAt"):
            sys.exit("YouTube did not keep the time: look in Studio")
        st[lesson]["scheduled"] = r["publishAt"]
        save(st)
        print(r["privacyStatus"], "until", r["publishAt"], f"https://youtu.be/{v}")
    elif len(a) == 2 and a[0] == "comment":
        st, lesson = load(), a[1].strip("/")
        e = st.get(lesson, {})
        if "video" not in e:
            sys.exit(f"{lesson}: not uploaded")
        if e.get("comment"):
            print("already there")
            return
        m = re.search(r"^## First comment.*?^```\n(.*?)\n```", (ROOT / lesson / "youtube.md").read_text(), re.S | re.M)
        if not m:
            sys.exit(f"{lesson}/youtube.md: no first comment")
        h = login()
        r = ok(requests.post(f"{API}/commentThreads", params={"part": "snippet"}, headers=h, timeout=30, json={"snippet": {
            "videoId": e["video"], "topLevelComment": {"snippet": {"textOriginal": m.group(1).strip()}}}}), "comment")
        e["comment"] = r.json()["id"]
        save(st)
        print("comment written:", m.group(1).strip())
    elif len(a) == 2 and a[0] == "title":
        st, lesson = load(), a[1].strip("/")
        if "video" not in st.get(lesson, {}):
            sys.exit(f"{lesson}: not uploaded")
        s, h, v = sheet(lesson), login(), st[lesson]["video"]
        old = ok(requests.get(f"{API}/videos", params={"part": "snippet", "id": v}, headers=h, timeout=30), "video").json()["items"][0]["snippet"]
        # an update resets what it leaves out: everything else goes back as it was
        keep = {k: old[k] for k in ("description", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage") if k in old}
        now = ok(requests.put(f"{API}/videos", params={"part": "snippet"}, headers=h, timeout=30,
                              json={"id": v, "snippet": {**keep, "title": s["title"]}}), "title").json()["snippet"]
        lost = [k for k in keep if (sorted(now.get(k, [])) != sorted(keep[k]) if k == "tags" else now.get(k) != keep[k])]
        print(old["title"], "->", now["title"], "| CHANGED TOO: " + ", ".join(lost) if lost else "| the rest as before")
    else:
        sys.exit(__doc__)


main()
