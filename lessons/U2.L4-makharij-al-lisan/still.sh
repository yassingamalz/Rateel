#!/bin/bash
# still.sh <seconds...>: stills, 4 at a time (nothing is lost: errors are shown); then guarda.py
printf "%s\n" "$@" | xargs -P4 -n6 ~/lessons-venv/bin/python ../engine/run.py still 2>&1 | tail -8; ~/lessons-venv/bin/python guarda.py
