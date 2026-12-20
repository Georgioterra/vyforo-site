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

function render() {
  viewer.dataset.gender = state.gender;
  viewer.dataset.cat = state.cat;
  viewer.classList.toggle('focus', !!state.cat);
  const wasBack = viewer.classList.contains('show-back');
  const toBack = state.cat === 'pack';
  const fig = viewer.querySelector(`.pfig[data-g="${state.gender}"]`);
  const turn = fig && fig.querySelector('video.turn');
  if (turn && toBack && !wasBack && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    // play the turn clip, then rest on the back photo
    fig.classList.add('turning');
    turn.currentTime = 0;
    turn.play().catch(() => {});
    turn.onended = () => { viewer.classList.add('show-back'); fig.classList.remove('turning'); };
    window.setTimeout(() => turn.onended && turn.onended(), 4500);
  } else {
    viewer.classList.toggle('show-back', toBack);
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
