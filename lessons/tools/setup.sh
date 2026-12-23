#!/bin/bash
# One time per container: what the lesson engine needs (Python 3.12, Node with Playwright and Chromium are preinstalled in the cloud image).
set -e
python3 -m venv ${1:-$HOME/lessons-venv}; . ${1:-$HOME/lessons-venv}/bin/activate
pip install -q numpy opencv-python-headless scipy pillow
pip install -q faster-whisper   # only for align.py (word times of the voice)
command -v ffmpeg >/dev/null || { apt-get update -q && apt-get install -y -q ffmpeg; }
fc-list | grep -qi freeserif || { apt-get update -q && apt-get install -y -q fonts-freefont-ttf; }   # draws the question mark
echo "ok: use ${1:-$HOME/lessons-venv}/bin/python"
