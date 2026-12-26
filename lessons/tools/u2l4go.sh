#!/bin/bash
# u2l4go.sh <work folder>: all the paintings of U2.L4 at once (places: bg.sh; things: el.sh; two mouths from the front)
T=$(cd "$(dirname "$0")"; pwd); mkdir -p "$1"; cd "$1"; cp $T/../U2.L1-al-makharij-al-khamsa/story/$(ls $T/../U2.L1-al-makharij-al-khamsa/story | grep -m1 valle) style.jpg; cp $T/../U2.L3-makharij-al-halq/story/1-valle.jpg look.jpg; cp style.jpg scene.jpg; mkdir -p base; ~/lessons-venv/bin/python -c "
import cv2;a=cv2.imread('$T/../engine/img/head/lingua.png',-1);cv2.imwrite('base/lingua.png',cv2.rotate(a[...,:3]*(a[...,3:]>128)+(a[...,3:]<=128)*[255,0,255],cv2.ROTATE_90_COUNTERCLOCKWISE))"
bash $T/bg.sh $T/u2l4bg.list & while IFS='|' read -r id b what; do if [ $b = - ]; then bash $T/el.sh $id - "$what" & else mkdir -p w/e-$id el; cp base/$b.png w/e-$id/guide.png; (bash $T/el.sh $id - "guide.png gives ONLY the outline and the direction. $what") & fi; done < $T/u2l4.list; wait
