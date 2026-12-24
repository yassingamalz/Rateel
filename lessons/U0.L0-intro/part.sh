#!/bin/bash
# only some parts again, then the whole film: part.sh 0 1 2 22 23
P="env PYTHONPATH=../engine $HOME/lessons-venv/bin/python"; printf '%s\n' "$@" | xargs -P 4 -I{} $P film.py render {} 24; $P film.py assemble
ffmpeg -y -loglevel error -i out/full.mp4 -c:v libx264 -preset veryfast -crf 20 -maxrate 5000k -bufsize 10000k -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart out/final.mp4; echo FINISHED
