#!/usr/bin/env python3
"""«نور الاستمرار» (the light of consistency, owner 2026-12-02) and level-up assets: the owner's ChatGPT images on
magenta in `docs/design-assets/streak-light/` → keyed, trimmed WebP in `app_flutter/assets/ui/streak/`.
Sheets are split on an even grid (stars 5×1, icons 4×3). Keyer: `key-magenta.py`."""
import importlib.util, os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
spec = importlib.util.spec_from_file_location('km', os.path.join(HERE, 'key-magenta.py'))
km = importlib.util.module_from_spec(spec); spec.loader.exec_module(km)
SRC = os.path.join(ROOT, 'docs/design-assets/streak-light')
OUT = os.path.join(ROOT, 'app_flutter/assets/ui/streak')
os.makedirs(OUT, exist_ok=True)


def save(img, name, cap=512):
    k = km.key_magenta(img)
    k.thumbnail((cap, cap), Image.LANCZOS)
    k.save(os.path.join(OUT, name + '.webp'), 'WEBP', quality=90, method=6)
    print(name, k.size)


save(Image.open(os.path.join(SRC, '01_lantern_off_magenta.png')), 'lantern_off')
save(Image.open(os.path.join(SRC, '02_lantern_lit_magenta.png')), 'lantern_lit')
stars = Image.open(os.path.join(SRC, '03_star_stages_magenta.png')).convert('RGB')
# Split on the empty magenta columns between the stars (the rays of the 5th reach far).
import numpy as np
a = np.asarray(km.key_magenta_raw(stars) if hasattr(km, 'key_magenta_raw') else stars, dtype=np.int16)
bg = (np.abs(a[..., 0] - 255) < 60) & (a[..., 1] < 90) & (np.abs(a[..., 2] - 255) < 60)
full = bg.all(axis=0)
runs, x = [], 0
while x < len(full):
    if not full[x]:
        x0 = x
        while x < len(full) and not full[x]:
            x += 1
        if x - x0 > 20:
            runs.append((x0, x))
    x += 1
assert len(runs) == 5, runs
for i, (x0, x1) in enumerate(runs):
    save(stars.crop((max(0, x0 - 8), 0, min(stars.width, x1 + 8), stars.height)), f'star_stage_{i + 1}', 256)
icons = Image.open(os.path.join(SRC, '04_icons_sheet_magenta.png')).convert('RGB')
names = ['flame', 'shooting_star', 'stars_chain', 'chevrons_up', 'stars_growing', 'tasbih',
         'girih_rosette', 'growth_chart', 'quran_rehal', 'laurel_star', 'chain_link', 'mountain_flag']
cw, ch = icons.width / 4, icons.height / 3
for n, name in enumerate(names):
    r, c = divmod(n, 4)
    save(icons.crop((round(c * cw), round(r * ch), round((c + 1) * cw), round((r + 1) * ch))), 'icon_' + name, 256)

# Level-up (owner's ChatGPT images of 2026-12-02, P5 and the medal without ribbon).
LU = os.path.join(ROOT, 'docs/design-assets/level-up')
OUTL = os.path.join(ROOT, 'app_flutter/assets/ui/level_up')
os.makedirs(OUTL, exist_ok=True)
for src, name, cap in (('01_medal_magenta.png', 'medal', 768),
                       ('03_skyline_light_magenta.png', 'skyline_light', 1600),
                       ('04_skyline_dark_magenta.png', 'skyline_dark', 1600)):
    k = km.key_magenta(Image.open(os.path.join(LU, src)))
    k.thumbnail((cap, cap), Image.LANCZOS)
    k.save(os.path.join(OUTL, name + '.webp'), 'WEBP', quality=90, method=6)
    print(name, k.size)
