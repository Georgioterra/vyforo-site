"""The mannequins cut out of their studio background, for the stage in the shop.

  assets/img/figures/{f,m}-{front,back}.webp      the figure, transparent around it
  assets/img/figures/{f,m}-{front,back}-dim.webp  the same shape in black (dims the figure behind a lit piece)
  assets/img/turn/{f,m}/000..035.webp             the turn from front to back, as single transparent pictures
                                                  (they work on every phone and follow the finger)

The photo shapes are the piece masks (build/shop_masks.py) joined, plus the face and the stand's pole.
The clip is cut frame by frame with rembg (pip install rembg onnxruntime). Everything is cropped to CROP,
in the 1200 px wide space of the zoom boxes. Run: python build/shop_figures.py [--stills]
"""
import glob, json, os, subprocess, sys
import numpy as np
import cv2
import brand
from PIL import Image, ImageFilter
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
TMP = R + 'build/.downloads/'
CROP = (310, 150, 580, 1330)
POLE = {'f-front': (594, 606, 905), 'm-front': (594, 606, 905), 'f-back': (592.5, 605, 850), 'm-back': (595.5, 608.5, 822)}
SOLE = 1468
M = json.load(open(R + 'build/shop_masks.json'))


def stills():
    os.makedirs(R + 'assets/img/figures', exist_ok=True)
    for n, (a, b, top) in POLE.items():
        im = brand.photo(n)  # with the VYFORO logos (build/brand.py)
        W, H = im.size
        k = W / 1200
        m = np.zeros((H, W), np.uint8)
        for f in glob.glob(R + f'assets/img/masks/{n}-*.png'):
            p = Image.open(f).getchannel('A').resize((W, H), Image.BICUBIC)
            m = np.maximum(m, (np.asarray(p) > 110).astype(np.uint8))
        if 'front' in n:
            cx, cy, ax, ay = M[n]['face']
            cv2.ellipse(m, (round(cx * k), round(cy * k)), (round((ax + 3) * k), round((ay + 3) * k)), 0, 0, 360, 1, -1)
        m[round(top * k):round(SOLE * k), round(a * k):round(b * k)] = 1
        # close hairline gaps between neighbouring pieces, not the real openings (arms, hands, legs)
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (round(7 * k),) * 2))
        m = cv2.erode(m, np.ones((3, 3), np.uint8))
        al = Image.fromarray(m * 255).filter(ImageFilter.GaussianBlur(1.1))
        x, y, w, h = [round(v * k) for v in CROP]
        box = (x, y, x + w, y + h)
        fig = im.crop(box); fig.putalpha(al.crop(box))
        fig.save(R + f'assets/img/figures/{n}.webp', quality=86, method=6)
        d = Image.new('RGBA', fig.size, (8, 10, 13, 0)); d.putalpha(al.crop(box))
        d.resize((w // 2, h // 2), Image.LANCZOS).save(R + f'assets/img/figures/{n}-dim.webp', quality=60, method=6)
    sp = json.load(open(R + 'build/shop_photo.json'))
    sp['crop'] = CROP
    json.dump(sp, open(R + 'build/shop_photo.json', 'w'), indent=1)


FRAMES, FSIZE = 36, (480, 1100)


def turns():
    from rembg import remove, new_session
    from scipy import ndimage as ndi
    s = new_session('isnet-general-use')
    jobs = json.load(open(R + 'build/higgsfield_jobs.json'))['jobs']
    for g in 'fm':
        j = next(j for j in jobs if j['pick'] and j['use'].endswith(f'turn-{g}.mp4'))
        src = TMP + j['job'] + '.mp4'
        d, out = TMP + f'turn-{g}/', R + f'assets/img/turn/{g}/'
        os.makedirs(d, exist_ok=True); os.makedirs(out, exist_ok=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, d + 'i%03d.png'], check=True)
        fs = sorted(glob.glob(d + 'i*.png'))
        al = []
        for f in fs:
            im = Image.open(f).convert('RGB')
            a = np.zeros(im.size[::-1], np.uint8)
            for q in (1, .45):  # once as it is, once with the shadows lifted: dark trousers on a dark wall
                lifted = Image.fromarray((255 * (np.asarray(im) / 255.) ** q).astype(np.uint8))
                a = np.maximum(a, np.asarray(remove(lifted, session=s, only_mask=True)))
            al.append(np.clip((a.astype(float) - 70) * 255 / 130, 0, 255).astype(np.uint8))
        for i in range(FRAMES):
            n = round(i * (len(fs) - 1) / (FRAMES - 1))
            a = al[n]
            for k in range(2, 13):  # solid both a moment earlier and a moment later: solid now too
                if n - k >= 0 and n + k < len(al):
                    a = np.maximum(a, np.minimum(al[n - k], al[n + k]))
            holes = ndi.binary_fill_holes(a > 128) & (a <= 128)
            lab, c = ndi.label(holes)
            if c:  # small enclosed holes are mistakes, large ones are real gaps
                size = ndi.sum(holes, lab, range(1, c + 1))
                a = np.where(np.isin(lab, [z + 1 for z, v in enumerate(size) if v < 2500]), 255, a).astype(np.uint8)
            im = Image.open(fs[n]).convert('RGB')
            W, H = im.size
            k = W / 1200
            a = a.copy(); a[round(SOLE * k):] = 0
            im.putalpha(Image.fromarray(a).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)))
            x, y, w, h = [round(v * k) for v in CROP]
            im.crop((x, y, x + w, y + h)).resize(FSIZE, Image.LANCZOS).save(out + f'{i:03d}.webp', quality=76, method=6)


if __name__ == '__main__':
    stills()
    if '--stills' not in sys.argv:
        turns()
        subprocess.run([sys.executable, R + 'build/shop_turn_logos.py'], check=True)
    print('figures written')
