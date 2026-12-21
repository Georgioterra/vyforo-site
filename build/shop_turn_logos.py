"""The VYFORO marks on the turning mannequins (assets/img/turn/{f,m}/*.webp).

The marks are followed through the turn clip with optical flow: the chest and thigh marks from the
front picture onwards, the backpack patch from the back picture backwards. Where the fabric turns away,
the mark narrows with it and fades out. Only the marks are painted here: the turn is also shown mirrored,
and the mark reads the same both ways, while a mirrored wordmark would not.

The clean frames are kept in build/.downloads/turn-<g>/clean/ the first time this runs, so running it
again paints from them and never paints twice. Run after build/shop_figures.py: python build/shop_turn_logos.py
"""
import glob, json, os, shutil, subprocess
import numpy as np
import cv2
from PIL import Image
import brand
from shop_figures import CROP, FRAMES, FSIZE, TMP, R

BACK_FROM = {'f': 27, 'm': 28}  # see below
SIDE = 14  # how far either side of a mark its width is measured, in the 1200 px space


def track(frames, p, back=False):
    """follows the fabric around point p through the frames: a small grid of points, each checked by tracking
    it back again (points that do not come back are dropped). Returns per frame (x, y, width ratio)."""
    order = list(range(len(frames) - 1, -1, -1)) if back else list(range(len(frames)))
    xs, ys = np.meshgrid(np.linspace(-SIDE, SIDE, 7), np.linspace(-SIDE / 2, SIDE / 2, 3))
    grid = np.stack([xs.ravel(), ys.ravel()], 1) * K
    pts = (grid + p).astype(np.float32).reshape(-1, 1, 2)
    col = grid[:, 0] / K  # each point's place across the mark, -SIDE..SIDE
    lk = dict(winSize=(31, 31), maxLevel=3, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 40, .01))
    c, ratio, out, prev, alive = np.array(p, float), 1.0, {}, None, True
    for n in order:
        g = cv2.cvtColor(frames[n], cv2.COLOR_RGB2GRAY)
        if prev is not None and alive:
            nxt, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, pts, None, **lk)
            bk, st2, _ = cv2.calcOpticalFlowPyrLK(g, prev, nxt, None, **lk)
            fb = np.linalg.norm((bk - pts).reshape(-1, 2), axis=1)
            ok = (st.ravel() == 1) & (st2.ravel() == 1) & (fb < .8)
            if ok.sum() < 8:
                alive = False
            else:
                mv = np.median((nxt - pts).reshape(-1, 2)[ok], 0)
                c = c + mv
                q = nxt.reshape(-1, 2)
                # width: how far apart the left and right columns are now, against the start
                L, Rr = ok & (col < 0), ok & (col > 0)
                if L.sum() >= 2 and Rr.sum() >= 2:
                    span = np.median(q[Rr, 0]) - np.median(q[L, 0])
                    span0 = (np.median(col[Rr]) - np.median(col[L])) * K
                    ratio = min(ratio * 1.05, max(0, span / span0))  # it only narrows as it turns away, never jumps wider
                pts = np.where(ok[:, None, None], nxt, (pts + mv).astype(np.float32)).astype(np.float32)
        prev = g
        out[n] = (float(c[0]), float(c[1]), float(ratio) if alive else 0.0)
        if ratio < .3:
            alive = False
    return out


def paint(im, finish, x, y, h, ratio, limit=1.0):
    """the mark at (x, y), squeezed sideways to ratio of its width, fading out as it turns away"""
    fade = min(limit, float(np.clip((ratio - .5) / .25, 0, 1)))
    if fade <= 0:
        return
    m = brand.mask('mark', h)
    w = max(2, round(m.width * min(1, ratio)))
    pad = round(h * .5)
    W, H = w + 4 * pad, m.height + 4 * pad
    x0, y0 = round(x - W / 2), round(y - H / 2)
    tile = im.crop((x0, y0, x0 + W, y0 + H))
    # paint at full width on a wider tile, then squeeze the result into place
    wide = tile.resize((m.width + 4 * pad, H), Image.LANCZOS)
    brand.put(wide, 'mark', finish, wide.width / 2, H / 2, h)
    done = wide.resize((W, H), Image.LANCZOS)
    a = np.asarray(tile, float); b = np.asarray(done, float)
    im.paste(Image.fromarray((a + (b - a) * fade).round().astype(np.uint8)), (x0, y0))


for g in 'fm':
    jobs = json.load(open(R + 'build/higgsfield_jobs.json'))['jobs']
    j = next(j for j in jobs if j['pick'] and j['use'].endswith(f'turn-{g}.mp4'))
    d = TMP + f'turn-{g}/'
    if not glob.glob(d + 'i*.png'):
        os.makedirs(d, exist_ok=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', TMP + j['job'] + '.mp4', d + 'i%03d.png'], check=True)
    fs = sorted(glob.glob(d + 'i*.png'))
    frames = [np.asarray(Image.open(f).convert('RGB')) for f in fs]
    K = frames[0].shape[1] / 1200
    clean, out = d + 'clean/', R + f'assets/img/turn/{g}/'
    if not os.path.isdir(clean):
        shutil.copytree(out, clean)
    marks = []
    for finish, art, x, y, h, rot in brand.PLACES[f'{g}-front']:
        if art == 'mark':
            marks.append((finish, h, False, track(frames, (x * K, y * K))))
    for finish, art, x, y, h, rot in brand.PLACES[f'{g}-back']:
        if art == 'mark':
            marks.append((finish, h, True, track(frames, (x * K, y * K), back=True)))
    cx, cy, cw, ch = [v * K for v in CROP]
    sx, sy = FSIZE[0] / cw, FSIZE[1] / ch
    for i in range(FRAMES):
        n = round(i * (len(fs) - 1) / (FRAMES - 1))
        src = Image.open(clean + f'{i:03d}.webp').convert('RGBA')
        im, alpha = src.convert('RGB'), src.getchannel('A')
        for finish, h, back, path in marks:
            x, y, ratio = path[n]
            # the backpack's lid faces the camera only in the last few frames; seen at a slant the
            # flow slides along it, so the patch shows only once the pack is close to square on
            limit = float(np.clip((i - BACK_FROM[g]) / 3, 0, 1)) if back else 1.0
            paint(im, finish, (x - cx) * sx, (y - cy) * sy, h * K * sy, ratio, limit)
        im.putalpha(alpha)
        im.save(out + f'{i:03d}.webp', quality=76, method=6)
    print(g, 'turn marks painted')
