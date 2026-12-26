#!/usr/bin/env python3
"""Reads the numbers of every video of the channel (GET only: it cannot change anything).

  python -I lessons/tools/reach.py OUT.json    # snapshot: channel, videos, playlist, does the key read Analytics?

Keep OUT.json out of git. Env as in youtube.py. Needs `requests`.
"""
import json, os, sys
from datetime import datetime, timezone
import requests

CHANNEL = "UCTeqEQcoghYTQMYG3J5s0hQ"
API = "https://www.googleapis.com/youtube/v3"
r = requests.post("https://oauth2.googleapis.com/token", timeout=30, data={
    "client_id": os.environ["YOUTUBE_CLIENT_ID"].strip(), "client_secret": os.environ["YOUTUBE_CLIENT_SECRET"].strip(),
    "refresh_token": os.environ["YOUTUBE_REFRESH_TOKEN_SIRAAJ"].strip(), "grant_type": "refresh_token"})
if r.status_code != 200:
    sys.exit(f"key refused ({r.status_code}): {r.json().get('error')}")
tok = r.json()
H = {"Authorization": "Bearer " + tok["access_token"]}


def get(path, **p):
    r = requests.get(f"{API}/{path}", params=p, headers=H, timeout=30)
    if r.status_code != 200:
        sys.exit(f"{path} refused ({r.status_code}): {r.text[:400]}")
    return r.json()


ch = get("channels", part="snippet,statistics,status,contentDetails,brandingSettings,topicDetails", mine="true")["items"][0]
if ch["id"] != CHANNEL:
    sys.exit("WRONG CHANNEL")
ids, page = [], None
while True:
    q = get("playlistItems", part="contentDetails", playlistId=ch["contentDetails"]["relatedPlaylists"]["uploads"],
            maxResults=50, **({"pageToken": page} if page else {}))
    ids += [i["contentDetails"]["videoId"] for i in q["items"]]
    page = q.get("nextPageToken")
    if not page:
        break
vids = []
for n in range(0, len(ids), 50):
    vids += get("videos", part="snippet,statistics,status,contentDetails,processingDetails,topicDetails",
                id=",".join(ids[n:n + 50]), maxResults=50)["items"]
a = requests.get("https://youtubeanalytics.googleapis.com/v2/reports", headers=H, timeout=30, params={
    "ids": "channel==MINE", "startDate": "2026-12-01", "endDate": "2026-12-26", "metrics": "views", "dimensions": "day"})
out = {"at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "scope": tok.get("scope"), "channel": ch, "videos": vids,
       "analytics": {"status": a.status_code, "body": a.json() if "json" in a.headers.get("content-type", "") else a.text[:300]}}
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
print(out["at"], len(vids), "videos; analytics:", a.status_code)
