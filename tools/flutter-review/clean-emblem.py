import sys
import numpy as np
from PIL import Image

def _drop_specks(al):
    """Removes blobs smaller than 0.5 % of the drawing (bits of the old
    background). Labels a 4x smaller mask with a flood fill (no scipy)."""
    from collections import deque
    h, w = al.shape
    small = np.array(Image.fromarray((al > 40).astype(np.uint8) * 255).resize((w // 4, h // 4), Image.BOX)) > 20
    sh, sw = small.shape
    lab = np.zeros((sh, sw), np.int32)
    sizes = [0]
    for y in range(sh):
        for x in range(sw):
            if small[y, x] and not lab[y, x]:
                n = len(sizes); sizes.append(0)
                q = deque([(y, x)]); lab[y, x] = n
                while q:
                    cy, cx = q.popleft(); sizes[n] += 1
                    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
                        ny, nx = cy + dy, cx + dx
                        if 0 <= ny < sh and 0 <= nx < sw and small[ny, nx] and not lab[ny, nx]:
                            lab[ny, nx] = n; q.append((ny, nx))
    if len(sizes) <= 2:
        return al
    big = max(sizes)
    keep = np.isin(lab, [i for i, s in enumerate(sizes) if i and s >= big * 0.005])
    keep = np.array(Image.fromarray(keep.astype(np.uint8) * 255).resize((w, h), Image.NEAREST)) > 0
    # Grow the kept area a little so the soft edges stay.
    from PIL import ImageFilter
    keep = np.array(Image.fromarray(keep.astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(9))) > 0
    return np.where(keep, al, 0)


def clean(src, dst):
    a = np.array(Image.open(src).convert('RGBA')).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3]
    mx, mn = rgb.max(-1), rgb.min(-1)
    sat = (mx - mn) / np.maximum(mx, 1)
    bright = mx
    # Haze left by a white background: light, nearly grey, semi-transparent.
    haze = (sat < 0.30) & (bright > 140) & (al < 245)
    # Fade by how grey it is (keeps the soft edge of the gold).
    keep = np.clip((sat - 0.15) / 0.15, 0, 1)
    al = np.where(haze, al * keep, al)
    # Faint leftovers.
    al[al < 24] = 0
    al = _drop_specks(al)
    a[..., 3] = al
    im = Image.fromarray(a.astype(np.uint8), 'RGBA')
    im = im.crop(im.getbbox())
    im.save(dst)
    return im

if __name__ == '__main__':
    clean(sys.argv[1], sys.argv[2])
