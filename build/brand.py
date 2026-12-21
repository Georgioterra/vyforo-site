"""The VYFORO logo painted onto the product photos, the way it would be made on the real piece.

  photo(name)          a mannequin photo (assets/img/mannequin-<name>.webp) with its logos
  pack(name)           a backpack concept picture (assets/img/pack/<name>.webp) with its logos
  put(im, art, ...)    paints one logo: 'mark' or 'word' (the wordmark), in one of the finishes below

The finishes:
  dark     tone on tone, a shade darker than the fabric (jacket)
  grey     grey print that keeps the folds of the fabric (trousers)
  reflect  reflective silver print (low on the trousers, seen by headlamps)
  patch    a rubber patch with the mark raised (backpack)

Places are in the 1200 px wide space of the shop's zoom boxes, so they hold at any photo size.
The original photos are never changed: the shop scripts call these functions when they cut the pictures.
"""
import os, subprocess, tempfile, functools
import numpy as np
from PIL import Image, ImageFilter, ImageDraw

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'

# where each logo sits: (finish, art, x, y, height, rotation in degrees)
# height is the mark's height, or the wordmark's capital height
PLACES = {
    'f-front': [('dark', 'mark', 649, 521, 26, 0), ('grey', 'mark', 655, 902, 20, 0), ('dark', 'word', 769, 703, 6, 86)],
    'm-front': [('dark', 'mark', 643, 513, 27, 0), ('grey', 'mark', 668, 905, 21, 0), ('dark', 'word', 772, 700, 6, 86)],
    'f-back': [('patch', 'mark', 617, 404, 25, 0), ('reflect', 'word', 537, 1162, 4.4, 0)],
    'm-back': [('patch', 'mark', 721, 398, 23, 4), ('reflect', 'word', 540, 1172, 4.4, 0)],
}
# the backpack pictures are 900 px wide; these are in their own pixels
PACK = {
    'front': [('patch', 'mark', 416, 338, 62, 0)],
    'side': [('grey', 'word', 330, 650, 17, -90)],
    'back': [('grey', 'word', 562, 560, 13, -84)],
    'detail': [('patch', 'mark', 800, 780, 230, -8)],
}


@functools.lru_cache(None)
def _art():
    import logo_gen
    o, i = logo_gen.mark()
    d, w, cap = logo_gen.wordmark(100)
    mark = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 6.7 100 86.6"><path d="{o}"/><path d="{i}"/></svg>'
    word = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {cap:.2f}"><path d="{d}"/></svg>'
    return {'mark': mark, 'word': word}


def mask(art, h):
    """the logo as an alpha mask, h pixels tall"""
    with tempfile.TemporaryDirectory() as d:
        open(d + '/a.svg', 'w').write(_art()[art])
        subprocess.run(['rsvg-convert', '-h', str(max(4, round(h * 4))), d + '/a.svg', '-o', d + '/a.png'], check=True)
        big = Image.open(d + '/a.png').getchannel('A')
    w = max(1, round(big.width * h * 4 / big.height / 4))
    return big.resize((w, max(1, round(h))), Image.LANCZOS)  # drawn 4x larger then reduced: clean edges at any size


def _shade(reg):
    L = np.asarray(Image.fromarray(reg.astype(np.uint8)).convert('L').filter(ImageFilter.GaussianBlur(3)), float)
    return np.clip(L / max(L.mean(), 1), .55, 1.5)[..., None]


def put(im, art, finish, cx, cy, h, rot=0):
    """paints one logo onto an RGB picture, centred on (cx, cy), in picture pixels"""
    m = mask(art, h)
    if rot:
        m = m.rotate(rot, resample=Image.BICUBIC, expand=True)
    if finish == 'patch':
        pad = round(h * .35)
        W, H = m.width + 2 * pad, m.height + 2 * pad
        plate = Image.new('L', (W, H), 0)
        ImageDraw.Draw(plate).rounded_rectangle((0, 0, W - 1, H - 1), radius=round(pad * 1.1), fill=255)
        if rot:
            plate = Image.new('L', (W, H), 0)
            ImageDraw.Draw(plate).rounded_rectangle((pad * .1, pad * .1, W - 1 - pad * .1, H - 1 - pad * .1), radius=round(pad * 1.1), fill=255)
        x, y = round(cx - W / 2), round(cy - H / 2)
        reg = np.asarray(im.crop((x, y, x + W, y + H)), float); sh = _shade(reg)
        P = np.asarray(plate, float)[..., None] / 255
        mk = np.zeros((H, W)); mk[pad:pad + m.height, pad:pad + m.width] = np.asarray(m, float) / 255; mk = mk[..., None]
        base, raised = np.array([44, 47, 52.]) * sh, np.array([112, 117, 123.]) * sh
        top = base * (1 - mk) + raised * mk
        soft = np.asarray(Image.fromarray((mk[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(max(.8, h / 60))), float)[..., None] / 255
        e = max(1, round(h / 40))
        top = top + np.clip(soft - np.roll(np.roll(soft, e, 0), e, 1), 0, 1) * 46 - np.clip(soft - np.roll(np.roll(soft, -e, 0), -e, 1), 0, 1) * 30
        sha = np.asarray(plate.filter(ImageFilter.GaussianBlur(max(2, h / 12))), float)[..., None] / 255
        sha = np.roll(np.roll(sha, max(1, round(h / 20)), 0), max(1, round(h / 28)), 1)
        Pe = np.asarray(plate.filter(ImageFilter.GaussianBlur(.6)), float)[..., None] / 255
        out = reg * (1 - .45 * sha * (1 - Pe)); out = out * (1 - Pe) + top * Pe
        im.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)), (x, y))
        return
    w, h2 = m.size
    x, y = round(cx - w / 2), round(cy - h2 / 2)
    reg = np.asarray(im.crop((x, y, x + w, y + h2)), float)
    a = np.asarray(m.filter(ImageFilter.GaussianBlur(.5)), float)[..., None] / 255
    if finish == 'dark':
        top, k = reg * .6, .9
    elif finish == 'grey':
        top, k = np.array([118, 124, 130.]) * _shade(reg), .9
    else:  # reflect
        top, k = np.array([196, 200, 204.]) * _shade(reg), .92
    out = reg * (1 - a * k) + top * a * k
    im.paste(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)), (x, y))


def photo(name):
    im = Image.open(R + f'assets/img/mannequin-{name}.webp').convert('RGB')
    k = im.width / 1200
    for f, art, x, y, h, rot in PLACES.get(name, []):
        put(im, art, f, x * k, y * k, h * k, rot)
    return im


def pack(name):
    src = Image.open(R + f'assets/img/pack/{name}.webp')
    alpha = src.getchannel('A') if src.mode == 'RGBA' else None
    im = src.convert('RGB')
    k = im.width / 900 if name != 'detail' else im.width / 1760
    for f, art, x, y, h, rot in PACK.get(name, []):
        put(im, art, f, x * k, y * k, h * k, rot)
    if alpha:
        im.putalpha(alpha)
    return im
