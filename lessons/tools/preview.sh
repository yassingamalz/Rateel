#!/bin/bash
# preview.sh <python> : light silent copy of the whole lesson, 10 frames a second, 960x540, to judge the movement before the voice; from the folder of the lesson. Writes out/preview.mp4
set -e; P=$1; N=16; R=$(dirname "$(readlink -f "$0")")/../engine/run.py; mkdir -p clips out
$P $R text; seq 0 $((N-1)) | xargs -P4 -I{} $P $R preview {} $N
for i in $(seq -f %02g 0 $((N-1))); do echo "file '$PWD/clips/p$i.mp4'"; done > clips/p.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i clips/p.txt -c copy -movflags +faststart out/preview.mp4; rm clips/p.txt clips/p??.mp4; ls -la out/preview.mp4
