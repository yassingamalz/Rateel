#!/bin/bash
# gen.sh <id> "<what>" : one picture with Codex -> art/<id>.png
id=$1; cd /tmp/claude-0/s/832564142736/scratchpad/art; mkdir -p w-$id; cp style1.jpg style2.jpg w-$id/; cd w-$id
STY="STYLE: same drawing language as the attached frames (clean flat 2D anime-like illustration, crisp light side and shadow side, 4 to 6 clear tones, simple recognisable shapes, soft gradients, no black outlines, not realistic, no 3D, no photographic texture) but a COMPLETELY DIFFERENT PALETTE: deep plum and indigo #2A1B4A to #4B2A63, dusty mauve, coral #FF7A59, warm amber #FFB648, cream #FFF1DC. NO GREEN at all. ABSOLUTELY NO text, letters, numbers, logos."
timeout 420 codex exec --skip-git-repo-check -s workspace-write "Generate an image using your built-in image generation tool: $2 $STY Landscape 16:9, highest resolution available. Save the PNG in the current directory as $id.png. Do not write code to draw it." -i style1.jpg style2.jpg </dev/null >log 2>&1
[ -f $id.png ] && cp $id.png .. && echo "ok $id" || { echo "FAIL $id"; tail -c 400 log; }
