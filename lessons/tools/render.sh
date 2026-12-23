#!/bin/bash
# render.sh <python> <mF.py|mA.py> [parts] : the whole video, 4 parts at a time, from the folder of the video. About 40 minutes for 4 minutes of video on 4 cores.
set -e; P=$1; M=$2; N=${3:-32}; mkdir -p clips out stills cache
$P $M text; $P $M plan 0 1; seq 0 $((N-1)) | xargs -P4 -I{} $P $M render {} $N; $P $M assemble $N
ffmpeg -y -loglevel error -i out/full.mp4 -c:v libx264 -preset veryfast -crf 22 -maxrate 3000k -bufsize 6000k -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out/final.mp4
