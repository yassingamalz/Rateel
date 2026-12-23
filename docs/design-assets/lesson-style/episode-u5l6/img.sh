#!/bin/bash
id=$1; shift; mkdir -p w/$id; cp ref/persona-approved-faceless.jpg w/$id/ref.jpg; [ -n "$3" ] && cp img/$3.png w/$id/base.png; cd w/$id
STY="Style: the same stylized flat 2D illustration as the attached reference ref.jpg (clean shapes, soft grain texture, deep night greens, warm gold and cream as light, calm and reverent, not realistic, not 3D, no outlines in black). ABSOLUTELY NO text, letters, calligraphy, numbers or logos."
BG="The subject is isolated, complete and centred with a wide margin on a perfectly flat uniform pure $2 background, no shadow on the background, no glow around it, crisp edges."
[ "$2" = none ] && BG=""
R="-i ref.jpg"; [ -f base.png ] && R="$R -i base.png"
for n in 1 2 3; do timeout 600 codex exec --skip-git-repo-check -s workspace-write "Generate an image using your built-in image generation tool. $1 $BG $STY Landscape 16:9. Save the PNG in the current directory as $id.png. Do not write code to draw it." $R </dev/null >log 2>&1; [ -f $id.png ] && break; done
cp $id.png ../../img/ && echo ok $id || echo FAIL $id
