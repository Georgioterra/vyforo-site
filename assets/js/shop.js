/* VYFORO shop. A black stage forms on the lake with both mannequins on it. Choosing one leaves only that
   mannequin, with the pieces and the product panel; choosing a piece zooms onto it and lights it. */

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

const shop = document.getElementById('shop');
const stage = document.getElementById('stage');
const cam = document.getElementById('cam');
const podium = document.getElementById('podium');
const PHOTO = window.SHOP_PHOTO;
const V = window.VYFORO || {};
const state = { mode: 'duo', gender: 'f', cat: '' };
const figOf = (g) => stage.querySelector(`.pfig[data-g="${g}"]`);

/* Figures live in a 1200 px wide space: top of the head at y 175, soles at 1466, middle at x 600. */
const HEAD = 175, SOLE = 1466, MID = 600, BODY = 470;
function layout() {
  const W = stage.clientWidth, H = stage.clientHeight;
  if (!W || !H) return;
  const wide = W > 980, duo = state.mode === 'duo';
  const floor = H * (duo ? (wide ? 0.79 : 0.77) : (wide ? 0.88 : 0.92));
  const s = duo
    ? Math.min((H * (wide ? 0.6 : 0.56)) / (SOLE - HEAD), (W * 0.9) / (BODY * 2.05))
    : Math.min((H * (wide ? 0.76 : 0.82)) / (SOLE - HEAD), (W * 0.8) / BODY);
  const gap = duo ? Math.max(BODY * 0.52 * s, Math.min(W * 0.11, BODY * 0.8 * s)) : 0;
  const at = {};
  for (const g of ['f', 'm']) {
    const side = g === 'f' ? -1 : 1;
    const x = W / 2 + (duo ? side * gap : (g === state.gender ? 0 : side * W * 0.16));
    at[g] = [x - MID * s, floor - SOLE * s];
    figOf(g).style.transform = `translate(${at[g][0].toFixed(1)}px, ${at[g][1].toFixed(1)}px) scale(${s.toFixed(4)})`;
  }
  const pw = duo ? Math.min(W * 0.96, (gap * 2 + BODY * s) * 1.5) : Math.min(W * 0.86, BODY * s * 1.7);
  podium.style.transform = `translate(${(W / 2).toFixed(1)}px, ${floor.toFixed(1)}px) scale(${(pw / 1000).toFixed(4)})`;
  stage.style.setProperty('--k', (1 / s).toFixed(3));  // keeps the tags at reading size
  // the camera: closer to the chosen piece
  let z = 1, tx = 0, ty = 0;
  if (state.cat) {
    const [x, y, w, h] = PHOTO[state.gender].boxes[state.cat];
    const room = wide ? Math.min(W - 760, W * 0.46) : W * 0.86;
    z = Math.max(1, Math.min(room / (w * s), (H * 0.68) / (h * s), 2.5));
    tx = W / 2 - z * (at[state.gender][0] + (x + w / 2) * s);
    ty = H / 2 - z * (at[state.gender][1] + (y + h / 2) * s);
  }
  cam.style.transform = `translate(${tx.toFixed(1)}px, ${ty.toFixed(1)}px) scale(${z.toFixed(4)})`;
}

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
  const view = shop.classList.contains('show-back') ? 'back' : 'front';
  for (const part of PIECES) {
    const m = MASKS[`${fig.dataset.g}-${view}-${part}`];
    if (!m) continue;
    const i = (Math.min(m.h - 1, Math.floor(fy * m.h)) * m.w + Math.min(m.w - 1, Math.floor(fx * m.w))) * 4;
    if (m.data[i + 3] > 127) return part;
  }
  return null;
}
const pieceURL = (g, cat) => `${PHOTO.pieces}${g}-${cat === 'pack' ? 'back' : 'front'}-${cat}.webp${PHOTO.pieces_v}`;
const READY = {};
function getPiece(g, cat) {  // resolves when the cut-out is decoded, so it never pops in half drawn
  const u = pieceURL(g, cat);
  if (!READY[u]) { const i = new Image(); i.src = u; READY[u] = (i.decode ? i.decode() : Promise.resolve()).catch(() => {}); }
  return READY[u];
}
function light(fig) {
  if (!fig) return;
  const layers = fig.querySelectorAll('.lit');
  const cat = state.cat, g = fig.dataset.g, key = cat ? `${cat === 'pack' ? 'back' : 'front'}-${cat}` : '';
  const cur = fig.querySelector('.lit.on');
  fig.dataset.want = key;
  if ((cur ? cur.dataset.key : '') === key) return;
  layers.forEach((l) => l.classList.remove('on'));
  if (!key) return;
  const next = layers[0] === cur ? layers[1] : layers[0];
  getPiece(g, cat).then(() => {
    if (fig.dataset.want !== key) return;  // another piece was chosen meanwhile
    const [x, y, w, h] = PHOTO[g].cut[cat];
    next.dataset.key = key;
    next.src = pieceURL(g, cat);
    Object.assign(next.style, { left: `${x}px`, top: `${y}px`, width: `${w}px`, height: `${h}px` });
    next.classList.add('on');
  });
}
/* what one mannequin needs, loaded only after it is chosen (or shortly before) */
const WARM = {};
function warm(g) {
  if (WARM[g]) return;
  WARM[g] = true;
  const fig = figOf(g);
  fig.querySelectorAll('img[data-src]').forEach((i) => { i.src = i.dataset.src; });
  for (const p of PIECES) { loadMask(g, 'front', p); loadMask(g, 'back', p); getPiece(g, p); }
  // Safari cannot show clips with transparency: there the back photo simply fades in
  if (V.loadClip && !V.reduceMotion && !V.SAVE && !('GestureEvent' in window)) V.loadClip(fig.querySelector('.turn'));
}

let turnTimer = 0;
function stopTurn() {
  window.clearTimeout(turnTimer);
  stage.querySelectorAll('.pfig').forEach((f) => { const t = f.querySelector('.turn'); t.onended = null; t.pause(); f.classList.remove('turning'); });
}
function turnTo(fig, back) {
  const t = fig.querySelector('.turn');
  const was = shop.classList.contains('show-back');
  stopTurn();
  if (!back || was || t.readyState < 3) { shop.classList.toggle('show-back', back); return; }
  const end = () => {
    if (!fig.classList.contains('turning')) return;
    window.clearTimeout(turnTimer);
    t.onended = null;
    shop.classList.add('show-back');  // the back photo is under the last frame before the clip goes away
    requestAnimationFrame(() => requestAnimationFrame(() => fig.classList.remove('turning')));
  };
  t.currentTime = 0;
  t.onended = end;
  t.play().then(() => { if (state.cat === 'pack' && fig.dataset.g === state.gender) { fig.classList.add('turning'); turnTimer = window.setTimeout(end, 4600); } })
    .catch(() => shop.classList.add('show-back'));
}

function render() {
  Object.assign(shop.dataset, { mode: state.mode, gender: state.gender, cat: state.cat });
  shop.classList.toggle('focus', !!state.cat);
  const fig = figOf(state.gender);
  if (state.mode === 'solo') warm(state.gender);
  turnTo(fig, state.cat === 'pack');
  stage.querySelectorAll('.pfig').forEach((f) => { if (f !== fig) { f.dataset.want = ''; f.querySelectorAll('.lit').forEach((l) => l.classList.remove('on')); } });
  light(fig);
  document.querySelectorAll('.seg button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.pick === state.gender)));
  document.querySelectorAll('.chip').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.cat === state.cat)));
  const row = document.querySelector('.chips'), on = row.querySelector('[aria-pressed="true"]');
  if (row.scrollWidth > row.clientWidth) row.scrollTo({ left: on.offsetLeft - row.offsetLeft - (row.clientWidth - on.offsetWidth) / 2, behavior: 'smooth' });
  const p = PRODUCTS[state.cat];
  document.getElementById('pCount').textContent = state.cat ? `${ORDER.indexOf(state.cat) + 1} / ${ORDER.length}` : `${ORDER.length}`;
  document.getElementById('pStatus').textContent = p.status;
  document.getElementById('pName').textContent = p.name;
  document.getElementById('pText').textContent = p.text;
  const link = document.createElement('a');
  link.className = 'btn';
  [link.href, link.textContent] = p.link || DEFAULT_LINK;
  document.getElementById('pAction').replaceChildren(link);
  layout();
}
/* previous / next piece */
const ORDER = ['jacket', 'pants', 'boots', 'gloves', 'bala', 'pack'];
function step(d) {
  const i = ORDER.indexOf(state.cat);
  state.cat = ORDER[i < 0 ? (d > 0 ? 0 : ORDER.length - 1) : (i + d + ORDER.length) % ORDER.length];
  render();
}
document.getElementById('pPrev').addEventListener('click', () => step(-1));
document.getElementById('pNext').addEventListener('click', () => step(1));
function pick(g, byKey) {
  if (g) Object.assign(state, { mode: 'solo', gender: g }); else Object.assign(state, { mode: 'duo', cat: '' });
  hover('');
  shop.classList.add('settled');
  void stage.offsetWidth;  // transitions are on from here
  render();
  if (byKey) (g ? shop.querySelector(`.seg [data-pick="${g}"]`) : shop.querySelector(`.duo [data-pick="${state.gender}"]`)).focus({ preventScroll: true });
}
const choose = (cat) => { state.cat = state.cat === cat ? '' : cat; render(); };
function hover(g) { shop.dataset.hover = state.mode === 'duo' ? g : ''; }

shop.querySelectorAll('[data-pick]').forEach((b) => {
  b.addEventListener('click', (e) => pick(b.dataset.pick, e.detail === 0));
  if (b.closest('.duo')) {
    b.addEventListener('pointerenter', () => { hover(b.dataset.pick); warm(b.dataset.pick); });
    b.addEventListener('pointerleave', () => hover(''));
  }
});
document.querySelectorAll('.chip').forEach((b) => b.addEventListener('click', () => { state.cat = b.dataset.cat; render(); }));
stage.querySelectorAll('.pfig').forEach((fig) => {
  const g = fig.dataset.g;
  fig.addEventListener('click', (e) => {
    if (state.mode === 'duo') { pick(g); return; }
    // a click on a piece goes by its outline; elsewhere the boxes (.hit) still answer
    const mark = e.target.closest('.mark'), hit = e.target.closest('.hit');
    const part = mark ? mark.dataset.part : (pieceAt(fig, e) || (hit && hit.dataset.part));
    if (part) choose(part);
  });
  fig.addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') { hover(g); fig.classList.toggle('over', state.mode === 'duo' || !!pieceAt(fig, e)); } });
  fig.addEventListener('pointerleave', () => { hover(''); fig.classList.remove('over'); });
});
document.addEventListener('keydown', (e) => {
  if (state.mode === 'solo' && (e.key === 'ArrowRight' || e.key === 'ArrowLeft') && !e.target.closest('input, textarea')) { step(e.key === 'ArrowRight' ? 1 : -1); return; }
  if (e.key !== 'Escape') return;
  if (state.cat) { state.cat = ''; render(); } else if (state.mode === 'solo') pick('', true);
});
new ResizeObserver(layout).observe(stage);
render();

/* the stage forms once both mannequins are ready to be shown (never waits more than 2.5 s) */
const fronts = [...stage.querySelectorAll('.front, .df')].map((i) => (i.decode ? i.decode().catch(() => {}) : null));
Promise.race([Promise.all(fronts), new Promise((r) => window.setTimeout(r, 2500))]).then(() => {
  requestAnimationFrame(() => { shop.classList.add('ready'); window.setTimeout(() => shop.classList.add('settled'), 1900); });
});
window.addEventListener('load', () => window.setTimeout(() => { warm('f'); window.setTimeout(() => warm('m'), 1500); }, 2500));
