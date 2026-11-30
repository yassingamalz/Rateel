"""Owner's one-colour PNG icons (ChatGPT, 2026-11-30) -> clean white glyphs for tinting.
Removes the faint haze around the shapes, keeps the big parts, trims, squares, 256 px lossless WebP.
Usage: python3 flat-icons.py SRC_DIR OUT_DIR [SHEET.png]"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

src, out = sys.argv[1], sys.argv[2]
names = ['coin_star', 'star', 'book', 'rosette', 'flame']
sheet = Image.new('RGB', (len(names) * 300, 600))
for i, n in enumerate(names):
    a = np.array(Image.open(f'{src}/{n}_src.png').convert('RGBA')).astype(float)[..., 3]
    al = np.clip((a - 70) / 130, 0, 1)
    lab, k = ndimage.label(al > 0.5)
    sizes = ndimage.sum(np.ones_like(al), lab, range(1, k + 1))
    keep = np.isin(lab, [j + 1 for j, s in enumerate(sizes) if s > 2000])
    al = al * ndimage.binary_dilation(keep, iterations=3)
    ys, xs = np.where(al > 0)
    al = al[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    h, w = al.shape
    S = max(h, w)
    sq = np.zeros((S, S))
    sq[(S - h) // 2:(S - h) // 2 + h, (S - w) // 2:(S - w) // 2 + w] = al
    rgba = np.zeros((S, S, 4), np.uint8)
    rgba[..., :3] = 255
    rgba[..., 3] = (sq * 255).astype(np.uint8)
    im = Image.fromarray(rgba).resize((256, 256), Image.LANCZOS)
    im.save(f'{out}/{n}.webp', lossless=True)
    print(n, (w, h), '->', im.size)
    for j, (bg, col) in enumerate([((11, 51, 37), (242, 194, 78)), ((251, 243, 230), (138, 95, 60))]):
        tile = Image.new('RGB', (300, 300), bg)
        tile.paste(Image.new('RGB', (256, 256), col), (22, 22), im.split()[3])
        sheet.paste(tile, (i * 300, j * 300))
if len(sys.argv) > 3:
    sheet.save(sys.argv[3])
