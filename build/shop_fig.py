# Placeholder mannequins drawn as layers. Each garment is its own layer (data-part),
# so real photo cutouts can replace them one for one later.
COL = {'bala': '#5A626A', 'jacket': '#E4572E', 'gloves': '#7A838B', 'pants': '#3A424A', 'boots': '#2C333A', 'pack': '#8A939B'}
NAMES = {'en': {'bala': 'Balaclava', 'jacket': 'Jacket', 'gloves': 'Gloves', 'pants': 'Pants', 'boots': 'Boots', 'pack': 'Backpack'},
         'ro': {'bala': 'Cagulă', 'jacket': 'Geacă', 'gloves': 'Mănuși', 'pants': 'Pantaloni', 'boots': 'Bocanci', 'pack': 'Rucsac'}}
LANG = ['en']


def layer(part, inner):
    return f'<g class="layer" data-part="{part}" style="color:{COL[part]}"><title>{NAMES[LANG[0]][part]}</title>{inner}</g>'


def fig(m, back):
    sx = 88 if m else 100
    hx = 118 if m else 112
    sw = 2 * (150 - sx)
    pw = 54 if m else 50
    lw = 36 if m else 32
    L = []
    # neutral mannequin body under the gear
    L.append(f'<g class="body" fill="#2A3036"><rect x="136" y="96" width="28" height="30"/></g>')
    L.append(layer('pants', f'<path d="M{hx} 318 L{300-hx} 318 L{300-hx-6} 380 L{hx+6} 380 Z" fill="currentColor"/><line x1="{hx+16}" y1="350" x2="{hx+10}" y2="650" stroke="currentColor" stroke-width="{pw}" stroke-linecap="round"/><line x1="{300-hx-16}" y1="350" x2="{300-hx-10}" y2="650" stroke="currentColor" stroke-width="{pw}" stroke-linecap="round"/>'))
    L.append(layer('boots', f'<path d="M{hx-8} 650 L{hx+34} 650 L{hx+36} 722 L{hx-30} 722 Q{hx-34} 706 {hx-8} 698 Z" fill="currentColor"/><path d="M{300-hx+8} 650 L{300-hx-34} 650 L{300-hx-36} 722 L{300-hx+30} 722 Q{300-hx+34} 706 {300-hx+8} 698 Z" fill="currentColor"/>'))
    L.append(layer('jacket', f'<line x1="{sx+8}" y1="146" x2="{sx-30}" y2="326" stroke="currentColor" stroke-width="{lw}" stroke-linecap="round"/><line x1="{300-sx-8}" y1="146" x2="{300-sx+30}" y2="326" stroke="currentColor" stroke-width="{lw}" stroke-linecap="round"/><path d="M{sx} 132 Q150 112 {300-sx} 132 L{300-hx+4} 336 L{hx-4} 336 Z" fill="currentColor"/>'))
    L.append(layer('gloves', f'<ellipse cx="{sx-34}" cy="346" rx="17" ry="22" fill="currentColor"/><ellipse cx="{300-sx+34}" cy="346" rx="17" ry="22" fill="currentColor"/>'))
    eye = '' if back else '<rect x="126" y="52" width="48" height="12" rx="6" fill="#13161A"/>'
    L.append(layer('bala', f'<ellipse cx="150" cy="62" rx="34" ry="42" fill="currentColor"/><path d="M122 96 L178 96 L190 134 Q150 118 110 134 Z" fill="currentColor"/>{eye}'))
    if back:
        pk = f'<rect x="{sx+10}" y="138" width="{sw-20}" height="190" rx="26" fill="currentColor"/><rect x="{sx+26}" y="196" width="{sw-52}" height="70" rx="12" fill="none" stroke="#13161A" stroke-opacity=".45" stroke-width="3"/><line x1="{sx+16}" y1="168" x2="{300-sx-16}" y2="168" stroke="#E4572E" stroke-width="5" stroke-linecap="round"/>'
    else:
        pk = f'<path d="M{sx+22} 134 L{sx+34} 300" stroke="currentColor" stroke-width="12" stroke-linecap="round" fill="none"/><path d="M{300-sx-22} 134 L{300-sx-34} 300" stroke="currentColor" stroke-width="12" stroke-linecap="round" fill="none"/><line x1="{sx+34}" y1="226" x2="{300-sx-34}" y2="226" stroke="currentColor" stroke-width="8" stroke-linecap="round"/>'
    L.append(layer('pack', pk))
    return '<svg viewBox="0 0 300 760" width="300" height="760">' + ''.join(L) + '</svg>'


def figure(g, lang='en'):
    LANG[0] = lang
    label = {'en': {'f': 'Women\u2019s mannequin with the VYFORO kit (placeholder)', 'm': 'Men\u2019s mannequin with the VYFORO kit (placeholder)'},
             'ro': {'f': 'Manechin de femeie cu echipamentul VYFORO (provizoriu)', 'm': 'Manechin de bărbat cu echipamentul VYFORO (provizoriu)'}}[lang][g]
    return f'''<div class="figure" data-g="{g}" role="img" aria-label="{label}">
<div class="flip"><div class="face front">{fig(g == 'm', False)}</div><div class="face back">{fig(g == 'm', True)}</div></div>
</div>'''


