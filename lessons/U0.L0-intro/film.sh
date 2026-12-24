#!/bin/bash
# the whole introduction: film.sh (about 35 minutes on 4 cores; the parts already in clips/ are kept)
P="env PYTHONPATH=../engine $HOME/lessons-venv/bin/python"; for k in 0 1 2 3; do $P film.py render $k 4 & done; wait; $P film.py assemble
ffmpeg -y -loglevel error -i out/full.mp4 -c:v libx264 -preset veryfast -crf 20 -maxrate 5000k -bufsize 10000k -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart out/final.mp4; echo FINISHED
