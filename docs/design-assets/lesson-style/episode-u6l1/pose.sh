#!/bin/bash
id=$1; IFS=$'\t' read -r _ src txt < <(grep -P "^$id\t" poses.tsv)
[ -f pose/$id.png ] && exit; mkdir -p w/$id; cp kf/$src.png w/$id/src.png; cd w/$id
for n in 1 2 3; do
timeout 600 codex exec --skip-git-repo-check -s workspace-write "Edit the attached image src.png using your built-in image generation tool. This is another animation drawing of the SAME anime shot, a fraction of a second later. Keep EXACTLY the same framing, camera, crop, background painting, light, colours, line art, character design and proportions; faces stay completely blank without any features; blank surfaces stay blank; no text anywhere. Change ONLY this, with small believable movement: $txt. Landscape 16:9. Save the PNG in the current directory as $id.png. Do not write code to draw it." -i src.png < /dev/null > log 2>&1
[ -f $id.png ] && break; done
ffmpeg -loglevel error -y -i $id.png -vf scale=1664:936 ../../pose/$id.png && echo ok $id || echo FAIL $id
