"""The backpack page: concept pictures cut out of their studio background, and the turn as single frames.

Reads the "pack" jobs in build/higgsfield_jobs.json, writes assets/img/pack/. Needs Pillow, numpy, ffmpeg and
rembg (pip install rembg onnxruntime). Run: python build/pack_media.py, then python build/site_gen.py
"""
import glob, json, os, shutil, subprocess, urllib.request
import numpy as np
from PIL import Image, ImageFilter
from rembg import remove, new_session
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
TMP, OUT = R + 'build/.downloads/', R + 'assets/img/pack/'
SIZE = (900, 1203)
FRAMES = 48
os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True)
S = new_session('isnet-general-use')


def get(j):
    p = TMP + j['job'] + os.path.splitext(j['url'])[1]
    if not os.path.exists(p):
        urllib.request.urlretrieve(j['url'], p)
    return p


def cut(im):
    a = np.clip((np.asarray(remove(im, session=S, only_mask=True), float) - 60) * 255 / 140, 0, 255).astype(np.uint8)
    im = im.copy()
    im.putalpha(Image.fromarray(a).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1)))
    return im


for j in json.load(open(R + 'build/higgsfield_jobs.json'))['jobs']:
    if not j['pick'] or j['kind'] != 'pack':
        continue
    n, src = j['use'], get(j)
    if n == 'turn':
        d = TMP + 'pack-turn/'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d); os.makedirs(OUT + 'turn', exist_ok=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, d + '%04d.png'], check=True)
        fs = sorted(glob.glob(d + '*.png'))
        for i in range(FRAMES):
            f = cut(Image.open(fs[round(i * (len(fs) - 1) / (FRAMES - 1))]).convert('RGB'))
            f.resize(SIZE, Image.LANCZOS).save(OUT + f'turn/{i:03d}.webp', quality=74, method=6)
        continue
    im = Image.open(src).convert('RGB')
    if n == 'lake':
        W, H = im.size
        im.resize((2200, round(H * 2200 / W)), Image.LANCZOS).save(OUT + 'lake-poster.webp', quality=80, method=6)
        w = round(H * .66); x = min(W - w, round(W * .715 - w / 2))
        im.crop((x, 0, x + w, H)).save(OUT + 'lake-m-poster.webp', quality=78, method=6)
        im.resize((1200, round(H * 1200 / W)), Image.LANCZOS).save(OUT + 'lake.jpg', quality=82)
    elif n == 'detail':
        im.save(OUT + 'detail.webp', quality=80, method=6)
    else:
        cut(im).resize(SIZE, Image.LANCZOS).save(OUT + n + '.webp', quality=86, method=6)
print('pack pictures written')
