#!/bin/bash
# the finished video for the owner: out/full.mp4 + a small light emblem at the top left, from the first step to the closing (owner, 2026-12-24: against copies), two passes under 50 MB
# mark.sh <from s> <to s>
set -e; cd "$(dirname "$0")"; T=$(mktemp -d); ~/lessons-venv/bin/python - "$T/m.png" <<'P'
import sys; from PIL import Image
i = Image.open("../U0.L0-intro/emblem.webp").convert("RGBA"); i = i.crop(i.getbbox()).resize((84, 86), Image.LANCZOS); i.putalpha(i.getchannel("A").point(lambda v: int(v * .5))); i.save(sys.argv[1])
P
FC="[1]format=rgba,fade=in:st=$1:d=1:alpha=1,fade=out:st=$2:d=1:alpha=1[m];[0][m]overlay=44:36:enable='between(t,$1,$2+1)':format=auto,format=yuv420p[v]"
V="-c:v libx264 -preset medium -b:v 955k -maxrate 3000k -bufsize 6000k -g 250 -passlogfile $T/p"; I="-nostdin -y -loglevel error -i out/full.mp4 -loop 1 -framerate 25 -i $T/m.png"; D=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 out/full.mp4 | tr -d ,)
ffmpeg $I -filter_complex "$FC" -map "[v]" -frames:v $D $V -pass 1 -an -f null /dev/null
ffmpeg $I -filter_complex "$FC" -map "[v]" -map 0:a -frames:v $D $V -pass 2 -c:a aac -b:a 128k -movflags +faststart out/U0.L1-al-quran.mp4; rm -r "$T"
