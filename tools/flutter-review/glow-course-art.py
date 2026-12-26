"""Glowing line drawings of the course cards: Codex picture on pure black -> transparent webp.

python3 glow-course-art.py <folder with g<course key>.png> <out folder>
Black becomes transparent, the lines get a little bolder and a soft gold halo, the subject fills the square.
"""
import glob
import os
import re
import sys

import numpy as np
from PIL import Image, ImageFilter

src, out = sys.argv[1:3]
os.makedirs(out, exist_ok=True)
N = 420
for f in sorted(glob.glob(os.path.join(src, 'g*.png'))):
    m = re.fullmatch(r'g(\d+)\.png', os.path.basename(f))
    if not m:
        continue
    x = np.asarray(Image.open(f).convert('RGB')).astype(float) / 255
    v = x.max(2)
    ys, xs = np.where(v > .55)
    cx, cy = (xs.max() + xs.min()) / 2, (ys.max() + ys.min()) / 2
    side = max(np.ptp(xs), np.ptp(ys) * 1.05) * 1.12
    box = tuple(int(t) for t in (cx - side / 2, cy - side / 2, cx + side / 2, cy + side / 2))
    line = Image.fromarray((np.clip((v - .04) / .96, 0, 1) * 255).astype('uint8'))
    line = line.filter(ImageFilter.MaxFilter(5)).crop(box).resize((N, N), Image.LANCZOS)
    a = np.asarray(line).astype(float) / 255
    core = np.clip(a ** .85 * 1.15, 0, 1)
    halo = np.asarray(line.filter(ImageFilter.GaussianBlur(9))).astype(float) / 255
    alpha = np.clip(core + (1 - core) * np.clip(halo * 1.1, 0, .5), 0, 1)
    # gold, lighter where the line is strongest
    t = np.clip(core * 1.1 - .1, 0, 1)[..., None]
    rgb = np.array([233, 170, 52.]) * (1 - t) + np.array([255, 222, 140.]) * t
    Image.fromarray(np.dstack([rgb, alpha * 255]).round().astype('uint8'), 'RGBA').save(
        os.path.join(out, f'course_{int(m[1]):02d}.webp'), quality=86)
