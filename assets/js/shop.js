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
const panel = document.querySelector('.shop-panel'), chipRow = document.querySelector('.chips');
let kitFloor = 0;  // phones: where the row of pieces begins while the whole kit is shown
function layout() {
  const W = stage.clientWidth, H = stage.clientHeight;
  if (!W || !H) return;
  const wide = W > 980, duo = state.mode === 'duo', low = !wide && W > H * 1.3;  // low: a phone held sideways
  // phones: the free area between the switch on top and the row of pieces or the product card
  const T = 62;
  let L = 0, Rt = W, B = H;
  if (!wide && !duo) {
    if (!state.cat) kitFloor = chipRow.offsetTop;
    if (state.cat && low) Rt = panel.offsetLeft; else if (state.cat) B = panel.offsetTop;
  }
  const kitB = (kitFloor || H - 96) - (low ? 0 : 30);  // room for the hint above the pieces
  const s = duo
    ? Math.min((H * (low ? 0.7 : wide ? 0.6 : 0.56)) / (SOLE - HEAD), (W * 0.9) / (BODY * 2.05))
    : wide ? Math.min((H * 0.76) / (SOLE - HEAD), (W * 0.8) / BODY) : Math.min((kitB - T) / (SOLE - HEAD + 90), (W * 0.8) / BODY);
  const floor = duo ? H * (low ? 0.88 : wide ? 0.79 : 0.77) : wide ? H * 0.88 : kitB - BODY * 1.7 * s * 0.11;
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
    const top = wide ? 0 : low ? 8 : T - 6, room = wide ? Math.min(W - 760, W * 0.46) : (Rt - L) * 0.88;
    z = Math.max(1, Math.min(room / (w * s), ((B - top) * (wide ? 0.68 : 0.9)) / (h * s), wide ? 2.5 : 3.4));
    tx = (L + Rt) / 2 - z * (at[state.gender][0] + (x + w / 2) * s);
    ty = (top + B) / 2 - z * (at[state.gender][1] + (y + h / 2) * s);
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
  loadTurn(g);
}

/* the turn: 36 transparent pictures per mannequin, drawn one at a time. It plays when the backpack is
   chosen, and follows the finger or the mouse when the whole kit is shown. */
const TURN = { f: { pos: 0 }, m: { pos: 0 } }, N = 36;
/* pos goes from -1 (turned all the way to the left) through 0 (front) to 1 (to the right). Her pictures turn to the
   right, his to the left; the other way round is the same pictures mirrored, so the mannequin follows the finger. */
const WAY = { f: 1, m: -1 };
function loadTurn(g) {
  const t = TURN[g];
  if (t.asked) return;
  t.asked = true;
  const urls = Array.from({ length: N }, (_, i) => `${PHOTO.turn}${g}/${String(i).padStart(3, '0')}.webp${PHOTO.turn_v}`);
  V.loadFrames(urls).then((got) => { t.frames = got; t.ready = got.length > 8; });
}
function showTurn(g, pos) {
  const t = TURN[g], c = figOf(g).querySelector('.turn'), f = Math.round(Math.abs(pos) * (t.frames.length - 1));
  const flip = pos * WAY[g] < 0, key = flip ? -f : f;
  t.pos = pos;
  if (t.last === key) return;
  t.last = key;
  const ctx = c.getContext('2d');
  ctx.clearRect(0, 0, c.width, c.height);
  if (flip) ctx.setTransform(-1, 0, 0, 1, c.width, 0);
  ctx.drawImage(t.frames[f], 0, 0, c.width, c.height);
  ctx.setTransform(1, 0, 0, 1, 0, 0);
}
V.turnState = () => ['f', 'm'].map((g) => `${g} ${TURN[g].ready ? 'ready' : TURN[g].asked ? 'loading' : 'waiting'} ${TURN[g].frames ? TURN[g].frames.length : 0}/${N} at ${TURN[g].pos.toFixed(2)}`).join(', ');
let spinning = 0, wasGender = '';
function stopTurn() { cancelAnimationFrame(spinning); }
function rest(fig, back) {  // the sharp photo is already under the last frame before the frames go away
  shop.classList.toggle('show-back', back);
  requestAnimationFrame(() => requestAnimationFrame(() => fig.classList.remove('turning')));
}
function spin(g, to, ms) {
  stopTurn();
  const fig = figOf(g), from = TURN[g].pos;
  let t0 = 0;
  showTurn(g, from);
  fig.classList.add('turning');
  const go = (now) => {
    t0 = t0 || now;
    const k = Math.min(1, (now - t0) / ms), e = k < 0.5 ? 2 * k * k : 1 - ((2 - 2 * k) ** 2) / 2;
    showTurn(g, from + (to - from) * e);
    if (k < 1) spinning = requestAnimationFrame(go); else rest(fig, to !== 0);
  };
  spinning = requestAnimationFrame(go);
}
function turnTo(fig, back) {  // with reduced motion the mannequin turns only by hand
  const g = fig.dataset.g, t = TURN[g], to = back ? WAY[g] : 0, other = g === 'f' ? 'm' : 'f';
  figOf(other).classList.remove('turning'); TURN[other].pos = 0;
  if (!t.ready || V.reduceMotion || wasGender !== g) { stopTurn(); fig.classList.remove('turning'); t.pos = to; shop.classList.toggle('show-back', back); }
  else if (t.pos !== to) spin(g, to, back ? 1700 : 800);
  wasGender = g;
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
  thumbs();
  layout();
}

/* close-ups of the chosen piece: where the mark and the name sit. A row of small pictures in the panel;
   one opens the viewer, which is swiped (or stepped with the arrows) one picture at a time. */
const SHOTS = window.SHOP_SHOTS || {};
const shotBox = document.getElementById('pShots'), shotRow = document.getElementById('pShotRow');
const viewer = document.getElementById('viewer'), vTrack = document.getElementById('vTrack');
let shotKey = '', shownShots = [], viewerPushed = false;
function thumbs() {
  const list = (SHOTS[state.cat] || {})[state.gender] || [];
  const key = list.length ? `${state.cat}-${state.gender}` : '';
  if (key === shotKey) return;
  shotKey = key; shownShots = list;
  shotBox.hidden = !list.length;
  shotRow.replaceChildren(...list.map((s, i) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.setAttribute('aria-label', `${window.SHOP_SHOTS_OPEN || ''} ${i + 1}: ${s.cap}`);
    const im = document.createElement('img');
    Object.assign(im, { src: s.src, alt: '', width: s.w, height: s.h, decoding: 'async' });
    b.append(im);
    b.addEventListener('click', () => openViewer(i));
    return b;
  }));
}
function shotAt() { return Math.max(0, Math.min(shownShots.length - 1, Math.round(vTrack.scrollLeft / Math.max(1, vTrack.clientWidth)))); }
function caption() {
  const i = shotAt(), s = shownShots[i];
  if (!s) return;
  document.getElementById('vCap').textContent = s.cap;
  document.getElementById('vCount').textContent = `${i + 1} / ${shownShots.length}`;
}
function openViewer(i) {
  vTrack.replaceChildren(...shownShots.map((s) => {
    const f = document.createElement('figure');
    const im = document.createElement('img');
    Object.assign(im, { src: s.src, alt: s.cap, width: s.w, height: s.h, decoding: 'async' });
    f.append(im);
    return f;
  }));
  viewer.showModal();
  vTrack.scrollTo({ left: i * vTrack.clientWidth, behavior: 'instant' });
  caption();
  history.pushState({ shop: 3, cat: state.cat }, ''); viewerPushed = true;
}
function closeViewer() {
  if (viewerPushed) { viewerPushed = false; history.back(); } else if (viewer.open) viewer.close();
}
function stepShot(d) {
  const i = Math.max(0, Math.min(shownShots.length - 1, shotAt() + d));
  vTrack.scrollTo({ left: i * vTrack.clientWidth, behavior: V.reduceMotion ? 'instant' : 'smooth' });
}
vTrack.addEventListener('scroll', () => requestAnimationFrame(caption), { passive: true });
document.getElementById('vPrev').addEventListener('click', () => stepShot(-1));
document.getElementById('vNext').addEventListener('click', () => stepShot(1));
document.getElementById('vClose').addEventListener('click', closeViewer);
viewer.addEventListener('cancel', (e) => { e.preventDefault(); closeViewer(); });  // Escape
viewer.addEventListener('click', (e) => { if (e.target === viewer || e.target.tagName === 'FIGURE') closeViewer(); });
window.addEventListener('resize', () => { if (viewer.open) vTrack.scrollTo({ left: shotAt() * vTrack.clientWidth, behavior: 'instant' }); });
/* previous / next piece */
const ORDER = ['jacket', 'pants', 'boots', 'gloves', 'bala', 'pack'];
function step(d) {
  const i = ORDER.indexOf(state.cat);
  setCat(ORDER[i < 0 ? (d > 0 ? 0 : ORDER.length - 1) : (i + d + ORDER.length) % ORDER.length]);
}
document.getElementById('pPrev').addEventListener('click', () => step(-1));
document.getElementById('pNext').addEventListener('click', () => step(1));
/* the phone's Back button goes piece -> whole kit -> both mannequins, then leaves the shop */
const level = () => (state.mode === 'duo' ? 0 : state.cat ? 2 : 1);
let depthNow = 0;
history.replaceState({ shop: 0 }, '');
function remember() {
  const n = level();
  if (n > depthNow) { history.pushState({ shop: n, cat: state.cat }, ''); depthNow = n; }
  else if (n === depthNow) history.replaceState({ shop: n, cat: state.cat }, '');
}
function goBack(to) { if (depthNow > to) history.go(to - depthNow); }
window.addEventListener('popstate', (e) => {
  const n = (e.state && e.state.shop) || 0;
  if (viewer.open) { viewerPushed = false; viewer.close(); if (n === depthNow) return; }
  depthNow = n;
  shop.classList.add('settled');
  Object.assign(state, n === 0 ? { mode: 'duo', cat: '' } : { mode: 'solo', cat: n === 2 ? (e.state.cat || '') : '' });
  render();
});
function pick(g, byKey) {
  if (g) Object.assign(state, { mode: 'solo', gender: g }); else Object.assign(state, { mode: 'duo', cat: '' });
  hover('');
  shop.classList.add('settled');
  void stage.offsetWidth;  // transitions are on from here
  if (!g && depthNow) goBack(0); else { remember(); render(); }
  if (byKey) (g ? shop.querySelector(`.seg [data-pick="${g}"]`) : shop.querySelector(`.duo [data-pick="${state.gender}"]`)).focus({ preventScroll: true });
}
function setCat(cat) {
  if (!cat && depthNow === 2) { goBack(1); return; }
  state.cat = cat; remember(); render();
}
const choose = (cat) => setCat(state.cat === cat ? '' : cat);
function hover(g) { shop.dataset.hover = state.mode === 'duo' ? g : ''; }

shop.querySelectorAll('[data-pick]').forEach((b) => {
  b.addEventListener('click', (e) => {
    if (!b.dataset.pick && state.cat && stage.clientWidth <= 980) { setCat(''); return; }  // phones: first back to the whole kit
    pick(b.dataset.pick, e.detail === 0);
  });
  if (b.closest('.duo')) {
    b.addEventListener('pointerenter', () => { hover(b.dataset.pick); warm(b.dataset.pick); });
    b.addEventListener('pointerleave', () => hover(''));
  }
});
document.querySelectorAll('.chip').forEach((b) => b.addEventListener('click', () => setCat(b.dataset.cat)));
stage.querySelectorAll('.pfig').forEach((fig) => {
  const g = fig.dataset.g;
  fig.addEventListener('click', (e) => {
    if (dragged) return;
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
  if (viewer.open) { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); stepShot(e.key === 'ArrowRight' ? 1 : -1); } return; }
  if (state.mode === 'solo' && (e.key === 'ArrowRight' || e.key === 'ArrowLeft') && !e.target.closest('input, textarea')) { step(e.key === 'ArrowRight' ? 1 : -1); return; }
  if (e.key !== 'Escape') return;
  if (state.cat) setCat(''); else if (state.mode === 'solo') pick('', true);
});
/* fingers and mouse: turn the mannequin while the whole kit is shown, swipe between pieces when one is chosen */
let drag = null, dragged = false;
stage.addEventListener('pointerdown', (e) => {
  dragged = false;
  if (state.mode === 'solo' && e.isPrimary && e.button === 0) drag = { x: e.clientX, y: e.clientY, id: e.pointerId, on: false };
});
window.addEventListener('pointermove', (e) => {
  if (!drag || e.pointerId !== drag.id) return;
  const dx = e.clientX - drag.x, dy = e.clientY - drag.y, g = state.gender;
  if (!drag.on) {
    if (Math.abs(dx) < 8 || Math.abs(dx) < Math.abs(dy)) return;
    drag.on = dragged = true;
    if (!state.cat && TURN[g].ready) { stopTurn(); showTurn(g, TURN[g].pos); figOf(g).classList.add('turning'); shop.classList.add('spun'); }
  }
  if (!state.cat && TURN[g].ready) showTurn(g, Math.max(-1, Math.min(1, dx / Math.min(420, stage.clientWidth * 0.62))));
});
const drop = (e) => {
  if (!drag || e.pointerId !== drag.id) return;
  const dx = e.clientX - drag.x, was = drag;
  drag = null;
  if (!was.on) return;
  if (!state.cat) { if (TURN[state.gender].ready) spin(state.gender, 0, 300 + 600 * Math.abs(TURN[state.gender].pos)); }
  else if (e.type === 'pointerup' && Math.abs(dx) > 40) step(dx < 0 ? 1 : -1);
  window.setTimeout(() => { dragged = false; }, 60);
};
window.addEventListener('pointerup', drop);
window.addEventListener('pointercancel', drop);
new ResizeObserver(layout).observe(stage);
render();

/* the stage forms once both mannequins are ready to be shown (never waits more than 2.5 s) */
const fronts = [...stage.querySelectorAll('.front, .df')].map((i) => (i.decode ? i.decode().catch(() => {}) : null));
Promise.race([Promise.all(fronts), new Promise((r) => window.setTimeout(r, 2500))]).then(() => {
  requestAnimationFrame(() => { shop.classList.add('ready'); window.setTimeout(() => shop.classList.add('settled'), 1900); });
});
window.addEventListener('load', () => window.setTimeout(() => { warm('f'); window.setTimeout(() => warm('m'), 1500); }, 2500));
