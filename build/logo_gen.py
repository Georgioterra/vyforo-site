"""VYFORO 'Creasta' logo files, drawn from exact geometry and the Archivo font that ships with the site.

The mark: the V of the name turned upward into a 60-degree ridge, with a second parallel line inside
(a contour line: higher ground). The wordmark: a custom V cut from the same chevron, then YFORO in
Archivo Expanded (wdth 125, wght 600), tracked 0.13 em.

Writes the SVGs into assets/img and the root favicon, plus PNG app icons (needs rsvg-convert).
Run: python build/logo_gen.py
"""
import math, os, subprocess
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, 'assets/fonts/archivo-latin-standard-normal.woff2')
IMG = os.path.join(ROOT, 'assets/img')
NIGHT, SNOW, EMBER = '#13161A', '#F3F4F1', '#E4572E'
AXES = dict(wdth=125, wght=600)
TRACK = .13

_f = None
def font():
    global _f
    if _f is None:
        _f = instancer.instantiateVariableFont(TTFont(FONT), AXES)
    return _f

def r(v): return f'{v:.2f}'.rstrip('0').rstrip('.')
def poly(pts): return 'M' + ' L'.join(f'{r(x)} {r(y)}' for x, y in pts) + ' Z'

# ---- mark, in a 100 x 100 box: apex at y=6.7, base at y=93.3 ----
def chevron(apex_y, hw, base, t, cx=50):
    h = base - apex_y; L = math.hypot(hw, h)
    dx, dy = t * L / h, t * L / hw
    return [(cx - hw, base), (cx, apex_y), (cx + hw, base), (cx + hw - dx, base), (cx, apex_y + dy), (cx - hw + dx, base)], apex_y + dy

def mark(t=12, W=100, H=86.6, top=6.7):
    gap = t * .75; base = top + H; hw = W / 2
    o, inner_apex = chevron(top, hw, base, t)
    L = math.hypot(hw, H)
    a2 = inner_apex + gap * L / hw          # parallel offset: same angle, constant gap
    i, _ = chevron(a2, (base - a2) * hw / H, base, t)
    return poly(o), poly(i)

# ---- type ----
def text(s, size, track, x0):
    f = font(); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm; k = size / upm
    cap = f['OS/2'].sCapHeight
    d = []; x = x0
    for n, ch in enumerate(s):
        g = cmap[ord(ch)]; pen = SVGPathPen(gs, ntos=r)
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, cap * k))); d.append(pen.getCommands())
        x += gs[g].width * k + (track * size if n < len(s) - 1 else 0)
    return ' '.join(d), x - x0, cap * k

def stem(size):
    f = font(); gs = f.getGlyphSet(); b = BoundsPen(gs); gs['I'].draw(b)
    return (b.bounds[2] - b.bounds[0]) * size / f['head'].unitsPerEm

def wordmark(size=100):
    """path d, width, cap height; y down, caps from 0 to cap"""
    _, _, cap = text('V', size, 0, 0)
    w = 2 * cap / math.tan(math.radians(60)); hw = w / 2; t = stem(size) * 1.04
    L = math.hypot(hw, cap); dx, dy = t * L / cap, t * L / hw
    v = poly([(0, 0), (dx, 0), (hw, cap - dy), (w - dx, 0), (w, 0), (hw, cap)])
    adv = w + TRACK * size
    d, tw, _ = text('YFORO', size, TRACK, adv)
    return v + ' ' + d, adv + tw, cap

# ---- files ----
def svg(vb, body, w=None, h=None):
    size = f' width="{r(w)}" height="{r(h)}"' if w else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{size}>{body}</svg>\n'

def mark_g(c1, c2, x=0, y=0, s=1):
    o, i = mark()
    return f'<g transform="translate({r(x)} {r(y)}) scale({r(s)})"><path fill="{c1}" d="{o}"/><path fill="{c2}" d="{i}"/></g>'

def write(name, data):
    p = os.path.join(ROOT, name); open(p, 'w').write(data); print(name, len(data))

def main():
    d, ww, cap = wordmark(100)
    # horizontal lockup (header, footer): mark 1.6 x cap height, gap 0.6 cap, both on the baseline
    s = cap * 1.6 / 86.6; mw = 100 * s; gap = cap * .6
    my = cap - 93.3 * s                       # mark base on the baseline
    W = mw + gap + ww; top = my + 6.7 * s
    pad = 2
    vb = f'{r(-pad)} {r(top - pad)} {r(W + 2 * pad)} {r(cap - top + 2 * pad)}'
    body = mark_g(SNOW, EMBER, 0, my, s) + f'<path fill="{SNOW}" d="{d}" transform="translate({r(mw + gap)} 0)"/>'
    write('assets/img/vyforo-logo-white.svg', svg(vb, body, W + 2 * pad, cap - top + 2 * pad))
    # stacked lockup with the signature (home page gate)
    ms = cap * 2.4 / 86.6; mh = 86.6 * ms; g1 = cap * .55
    tsize = cap * .27; td, tw, tcap = text('BEYOND THE ELEMENTS', tsize, .42, 0)
    W2 = max(ww, tw); mx = (W2 - 100 * ms) / 2
    y_wm = mh + g1; y_t = y_wm + cap + g1 * 1.1
    body = (mark_g(SNOW, EMBER, mx, -6.7 * ms, ms) +
            f'<path fill="{SNOW}" d="{d}" transform="translate({r((W2 - ww) / 2)} {r(y_wm)})"/>' +
            f'<path fill="{SNOW}" fill-opacity=".86" d="{td}" transform="translate({r((W2 - tw) / 2)} {r(y_t)})"/>')
    H2 = y_t + tcap
    write('assets/img/vyforo-lockup-white.svg', svg(f'{r(-pad)} {r(-pad)} {r(W2 + 2 * pad)} {r(H2 + 2 * pad)}', body, W2 + 2 * pad, H2 + 2 * pad))
    # mark alone, one colour
    for name, c in (('white', SNOW), ('black', NIGHT)):
        write(f'assets/img/vyforo-mark-{name}.svg', svg('-1 5 102 90', mark_g(c, c), 102, 90))
    # app icon and favicon: Night square, two-tone mark at half the size
    icon = svg('0 0 64 64', f'<rect width="64" height="64" rx="14" fill="{NIGHT}"/>' + mark_g(SNOW, EMBER, 16, 15.6, .32))
    write('favicon.svg', icon)
    full = svg('0 0 64 64', f'<rect width="64" height="64" fill="{NIGHT}"/>' + mark_g(SNOW, EMBER, 16, 15.6, .32))
    tmp = os.path.join(IMG, '_icon.svg'); open(tmp, 'w').write(full)
    for n, px in (('apple-touch-icon.png', 180), ('assets/img/icon-192.png', 192), ('assets/img/icon-512.png', 512)):
        subprocess.run(['rsvg-convert', '-w', str(px), '-h', str(px), tmp, '-o', os.path.join(ROOT, n)], check=True); print(n)
    os.remove(tmp)
    print('header lockup aspect', r((W + 2 * pad) / (cap - top + 2 * pad)), 'gate lockup aspect', r((W2 + 2 * pad) / (H2 + 2 * pad)))

if __name__ == '__main__':
    main()
