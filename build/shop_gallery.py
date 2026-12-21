"""Close-up pictures for the shop: where the VYFORO mark and name sit on each piece.

  assets/img/gallery/<piece>-<g>-<n>.webp   (jacket and pants, per mannequin)
  assets/img/gallery/pack-<n>.webp          (the backpack, the same for both)
  build/shop_gallery.json                   the list the page reads: file, size, caption in English and Romanian

Everything is cut from the photos with their logos (build/brand.py), plus a drawn woven neck label.
These are concept pictures: real product photos replace them once the pieces exist.
Run: python build/shop_gallery.py
"""
import json, os, subprocess, tempfile
import numpy as np
from PIL import Image, ImageFilter
import brand, logo_gen

R = brand.R
OUT = R + 'assets/img/gallery/'
os.makedirs(OUT, exist_ok=True)
MAXW = 1100

# boxes in the 1200 px space of the photos: (view, x, y, w, h, caption key)
SHOTS = {
    'jacket': {
        'f': [('front', 425, 365, 390, 480, 'jk_all'), ('front', 560, 430, 180, 190, 'jk_chest'), ('front', 700, 600, 150, 220, 'jk_sleeve')],
        'm': [('front', 420, 365, 400, 490, 'jk_all'), ('front', 553, 422, 180, 190, 'jk_chest'), ('front', 703, 592, 150, 220, 'jk_sleeve')],
    },
    'pants': {
        'f': [('front', 455, 760, 300, 420, 'pt_all'), ('front', 580, 830, 150, 150, 'pt_thigh'), ('back', 455, 1065, 170, 190, 'pt_calf')],
        'm': [('front', 465, 770, 300, 420, 'pt_all'), ('front', 593, 833, 150, 150, 'pt_thigh'), ('back', 458, 1075, 170, 190, 'pt_calf')],
    },
}
PACK = [('front', 'pk_front'), ('detail', 'pk_patch'), ('side', 'pk_side'), ('back', 'pk_strap')]
CAPS = {
    'jk_all': ('The mark on the chest, the name down the sleeve.', 'Semnul pe piept, numele pe mânecă.'),
    'jk_chest': ('Chest: the mark, tone on tone, 40 mm.', 'Piept: semnul ton pe ton, 40 mm.'),
    'jk_sleeve': ('Left sleeve: VYFORO, tone on tone.', 'Mâneca stângă: VYFORO, ton pe ton.'),
    'jk_label': ('Woven neck label: the mark, the name and the size.', 'Eticheta țesută de la gât: semnul, numele și mărimea.'),
    'pt_all': ('The mark on the left thigh.', 'Semnul pe coapsa stângă.'),
    'pt_thigh': ('Thigh: grey print that follows the fabric, 30 mm.', 'Coapsă: imprimeu gri care urmează materialul, 30 mm.'),
    'pt_calf': ('Back of the calf: VYFORO in reflective print, seen by headlamps.', 'Spatele gambei: VYFORO reflectorizant, se vede în lumina frontalei.'),
    'pk_front': ('The rubber patch on the lid.', 'Ecusonul de cauciuc de pe clapetă.'),
    'pk_patch': ('The patch up close: the mark raised in the rubber.', 'Ecusonul de aproape: semnul în relief.'),
    'pk_side': ('Side panel: VYFORO, printed in grey.', 'Lateral: VYFORO, imprimat cu gri.'),
    'pk_strap': ('Shoulder strap: VYFORO along the strap.', 'Bretea: VYFORO de-a lungul ei.'),
}


def save(im, name, bg=None):
    if im.mode == 'RGBA':  # the backpack pictures stand on the stage's colour
        base = Image.new('RGB', im.size, bg or (15, 18, 21)); base.paste(im, mask=im.getchannel('A')); im = base
    if im.width > MAXW:
        im = im.resize((MAXW, round(im.height * MAXW / im.width)), Image.LANCZOS)
    elif im.width < 700:  # close-ups: enlarged once, gently sharpened
        f = 760 / im.width
        im = im.resize((760, round(im.height * f)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    im.save(OUT + name, quality=82, method=6)
    return {'src': name, 'w': im.width, 'h': im.height}


def label():
    """a woven neck label on the dark lining of the jacket, drawn"""
    o, i = logo_gen.mark(); d, ww, cap = logo_gen.wordmark(100)
    sz, sw, _ = logo_gen.text('M', 100, 0, 0)
    W, H = 1100, 800
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><pattern id="w" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#1E2328"/><rect width="3" height="6" fill="#22282E"/><rect y="3" width="6" height="1" fill="#1A1F24"/></pattern>
<pattern id="l" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#14171B"/><path d="M0 8 L8 0" stroke="#191D22" stroke-width="2"/></pattern>
<filter id="s"><feGaussianBlur stdDeviation="14"/></filter></defs>
<rect width="{W}" height="{H}" fill="url(#l)"/>
<rect x="250" y="280" width="600" height="250" rx="6" fill="#000" opacity=".55" filter="url(#s)" transform="translate(8 16)"/>
<rect x="250" y="270" width="600" height="250" rx="6" fill="url(#w)"/>
<path d="M262 286 H838 M262 504 H838" stroke="#3A4249" stroke-width="2" stroke-dasharray="7 6"/>
<g transform="translate(298 318) scale(1.72)" fill="#D9DCD8"><path d="{o}" transform="translate(0 -6.7)"/><path d="{i}" transform="translate(0 -6.7)"/></g>
<g transform="translate(500 352) scale(.48)" fill="#D9DCD8"><path d="{d}"/></g>
<g transform="translate(502 430) scale(.32)" fill="#A9B0B6"><path d="{sz}"/></g>
<rect x="250" y="270" width="600" height="250" rx="6" fill="none" stroke="#000" stroke-opacity=".35"/>
</svg>'''
    with tempfile.TemporaryDirectory() as t:
        open(t + '/l.svg', 'w').write(svg)
        subprocess.run(['rsvg-convert', t + '/l.svg', '-o', t + '/l.png'], check=True)
        im = Image.open(t + '/l.png').convert('RGB')
    im = im.crop((175, 175, 925, 625)); W, H = im.size
    n = np.random.default_rng(7).normal(0, 4, (H, W, 1))  # a little grain, like a photo
    return Image.fromarray(np.clip(np.asarray(im, float) + n, 0, 255).astype(np.uint8))


def main():
    out = {}
    photos = {}
    for piece, per in SHOTS.items():
        out[piece] = {}
        for g, shots in per.items():
            items = []
            for n, (view, x, y, w, h, cap) in enumerate(shots, 1):
                key = f'{g}-{view}'
                if key not in photos:
                    photos[key] = brand.photo(key)
                im = photos[key]; k = im.width / 1200
                items.append(dict(save(im.crop(tuple(round(v * k) for v in (x, y, x + w, y + h))), f'{piece}-{g}-{n}.webp'), cap=CAPS[cap]))
            if piece == 'jacket':
                items.append(dict(save(label(), 'jacket-label.webp'), cap=CAPS['jk_label']))
            out[piece][g] = items
    items = []
    for n, (name, cap) in enumerate(PACK, 1):
        im = brand.pack(name)
        if name == 'detail':
            im = im.crop((380, 380, 1380, 1180))
        items.append(dict(save(im, f'pack-{n}.webp'), cap=CAPS[cap]))
    out['pack'] = {'f': items, 'm': items}
    json.dump(out, open(R + 'build/shop_gallery.json', 'w'), ensure_ascii=False, indent=1)
    print('gallery written:', sum(len(v) for p in out.values() for v in p.values()), 'pictures')


if __name__ == '__main__':
    main()
