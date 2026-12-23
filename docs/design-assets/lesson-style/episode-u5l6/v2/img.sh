#!/bin/bash
# img.sh <id> <bg|obj> "<scene>" [base img id, attached as base.png]
id=$1; k=$2; mkdir -p w/$id; R=""; [ -n "$4" ] && cp img/$4.png w/$id/base.png && R="-i base.png"; cd w/$id
STY="Style: premium soft 3D animated-film look, like a hand-made miniature world: rounded sculpted volumes, gentle bevels, fine velvety and painterly texture, warm golden light with soft shadows, deep night greens and emerald, touches of warm gold and cream; calm, reverent, poetic. No harsh gloss, no plastic, not photographic. ABSOLUTELY NO text, letters, calligraphy, numbers, logos. NO people unless requested."
BG="This is a BACKDROP: very rich in detail toward the sides, the bottom and in depth (several clear planes: near, middle, far), but the central upper area stays calm, darker and low in contrast, because large golden letters will be placed there."
[ $k = obj ] && BG="The subject is isolated, complete, centred with a wide margin, on a perfectly flat uniform pure magenta #FF00FF background; no shadow or glow on the background, crisp edges, no magenta or pink in the subject."
for n in 1 2 3; do timeout 540 codex exec --skip-git-repo-check -s workspace-write "Generate an image using your built-in image generation tool. $3 $BG $STY Landscape 16:9, highest resolution available. Save the PNG in the current directory as $id.png. Do not write code to draw it." $R </dev/null >log 2>&1; [ -f $id.png ] && break; done
[ -f $id.png ] && cp $id.png ../../img/ && echo ok $id || echo FAIL $id
