/* VYFORO shop: pick a mannequin and a category; the camera zooms onto that piece and lights it. */

/* Where each piece sits on the mannequin, in the figure's own 300 x 760 space:
   [x, y, width, height]. When real photos replace the placeholders, update these boxes. */
const BOXES = {
  f: { bala: [96, 12, 108, 132], jacket: [40, 104, 220, 248], gloves: [30, 312, 240, 64], pants: [92, 310, 116, 350], boots: [70, 636, 160, 98], pack: [86, 120, 128, 226] },
  m: { bala: [96, 12, 108, 132], jacket: [28, 104, 244, 248], gloves: [18, 312, 264, 64], pants: [92, 310, 116, 350], boots: [76, 636, 148, 98], pack: [74, 120, 152, 226] },
};

const PRODUCTS = {
  '': { status: 'Collection', name: 'The full kit', text: 'Pick a piece to look closer. Switch between the women’s and men’s mannequin at any time.' },
  jacket: { status: 'Planned', name: 'Rain and wind jacket', text: 'A shell for wind and rain on exposed ridges. Details will follow.' },
  pants: { status: 'Planned', name: 'Trekking pants', text: 'Made for long days on the trail. Details will follow.' },
  boots: { status: 'Planned', name: 'Boots: low, mid and high', text: 'Three heights for different terrain. Details will follow.' },
  gloves: { status: 'Under consideration', name: 'Gloves', text: 'Being considered for the range.' },
  bala: { status: 'Planned', name: 'Balaclava', text: 'Face protection for cold wind and snow. Details will follow.' },
  pack: { status: 'In development', name: 'The 20-liter backpack', text: 'The first VYFORO product: practical, plenty of space, medium-sized.', link: ['backpack.html', 'See the backpack'] },
};

const viewer = document.getElementById('viewer');
const cam = document.getElementById('cam');
const state = { gender: 'f', cat: '' };
const FW = 300, FH = 760;

function layout() {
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
  viewer.classList.toggle('show-back', state.cat === 'pack');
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
  [link.href, link.textContent] = p.link || ['index.html#join', 'Follow the launch'];
  a.appendChild(link);
  layout();
}

document.querySelectorAll('button[data-gender]').forEach((b) => b.addEventListener('click', () => { state.gender = b.dataset.gender; render(); }));
document.querySelectorAll('.chip').forEach((b) => b.addEventListener('click', () => { state.cat = b.dataset.cat; render(); }));
viewer.querySelectorAll('.layer').forEach((el) => el.addEventListener('click', () => {
  state.cat = state.cat === el.dataset.part ? '' : el.dataset.part;
  render();
}));
document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && state.cat) { state.cat = ''; render(); } });
new ResizeObserver(layout).observe(viewer);
render();
