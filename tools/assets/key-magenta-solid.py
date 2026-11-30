#!/usr/bin/env python3
"""Variant of key-magenta.py for objects with large light/cream areas (screen 13 assets, 2026-11-29, critic v2).
The colour-distance key of key-magenta.py leaves light cream interiors 85-98 % opaque and shifts their colour
toward lime. Here every pixel enclosed by the object (flood fill from the border), eroded 6 px and not close to
the magenta key, keeps its ORIGINAL colour at full opacity; edges and magenta pockets are keyed as before.
usage: key-magenta-solid.py <src.png> <out.png|.webp> [<out2> ...]
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

KEY = np.array([255, 0, 255], dtype=np.float32)


def key_solid(path):
    rgb = np.asarray(Image.open(path).convert('RGB'), dtype=np.float32)
    g, b = rgb[..., 1], rgb[..., 2]
    alpha = np.clip(1 - (b - 0.85 * g) / 255.0, 0, 1)
    dist = np.linalg.norm(rgb - KEY, axis=-1)
    alpha = np.minimum(alpha, np.clip((dist - 55) / 70.0, 0, 1))
    mk = Image.fromarray(np.where(alpha > 0.5, 255, 0).astype(np.uint8), 'L')
    pad = Image.new('L', (mk.width + 2, mk.height + 2), 0)
    pad.paste(mk, (1, 1))
    ImageDraw.floodfill(pad, (0, 0), 128)
    inside = np.array(pad)[1:-1, 1:-1] != 128
    core = np.array(Image.fromarray((inside * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(13))) > 0
    # never fill magenta pockets enclosed by the object (gaps between laurel and disc)
    far = np.array(Image.fromarray(((dist > 160) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9))) > 0
    core &= far
    a = alpha[..., None]
    col = (rgb - (1 - a) * KEY) / np.maximum(a, 1e-3)
    col = np.clip(np.where(a > 0.995, rgb, col), 0, 255)
    col = np.where(core[..., None], rgb, col)
    alpha = np.where(core, 1.0, alpha)
    im = Image.fromarray(np.dstack([col, alpha * 255]).astype(np.uint8), 'RGBA')
    bb = im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
    p = 4
    im = im.crop((max(0, bb[0] - p), max(0, bb[1] - p), min(im.width, bb[2] + p), min(im.height, bb[3] + p)))
    im.thumbnail((1024, 1024), Image.LANCZOS)
    return im


if __name__ == '__main__':
    im = key_solid(sys.argv[1])
    for out in sys.argv[2:]:
        if out.endswith('.webp'):
            im.save(out, 'WEBP', quality=92, method=6)
        else:
            im.save(out, optimize=True)
        print(out, im.size)
