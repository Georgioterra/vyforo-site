"""Placeholder mannequins for the shop, drawn as SVG.

Each piece of gear is its own layer (class "layer", data-part="..."), so the shop can
light one piece at a time, and a real photo cutout can later replace one layer at a time.
The figure is drawn in a 300 x 760 box; BOXES in assets/js/shop.js point at the same space.
"""
import math

NAMES = {'en': {'bala': 'Balaclava', 'jacket': 'Jacket', 'gloves': 'Gloves', 'pants': 'Pants', 'boots': 'Boots', 'pack': 'Backpack'},
         'ro': {'bala': 'Cagulă', 'jacket': 'Geacă', 'gloves': 'Mănuși', 'pants': 'Pantaloni', 'boots': 'Bocanci', 'pack': 'Rucsac'}}

# fabric colours: (dark edge, light, base)
FABRIC = {
    'jacket': ('#9E3518', '#F2794F', '#E4572E'),
    'pants': ('#1E2328', '#4A535C', '#353C43'),
    'boots': ('#16191C', '#4E5660', '#2E343A'),
    'gloves': ('#1C2024', '#5A636C', '#3B4249'),
    'bala': ('#1A1E22', '#545D66', '#363D44'),
    'pack': ('#3B4249', '#A8B0B7', '#7D868E'),
    'body': ('#4B535B', '#8E979F', '#6C757D'),
}

# proportions per mannequin (women's narrower shoulders, wider hips)
P = {
    'm': dict(head_w=31, sh=76, chest=66, waist=52, hip=58, arm_dx=0, leg_gap=7, thigh=29, knee=21, calf=23, ankle=15, sleeve=19),
    'f': dict(head_w=28, sh=64, chest=58, waist=44, hip=62, arm_dx=8, leg_gap=6, thigh=30, knee=19, calf=21, ankle=13, sleeve=16),
}


def fmt(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


def smooth_closed(pts, k=0.5):
    """Closed Catmull-Rom spline through pts, as an SVG path."""
    n = len(pts)
    d = f'M{fmt(pts[0][0])} {fmt(pts[0][1])}'
    for i in range(n):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 3, p1[1] + (p2[1] - p0[1]) * k / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 3, p2[1] - (p3[1] - p1[1]) * k / 3)
        d += f' C{fmt(c1[0])} {fmt(c1[1])} {fmt(c2[0])} {fmt(c2[1])} {fmt(p2[0])} {fmt(p2[1])}'
    return d + ' Z'


def smooth_open(pts, k=0.5):
    n = len(pts)
    d = f'M{fmt(pts[0][0])} {fmt(pts[0][1])}'
    for i in range(n - 1):
        p0, p1, p2 = pts[max(i - 1, 0)], pts[i], pts[i + 1]
        p3 = pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 3, p1[1] + (p2[1] - p0[1]) * k / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 3, p2[1] - (p3[1] - p1[1]) * k / 3)
        d += f' C{fmt(c1[0])} {fmt(c1[1])} {fmt(c2[0])} {fmt(c2[1])} {fmt(p2[0])} {fmt(p2[1])}'
    return d


def limb(center):
    """A tapered limb around a centre line [(x, y, half_width), ...]."""
    left, right = [], []
    for i, (x, y, w) in enumerate(center):
        a = center[max(i - 1, 0)]
        b = center[min(i + 1, len(center) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return smooth_closed(left + right[::-1], 0.35)


def mirror(pts):
    return [(300 - x, y) for x, y in pts]


class Fig:
    def __init__(self, g, back, uid):
        self.g, self.back, self.uid, self.p = g, back, uid, P[g]
        self.boxes = {}

    def grad(self, part, horizontal=True):
        return f'url(#{self.uid}-{part}{"" if horizontal else "-v"})'

    def defs(self):
        out = []
        for part, (dark, light, base) in FABRIC.items():
            out.append(f'<linearGradient id="{self.uid}-{part}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{dark}"/><stop offset=".32" stop-color="{light}"/><stop offset=".62" stop-color="{base}"/><stop offset="1" stop-color="{dark}"/></linearGradient>')
            out.append(f'<linearGradient id="{self.uid}-{part}-v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{light}"/><stop offset=".55" stop-color="{base}"/><stop offset="1" stop-color="{dark}"/></linearGradient>')
        out.append(f'<radialGradient id="{self.uid}-floor" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>')
        return '<defs>' + ''.join(out) + '</defs>'

    # ---- geometry ----
    def arm(self, side):
        p = self.p
        s = -1 if side == 'l' else 1
        cx = 150
        sx = cx + s * (p['sh'] - 6)
        elbow = (cx + s * (p['sh'] + 4 + p['arm_dx'] * 0.4), 290)
        wrist = (cx + s * (p['sh'] + 2 + p['arm_dx']), 390)
        sw = p['sleeve']
        return [(sx, 166, sw + 2), (sx + s * 6, 222, sw + 1), (elbow[0], elbow[1], sw - 1), (wrist[0], wrist[1] - 18, sw - 3), (wrist[0], wrist[1], sw - 2)], wrist

    def leg(self, side):
        p = self.p
        s = -1 if side == 'l' else 1
        hipx = 150 + s * (p['leg_gap'] + p['thigh'] - 2)
        kx = 150 + s * (p['leg_gap'] + p['knee'] + 1)
        ax = 150 + s * (p['leg_gap'] + p['ankle'] + 2)
        return [(hipx, 372, p['thigh']), (hipx - s * 2, 440, p['thigh'] - 3), (kx, 540, p['knee'] + 1), (kx - s * 1, 600, p['calf']), (ax, 676, p['ankle'] + 3)]

    def box(self, part, x0, y0, x1, y1):
        b = self.boxes.get(part)
        if b:
            x0, y0, x1, y1 = min(b[0], x0), min(b[1], y0), max(b[2], x1), max(b[3], y1)
        self.boxes[part] = (x0, y0, x1, y1)

    # ---- layers ----
    def body(self):
        p = self.p
        # faceless mannequin body that fills any gaps between the pieces
        torso = [(150 - p['sh'] + 6, 150), (150 - p['chest'], 210), (150 - p['waist'], 300), (150 - p['hip'], 372), (150 + p['hip'], 372), (150 + p['waist'], 300), (150 + p['chest'], 210), (150 + p['sh'] - 6, 150)]
        neck = f'<path d="M{150 - 14} 104 L{150 + 14} 104 L{150 + 17} 152 L{150 - 17} 152 Z" fill="{self.grad("body")}"/>'
        return f'<g class="body">{neck}<path d="{smooth_closed(torso, 0.4)}" fill="{self.grad("body")}"/></g>'

    def stand(self):
        return f'<ellipse cx="150" cy="742" rx="96" ry="11" fill="url(#{self.uid}-floor)"/><rect x="146" y="690" width="8" height="48" rx="3" fill="#2A3036"/><ellipse cx="150" cy="738" rx="56" ry="7" fill="#262B31"/>'

    def pants(self):
        p = self.p
        out = []
        for side in 'lr':
            c = self.leg(side)
            out.append(f'<path d="{limb(c)}" fill="{self.grad("pants")}"/>')
            s = -1 if side == 'l' else 1
            kx = c[2][0]
            # articulated knee seams and a cargo pocket
            out.append(f'<path d="M{fmt(kx - 16)} 528 Q{fmt(kx)} 520 {fmt(kx + 16)} 528 M{fmt(kx - 15)} 556 Q{fmt(kx)} 548 {fmt(kx + 15)} 556" fill="none" stroke="#14171A" stroke-opacity=".55" stroke-width="1.6"/>')
            if not self.back:
                px = c[1][0] + s * 8
                out.append(f'<rect x="{fmt(px - 11)}" y="446" width="22" height="34" rx="4" fill="#2A3036" stroke="#14171A" stroke-opacity=".5"/>')
            # folds at the ankle
            ax = c[4][0]
            out.append(f'<path d="M{fmt(ax - 12)} 650 q8 6 24 0" fill="none" stroke="#14171A" stroke-opacity=".45" stroke-width="1.4"/>')
            for x, y, w in c:
                self.box('pants', x - w, y - 10, x + w, y + 10)
        # seat / waistband
        wb = [(150 - p['hip'] + 2, 352), (150 + p['hip'] - 2, 352), (150 + p['hip'], 392), (150 + p['leg_gap'], 410), (150 - p['leg_gap'], 410), (150 - p['hip'], 392)]
        out.insert(0, f'<path d="{smooth_closed(wb, 0.2)}" fill="{self.grad("pants")}"/>')
        out.append(f'<path d="M{150 - p["hip"] + 3} 360 L{150 + p["hip"] - 3} 360" stroke="#14171A" stroke-opacity=".5" stroke-width="2"/>')
        if not self.back:
            out.append(f'<path d="M150 362 L150 396" stroke="#14171A" stroke-opacity=".45" stroke-width="1.5"/>')
        return out

    def boots(self):
        out = []
        for side in 'lr':
            c = self.leg(side)
            ax = c[4][0]
            s = -1 if side == 'l' else 1
            w = self.p['ankle'] + 6
            toe = 8 if not self.back else 4
            upper = [(ax - w, 664), (ax + w, 664), (ax + w + 1, 700), (ax + w + 3 + (toe if s > 0 else 0), 716), (ax - w - 3 - (toe if s < 0 else 0), 716), (ax - w - 1, 700)]
            out.append(f'<path d="{smooth_closed(upper, 0.25)}" fill="{self.grad("boots")}"/>')
            out.append(f'<rect x="{fmt(ax - w - 4 - (toe if s < 0 else 0))}" y="714" width="{fmt(2 * w + 8 + toe)}" height="9" rx="3" fill="#111315"/>')
            out.append(f'<path d="M{fmt(ax - w - 2)} 700 Q{fmt(ax)} 694 {fmt(ax + w + 2)} 700" fill="none" stroke="#111315" stroke-width="3"/>')
            if not self.back:
                for i in range(4):
                    y = 672 + i * 8
                    out.append(f'<path d="M{fmt(ax - 6)} {y} L{fmt(ax + 6)} {y + 3} M{fmt(ax + 6)} {y} L{fmt(ax - 6)} {y + 3}" stroke="#8A939B" stroke-width="1.2" stroke-opacity=".8"/>')
            else:
                out.append(f'<rect x="{fmt(ax - 4)}" y="668" width="8" height="12" rx="2" fill="#E4572E"/>')
            self.box('boots', ax - w - 12, 660, ax + w + 12, 724)
        return out

    def jacket(self):
        p = self.p
        out = []
        sleeves = []
        for side in 'lr':
            c, wrist = self.arm(side)
            sleeves.append(f'<path d="{limb(c)}" fill="{self.grad("jacket")}"/>')
            # elbow fold and cuff
            ex, ey = c[2][0], c[2][1]
            out.append(f'<path d="M{fmt(ex - 12)} {ey - 4} q12 8 24 0 M{fmt(ex - 11)} {ey + 10} q11 6 22 0" fill="none" stroke="#7A2810" stroke-opacity=".6" stroke-width="1.5"/>')
            out.append(f'<rect x="{fmt(wrist[0] - c[4][2] - 1)}" y="{fmt(wrist[1] - 12)}" width="{fmt(2 * c[4][2] + 2)}" height="12" rx="4" fill="#B8431F"/>')
            for x, y, w in c:
                self.box('jacket', x - w, y - 14, x + w, y + 4)
        torso = [(150 - p['sh'] + 4, 154), (150 - p['chest'] + 4, 214), (150 - p['waist'] - 3, 300), (150 - p['hip'] - 3, 382), (150, 390), (150 + p['hip'] + 3, 382), (150 + p['waist'] + 3, 300), (150 + p['chest'] - 4, 214), (150 + p['sh'] - 4, 154), (150 + 26, 134), (150, 128), (150 - 26, 134)]
        out = sleeves + [f'<path d="{smooth_closed(torso, 0.35)}" fill="{self.grad("jacket")}"/>'] + out
        # hem drawcord
        out.append(f'<path d="M{150 - p["hip"] - 3} 372 Q150 382 {150 + p["hip"] + 3} 372" fill="none" stroke="#7A2810" stroke-opacity=".7" stroke-width="2"/>')
        if not self.back:
            # high collar, zip, chest pocket zips and a sleeve logo
            out.append(f'<path d="M{150 - 27} 134 Q150 112 {150 + 27} 134 L{150 + 24} 152 Q150 142 {150 - 24} 152 Z" fill="#C9481F"/>')
            out.append('<path d="M150 136 L150 386" stroke="#2A1208" stroke-width="2.4"/>')
            out.append(f'<path d="M{150 - 14} 196 L{150 - p["chest"] + 16} 236 M{150 + 14} 196 L{150 + p["chest"] - 16} 236" stroke="#2A1208" stroke-opacity=".75" stroke-width="2"/>')
            out.append(f'<path d="M{150 - p["waist"] + 4} 300 Q{150 - 20} 296 {150 - 10} 302 M{150 + p["waist"] - 4} 300 Q{150 + 20} 296 {150 + 10} 302" fill="none" stroke="#7A2810" stroke-opacity=".5" stroke-width="1.4"/>')
        else:
            # hood rolled at the collar and a back yoke seam
            out.append(f'<path d="M{150 - 32} 140 Q150 116 {150 + 32} 140 Q150 160 {150 - 32} 140 Z" fill="#C9481F"/>')
            out.append(f'<path d="M{150 - p["sh"] + 6} 186 Q150 204 {150 + p["sh"] - 6} 186" fill="none" stroke="#7A2810" stroke-opacity=".6" stroke-width="1.6"/>')
        self.box('jacket', 150 - p['sh'] - 22, 112, 150 + p['sh'] + 22, 392)
        return out

    def gloves(self):
        out = []
        for side in 'lr':
            c, wrist = self.arm(side)
            s = -1 if side == 'l' else 1
            x, y = wrist
            w = c[4][2] + 1
            hand = [(x - w, y - 4), (x + w, y - 4), (x + w + 2, y + 22), (x + w - 2, y + 44), (x, y + 52), (x - w + 2, y + 44), (x - w - 2, y + 22)]
            out.append(f'<path d="{smooth_closed(hand, 0.4)}" fill="{self.grad("gloves")}"/>')
            # thumb on the inner side
            tx = x - s * (w + 2) if not self.back else x - s * (w - 2)
            out.append(f'<path d="{smooth_closed([(tx, y + 8), (tx - s * 8, y + 18), (tx - s * 7, y + 32), (tx + s * 2, y + 28)], 0.4)}" fill="#30363C"/>')
            out.append(f'<rect x="{fmt(x - w - 1)}" y="{fmt(y - 6)}" width="{fmt(2 * w + 2)}" height="9" rx="3" fill="#262B30"/>')
            out.append(f'<path d="M{fmt(x - w + 4)} {y + 30} q{w - 4} 5 {2 * w - 8} 0" fill="none" stroke="#14171A" stroke-opacity=".6" stroke-width="1.3"/>')
            self.box('gloves', x - w - 14, y - 10, x + w + 14, y + 56)
        return out

    def bala(self):
        hw = self.p['head_w']
        head = [(150, 18), (150 + hw - 4, 32), (150 + hw, 66), (150 + hw - 6, 100), (150 + 17, 120), (150 + 19, 146), (150 - 19, 146), (150 - 17, 120), (150 - hw + 6, 100), (150 - hw, 66), (150 - hw + 4, 32)]
        out = [f'<path d="{smooth_closed(head, 0.45)}" fill="{self.grad("bala")}"/>']
        if not self.back:
            out.append(f'<path d="M{150 - hw + 9} 58 Q150 50 {150 + hw - 9} 58 L{150 + hw - 10} 72 Q150 78 {150 - hw + 10} 72 Z" fill="#0D0F11"/>')
            out.append(f'<path d="M{150 - hw + 9} 58 Q150 50 {150 + hw - 9} 58" fill="none" stroke="#5F6871" stroke-width="1.5"/>')
            out.append(f'<path d="M{150 - 12} 100 Q150 106 {150 + 12} 100" fill="none" stroke="#14171A" stroke-opacity=".5" stroke-width="1.4"/>')
        else:
            out.append('<path d="M150 22 L150 140" stroke="#14171A" stroke-opacity=".45" stroke-width="1.4"/>')
        self.box('bala', 150 - hw - 22, 12, 150 + hw + 22, 150)
        return out

    def pack(self):
        p = self.p
        out = []
        if not self.back:
            for side in 'lr':
                s = -1 if side == 'l' else 1
                top = (150 + s * 30, 142)
                pts = [top, (150 + s * (p['chest'] - 22), 196), (150 + s * (p['chest'] - 16), 262), (150 + s * (p['waist'] - 6), 312)]
                out.append(f'<path d="{smooth_open(pts)}" fill="none" stroke="#1C2024" stroke-width="15" stroke-linecap="round"/>')
                out.append(f'<path d="{smooth_open(pts)}" fill="none" stroke="#3A4249" stroke-width="10" stroke-linecap="round"/>')
            # sternum strap with buckle and a slim hip belt
            out.append(f'<path d="M{150 - p["chest"] + 21} 226 L{150 + p["chest"] - 21} 226" stroke="#1C2024" stroke-width="6"/>')
            out.append('<rect x="143" y="221" width="14" height="10" rx="2" fill="#E4572E"/>')
            out.append(f'<path d="M{150 - p["waist"] - 6} 324 Q150 334 {150 + p["waist"] + 6} 324" fill="none" stroke="#1C2024" stroke-width="7"/>')
            out.append('<rect x="142" y="322" width="16" height="11" rx="2" fill="#111315"/>')
            self.box('pack', 150 - p['chest'] - 6, 132, 150 + p['chest'] + 6, 340)
        else:
            w = p['chest'] - 4
            body = [(150 - w + 10, 146), (150 + w - 10, 146), (150 + w, 178), (150 + w + 2, 330), (150 + w - 12, 362), (150 - w + 12, 362), (150 - w - 2, 330), (150 - w, 178)]
            out.append(f'<path d="{smooth_closed(body, 0.3)}" fill="{self.grad("pack")}"/>')
            lid = [(150 - w + 8, 144), (150 + w - 8, 144), (150 + w + 1, 176), (150, 186), (150 - w - 1, 176)]
            out.append(f'<path d="{smooth_closed(lid, 0.25)}" fill="#636C74"/>')
            out.append(f'<rect x="{150 - w + 18}" y="236" width="{2 * w - 36}" height="90" rx="16" fill="#6A737B" stroke="#3B4249" stroke-width="2"/>')
            out.append(f'<path d="M{150 - w + 18} 260 Q150 252 {150 + w - 18} 260" fill="none" stroke="#2A3036" stroke-width="2.2"/>')
            out.append(f'<path d="M{150 - w + 2} 214 L{150 - w + 22} 214 M{150 + w - 22} 214 L{150 + w - 2} 214 M{150 - w + 2} 300 L{150 - w + 20} 300 M{150 + w - 20} 300 L{150 + w - 2} 300" stroke="#1C2024" stroke-width="5"/>')
            out.append(f'<rect x="{150 - 22}" y="196" width="44" height="12" rx="3" fill="#E4572E"/>')
            out.append(f'<path d="M{150 - p["waist"] - 8} 340 Q150 352 {150 + p["waist"] + 8} 340" fill="none" stroke="#1C2024" stroke-width="7"/>')
            self.box('pack', 150 - w - 8, 138, 150 + w + 8, 364)
        return out

    def svg(self, names):
        def layer(part, items):
            return f'<g class="layer" data-part="{part}"><title>{names[part]}</title>{"".join(items)}</g>'
        order = ['pants', 'boots', 'jacket', 'gloves', 'bala', 'pack']
        parts = {k: getattr(self, k)() for k in order}
        body = self.body()
        if self.back:
            # from behind the pack sits over the jacket
            seq = ['pants', 'boots', 'jacket', 'gloves', 'bala', 'pack']
        else:
            seq = ['pants', 'boots', 'jacket', 'pack', 'gloves', 'bala']
        return ('<svg viewBox="0 0 300 760" width="300" height="760">' + self.defs() + self.stand() + body
                + ''.join(layer(k, parts[k]) for k in seq) + '</svg>')


def figure(g, lang='en'):
    label = {'en': {'f': 'Women’s mannequin with the VYFORO kit (placeholder)', 'm': 'Men’s mannequin with the VYFORO kit (placeholder)'},
             'ro': {'f': 'Manechin de femeie cu echipamentul VYFORO (provizoriu)', 'm': 'Manechin de bărbat cu echipamentul VYFORO (provizoriu)'}}[lang][g]
    names = NAMES[lang]
    front = Fig(g, False, f'{g}f').svg(names)
    back = Fig(g, True, f'{g}b').svg(names)
    return f'''<div class="figure" data-g="{g}" role="img" aria-label="{label}">
<div class="flip"><div class="face front">{front}</div><div class="face back">{back}</div></div>
</div>'''


def boxes():
    """Zoom targets for shop.js: [x, y, w, h] per part, front view, pack from the back."""
    out = {}
    for g in 'fm':
        fr, bk = Fig(g, False, 'x'), Fig(g, True, 'y')
        fr.svg(NAMES['en']); bk.svg(NAMES['en'])
        out[g] = {}
        for part in ['bala', 'jacket', 'gloves', 'pants', 'boots', 'pack']:
            x0, y0, x1, y1 = (bk if part == 'pack' else fr).boxes[part]
            out[g][part] = [round(x0), round(y0), round(x1 - x0), round(y1 - y0)]
    return out


if __name__ == '__main__':
    print(boxes())
