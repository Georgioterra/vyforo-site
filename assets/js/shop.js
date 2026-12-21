/* VYFORO shop: pick a mannequin and a category; the camera zooms onto that piece and lights it. */

/* Where each piece sits on the mannequin, in the figure's own 300 x 760 space:
   [x, y, width, height]. When real photos replace the placeholders, update these boxes. */
const BOXES = {
  f: { bala: [100, 12, 100, 138], jacket: [62, 112, 176, 282], gloves: [47, 380, 206, 66], pants: [86, 362, 128, 324], boots: [98, 660, 104, 64], pack: [88, 138, 124, 226] },
  m: { bala: [97, 12, 106, 138], jacket: [52, 112, 196, 282], gloves: [40, 380, 220, 66], pants: [87, 362, 126, 324], boots: [93, 660, 114, 64], pack: [80, 138, 140, 226] },
};

const PRODUCTS_EN = {
  '': { status: 'Collection', name: 'The full kit', text: 'Pick a piece to look closer. Switch between the women\u2019s and men\u2019s mannequin at any time.' },
  jacket: { status: 'Planned', name: 'Rain and wind jacket', text: 'A shell for wind and rain on exposed ridges. Details will follow.' },
  pants: { status: 'Planned', name: 'Trekking pants', text: 'Made for long days on the trail. Details will follow.' },
  boots: { status: 'Planned', name: 'Boots: low, mid and high', text: 'Three heights for different terrain. Details will follow.' },
  gloves: { status: 'Under consideration', name: 'Gloves', text: 'Being considered for the range.' },
  bala: { status: 'Planned', name: 'Balaclava', text: 'Face protection for cold wind and snow. Details will follow.' },
  pack: { status: 'In development', name: 'The 20-liter backpack', text: 'The first VYFORO product: practical, plenty of space, medium-sized.', link: ['backpack.html', 'See the backpack'] },
};
const PRODUCTS_RO = {
  '': { status: 'Colecție', name: 'Tot echipamentul', text: 'Alege o piesă ca s-o vezi de aproape. Poți schimba oricând între manechinul de femeie și cel de bărbat.' },
  jacket: { status: 'Planificat', name: 'Geacă de ploaie și vânt', text: 'O geacă pentru vânt și ploaie pe crestele expuse. Detaliile vor urma.' },
  pants: { status: 'Planificat', name: 'Pantaloni de trekking', text: 'Pentru zile lungi pe traseu. Detaliile vor urma.' },
  boots: { status: 'Planificat', name: 'Bocanci: joși, medii și înalți', text: 'Trei înălțimi pentru terenuri diferite. Detaliile vor urma.' },
  gloves: { status: 'În analiză', name: 'Mănuși', text: 'Luate în calcul pentru gamă.' },
  bala: { status: 'Planificat', name: 'Cagulă', text: 'Protecție pentru față în vânt rece și zăpadă. Detaliile vor urma.' },
  pack: { status: 'În dezvoltare', name: 'Rucsacul de 20 de litri', text: 'Primul produs VYFORO: practic, cu mult spațiu, de mărime medie.', link: ['backpack.html', 'Vezi rucsacul'] },
};
const IS_RO = document.documentElement.lang === 'ro';
const PRODUCTS = IS_RO ? PRODUCTS_RO : PRODUCTS_EN;
const DEFAULT_LINK = IS_RO ? ['index.html#join', 'Urmărește lansarea'] : ['index.html#join', 'Follow the launch'];

const viewer = document.getElementById('viewer');
const cam = document.getElementById('cam');
const state = { gender: 'f', cat: '' };
const PHOTO = window.SHOP_PHOTO || null;  // photographed mannequins, when present
if (PHOTO) { BOXES.f = PHOTO.f.boxes; BOXES.m = PHOTO.m.boxes; }
let FW = 300, FH = 760;
function frame() { if (PHOTO) { [FW, FH] = PHOTO[state.gender].size; } }

function layout() {
  frame();
  const vw = viewer.clientWidth, vh = viewer.clientHeight;
  let s, tx, ty;
  const box = state.cat ? BOXES[state.gender][state.cat] : null;
  if (!box) {
    s = (vh * 0.9) / FH;
    tx = vw / 2 - s * FW / 2;
    ty = vh * 0.05;
  } else {
    const [x, y, w, h] = box;
    s = Math.min((vw * 0.72) / w, (vh * 0.6) / h, ((vh * 0.9) / FH) * 2.8);
    tx = vw / 2 - s * (x + w / 2);
    ty = vh / 2 - s * (y + h / 2);
  }
  cam.style.transform = `translate(${tx.toFixed(1)}px, ${ty.toFixed(1)}px) scale(${s.toFixed(4)})`;
}

/* Two ways to show the chosen piece. Default: zoom and dim everything outside a rounded box (.spot).
   With ?highlight=contour: dim the whole photo and draw only the piece, through its mask, with a glow. */
const CONTOUR = !!(PHOTO && PHOTO.masks) && new URLSearchParams(location.search).get('highlight') === 'contour';
const PIECES = ['gloves', 'bala', 'boots', 'pack', 'jacket', 'pants'];  // order for clicks: small pieces first
const maskURL = (g, view, part) => `${PHOTO.masks}${g}-${view}-${part}.png${PHOTO.masks_v || ''}`;
const MASKS = {};  // 'f-front-jacket' -> { data, w, h } once loaded
function loadMask(g, view, part) {
  const key = `${g}-${view}-${part}`;
  if (MASKS[key] !== undefined) return;
  MASKS[key] = null;
  const img = new Image();
  img.onload = () => {
    try {
      const c = document.createElement('canvas');
      c.width = img.naturalWidth; c.height = img.naturalHeight;
      const ctx = c.getContext('2d', { willReadFrequently: true });
      ctx.drawImage(img, 0, 0);
      MASKS[key] = { data: ctx.getImageData(0, 0, c.width, c.height).data, w: c.width, h: c.height };
    } catch (e) { /* the boxes still answer clicks */ }
  };
  img.src = maskURL(g, view, part);
}
function pieceAt(fig, e) {
  const r = fig.getBoundingClientRect();
  const fx = (e.clientX - r.left) / r.width, fy = (e.clientY - r.top) / r.height;
  if (fx < 0 || fy < 0 || fx > 1 || fy > 1) return null;
  const view = viewer.classList.contains('show-back') ? 'back' : 'front';
  for (const part of PIECES) {
    const m = MASKS[`${fig.dataset.g}-${view}-${part}`];
    if (!m) continue;
    const i = (Math.min(m.h - 1, Math.floor(fy * m.h)) * m.w + Math.min(m.w - 1, Math.floor(fx * m.w))) * 4;
    if (m.data[i + 3] > 127) return part;
  }
  return null;
}
function light(fig, view) {
  if (!fig) return;
  const layers = fig.querySelectorAll('.lit');
  const key = state.cat ? `${view}-${state.cat}` : '';
  const cur = fig.querySelector('.lit.on');
  if ((cur ? cur.dataset.key : '') === key) return;
  layers.forEach((l) => l.classList.remove('on'));
  if (!key) return;
  const next = layers[0] === cur ? layers[1] : layers[0];
  next.dataset.key = key;
  let cut = next.firstElementChild;
  if (!cut) { cut = document.createElement('i'); next.appendChild(cut); }
  const photo = fig.querySelector(`img.${view}`);
  const m = `url("${maskURL(fig.dataset.g, view, state.cat)}")`;
  cut.style.backgroundImage = `url("${photo.currentSrc || photo.src}")`;
  cut.style.webkitMaskImage = m;
  cut.style.maskImage = m;
  next.classList.add('on');
}
if (CONTOUR) {
  viewer.classList.add('contour');
  for (const g of ['f', 'm']) for (const v of ['front', 'back']) for (const p of PIECES) loadMask(g, v, p);
  viewer.querySelectorAll('.pfig').forEach((fig) => {
    // a click on a piece goes by its outline; elsewhere the boxes (.hit) still answer
    fig.addEventListener('click', (e) => {
      const part = pieceAt(fig, e);
      if (!part) return;
      e.stopPropagation();
      e.preventDefault();
      state.cat = state.cat === part ? '' : part;
      render();
    }, true);
    fig.addEventListener('pointermove', (e) => fig.classList.toggle('over', !!pieceAt(fig, e)));
  });
  // keep the outline version when switching language
  document.querySelectorAll('a.lang').forEach((a) => { a.href += (a.href.includes('?') ? '&' : '?') + 'highlight=contour'; });
}

let turnTimer = 0;
function render() {
  viewer.dataset.gender = state.gender;
  viewer.dataset.cat = state.cat;
  viewer.classList.toggle('focus', !!state.cat);
  const wasBack = viewer.classList.contains('show-back');
  const toBack = state.cat === 'pack';
  const fig = viewer.querySelector(`.pfig[data-g="${state.gender}"]`);
  const turn = fig && fig.querySelector('video.turn');
  // a new choice cancels a turn still playing, so its end cannot swap the photo under another piece
  window.clearTimeout(turnTimer);
  viewer.querySelectorAll('.pfig.turning').forEach((f) => { const t = f.querySelector('video.turn'); t.onended = null; t.pause(); f.classList.remove('turning'); });
  if (turn && toBack && !wasBack && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    // play the turn clip, then rest on the back photo
    fig.classList.add('turning');
    turn.currentTime = 0;
    turn.play().catch(() => {});
    turn.onended = () => { viewer.classList.add('show-back'); fig.classList.remove('turning'); };
    turnTimer = window.setTimeout(() => turn.onended && turn.onended(), 4500);
  } else {
    viewer.classList.toggle('show-back', toBack);
  }
  if (CONTOUR) {
    viewer.querySelectorAll('.pfig').forEach((f) => { if (f !== fig) f.querySelectorAll('.lit').forEach((l) => l.classList.remove('on')); });
    light(fig, toBack ? 'back' : 'front');
  }
  if (fig) {
    const spot = fig.querySelector('.spot');
    const b = BOXES[state.gender][state.cat];
    if (spot && b) { const pad = 18; Object.assign(spot.style, { left: `${b[0] - pad}px`, top: `${b[1] - pad}px`, width: `${b[2] + pad * 2}px`, height: `${b[3] + pad * 2}px` }); }
  }
  viewer.querySelectorAll('.layer').forEach((el) => el.classList.toggle('on', el.dataset.part === state.cat));
  document.querySelectorAll('[data-gender]').forEach((b) => { if (b.tagName === 'BUTTON') b.setAttribute('aria-pressed', String(b.dataset.gender === state.gender)); });
  document.querySelectorAll('.chip').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.cat === state.cat)));
  const p = PRODUCTS[state.cat];
  document.getElementById('pStatus').textContent = p.status;
  document.getElementById('pName').textContent = p.name;
  document.getElementById('pText').textContent = p.text;
  const a = document.getElementById('pAction');
  a.innerHTML = '';
  const link = document.createElement('a');
  link.className = 'btn';
  [link.href, link.textContent] = p.link || DEFAULT_LINK;
  a.appendChild(link);
  layout();
}

document.querySelectorAll('button[data-gender]').forEach((b) => b.addEventListener('click', () => { state.gender = b.dataset.gender; render(); }));
document.querySelectorAll('.chip').forEach((b) => b.addEventListener('click', () => { state.cat = b.dataset.cat; render(); }));
viewer.querySelectorAll('.layer, .hit').forEach((el) => el.addEventListener('click', () => {
  state.cat = state.cat === el.dataset.part ? '' : el.dataset.part;
  render();
}));
document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && state.cat) { state.cat = ''; render(); } });
new ResizeObserver(layout).observe(viewer);
render();
