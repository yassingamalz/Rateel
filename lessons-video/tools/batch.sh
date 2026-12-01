#!/bin/bash
# Audio + video for every valid script without an up-to-date video. Usage: tools/batch.sh [parallel=3]
cd "$(dirname "$0")/.." || exit 1
P=${1:-3}
one() {
  id=$1; j=content/$id.json; v=videos/$id.mp4
  [ -f "$v" ] && [ "$v" -nt "$j" ] && return 0
  python3 tools/validate.py "$j" > logs/$id.log 2>&1 || { echo "INVALID $id"; return 0; }
  python3 tools/audio.py "$id" >> logs/$id.log 2>&1 || { echo "AUDIO FAIL $id"; return 0; }
  python3 engine/render.py "$id" >> logs/$id.log 2>&1 && echo "DONE $id" || echo "RENDER FAIL $id"
}
export -f one
mkdir -p logs videos
shift; { if [ $# -gt 0 ]; then printf "%s\n" "$@"; else ls content/*.json | xargs -n1 basename | sed "s/\.json$//"; fi; } | xargs -P "$P" -I{} bash -c 'one {}'
