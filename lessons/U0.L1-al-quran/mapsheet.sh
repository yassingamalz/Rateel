# all the pictures of the map on one page: mapsheet.sh out.jpg
P="env PYTHONPATH=../engine $HOME/lessons-venv/bin/python"; ($P story_map.py 1 2 3) & ($P story_map.py 4 5 6) & wait
~/lessons-venv/bin/python -c "
import cv2,numpy as np,sys
L=[cv2.imread(f'story/map{i}.jpg') for i in range(1,7)]; cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+2]) for i in (0,2,4)]),[1,88])" $1
