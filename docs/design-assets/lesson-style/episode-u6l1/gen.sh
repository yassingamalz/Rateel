#!/bin/bash
# gen.sh <id> : key frame
id=$1; p=$(grep -P "^$id\t" shots.tsv | cut -f2)
[ -f kf/$id.png ] && exit
mkdir -p w/$id && cp ref/anime.jpg ref/sheet-student.png ref/sheet-teacher.png w/$id/ && cd w/$id
for n in 1 2 3; do
timeout 600 codex exec --skip-git-repo-check -s workspace-write "Generate an image using your built-in image generation tool: $p $(cat ../../STYLE.txt) Save the PNG in the current directory as $id.png. Do not write code to draw it." -i anime.jpg sheet-student.png sheet-teacher.png < /dev/null > log 2>&1
[ -f $id.png ] && break; done
ffmpeg -loglevel error -y -i $id.png -vf scale=1664:936 ../../kf/$id.png && echo ok $id || echo FAIL $id
