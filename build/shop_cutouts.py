"""The lit pieces of the shop: assets/img/pieces/{f,m}-{front,back}-{piece}.webp.

Each piece is cut out of the full-size mannequin photo through its mask (build/shop_masks.py),
slightly brightened, with its soft glow already painted in. The browser only shows a small picture,
so it never has to compute masks, blurs or shadows live. Positions go to build/shop_photo.json
("cut", in the 1200 px wide space of the zoom boxes). Run: python build/shop_cutouts.py
"""
import json, os
import numpy as np
from PIL import Image, ImageFilter
import brand
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
OUT = R + 'assets/img/pieces/'
os.makedirs(OUT, exist_ok=True)
J = R + 'build/shop_photo.json'
sp = json.load(open(J))
for g in 'fm':
    cut = {}
    for view in ('front', 'back'):
        photo = brand.photo(f'{g}-{view}')  # with the VYFORO logos (build/brand.py)
        W, H = photo.size
        k = W / 1200
        for p in ('bala', 'jacket', 'gloves', 'pants', 'boots', 'pack'):
            if view == 'back' and p != 'pack' or view == 'front' and p == 'pack':
                continue  # the shop shows the pack from behind and everything else from the front
            m = Image.open(R + f'assets/img/masks/{g}-{view}-{p}.png').getchannel('A').resize((W, H), Image.BICUBIC)
            m = m.filter(ImageFilter.GaussianBlur(1.1 * k)).point(lambda v: max(0, min(255, int((v - 96) * 255 / 80))))
            pad = round(56 * k)
            x0, y0, x1, y1 = m.point(lambda v: 255 if v > 20 else 0).getbbox()
            box = (max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad))
            m, im = m.crop(box), photo.crop(box)
            f = lambda r: np.asarray(m.filter(ImageFilter.GaussianBlur(r * k)), float) / 255
            glow = 1 - (1 - .50 * f(6)) * (1 - .24 * f(20))
            a = np.asarray(m, float) / 255
            rgb = np.clip(np.asarray(im, float) * 1.12, 0, 255)
            oa = a + glow * (1 - a)
            col = (rgb * a[..., None] + np.array([243, 244, 241.]) * (glow * (1 - a))[..., None]) / np.maximum(oa, 1e-4)[..., None]
            out = np.dstack([np.clip(col, 0, 255), oa * 255]).round().astype(np.uint8)
            Image.fromarray(out, 'RGBA').save(OUT + f'{g}-{view}-{p}.webp', quality=84, method=6)
            cut[p] = [round(v / k, 1) for v in (box[0], box[1], box[2] - box[0], box[3] - box[1])]
    sp[g]['cut'] = cut
json.dump(sp, open(J, 'w'), indent=1)
print('pieces written')
