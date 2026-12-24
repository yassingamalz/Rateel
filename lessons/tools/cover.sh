#!/bin/bash
# The scene of a YouTube cover, painted by ChatGPT (Codex logged in, docs/CODEX.md); about 1-2 minutes. Run it 3 times in parallel with 3 ideas.
#   tools/cover.sh out.png "the scene of the lesson in English: ONE large main object at the right, from the video"
set -e; T=$(cd "$(dirname "$0")" && pwd); O=$(realpath -m "$1"); D=$(mktemp -d); cd "$D"
timeout 500 codex exec --skip-git-repo-check -s workspace-write "$(cat "$T/cover-prompt.txt") $2 Save it as scene.png." -i "$T/cover-style.jpg" </dev/null >log 2>&1 || { tail -5 log; exit 1; }
cp scene.png "$O"; ls -l "$O"
