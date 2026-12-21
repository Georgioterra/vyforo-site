/* VYFORO site script: menu, mountain gate transition, forms. */

/* Paste your Formspree form address here to collect real emails,
   for example 'https://formspree.io/f/abcdwxyz'. While it is empty,
   the forms say that sign-up is not open yet and send nothing. */
const FORM_ENDPOINT = '';

const RO = document.documentElement.lang === 'ro';
const MSG = RO ? {
  email: 'Introdu o adresă de email completă, de exemplu nume@exemplu.ro.',
  closed: 'Înscrierile se deschid în curând. Încă nu s-a trimis nimic.',
  sending: 'Se trimite…',
  sentContact: 'Mulțumim. Mesajul a fost trimis.',
  sentLaunch: 'Ești pe listă. Îți scriem când primul rucsac e gata.',
  failed: 'Nu s-a putut trimite. Verifică conexiunea și încearcă din nou.',
} : {
  email: 'Enter a full email address, for example name@example.com.',
  closed: 'Sign-up opens soon. Nothing was sent yet.',
  sending: 'Sending…',
  sentContact: 'Thanks. Your message was sent.',
  sentLaunch: 'You are on the list. We will write when the first backpack is ready.',
  failed: 'That did not go through. Check your connection and try again.',
};

// phones and computers can ask for less motion; the visitor can still turn it on here (button on the home page)
const reduceMotion = document.documentElement.classList.contains('still');
document.querySelectorAll('.motion-on').forEach((b) => b.addEventListener('click', () => {
  try { localStorage.setItem('vyforo-motion', 'on'); } catch (e) { /* storage blocked */ }
  location.reload();
}));

const PHONE = window.matchMedia('(max-width: 760px)').matches;
const SAVE = !!(navigator.connection && navigator.connection.saveData);

/* ---- mobile menu ---- */
document.querySelectorAll('.menu-btn').forEach((btn) => {
  const nav = document.getElementById(btn.getAttribute('aria-controls'));
  const set = (open) => {
    btn.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('open', open);
    document.documentElement.classList.toggle('menu-open', open);
  };
  btn.addEventListener('click', () => set(btn.getAttribute('aria-expanded') !== 'true'));
  nav.addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && nav.classList.contains('open')) { set(false); btn.focus(); } });
  window.matchMedia('(min-width: 761px)').addEventListener('change', () => set(false));
  window.addEventListener('pageshow', (e) => { if (e.persisted) set(false); });
});

/* ---- clips: nothing is downloaded until it is needed ----
   data-loop: background loop, plays only while on screen. data-once: plays once each time it comes into view.
   data-pass and the shop's turn clips are loaded by the code that uses them. */
function loadClip(v) {
  if (v.dataset.on || !v.dataset.src) return v;
  v.dataset.on = '1';
  v.preload = 'auto';
  v.src = (PHONE && v.dataset.srcM) || v.dataset.src;
  return v;
}
/* a row of pictures for a turn. Uses plain loading, not decode(): Safari sometimes refuses decode() for many
   pictures at once, and one refusal must not stop the whole turn. Resolves to the pictures that arrived. */
function loadFrames(urls) {
  return Promise.all(urls.map((u) => new Promise((done) => {
    const im = new Image();
    let again = true;
    im.onload = () => done(im);
    im.onerror = () => { if (again) { again = false; im.src = u + (u.includes('?') ? '&' : '?') + 'r=1'; } else done(null); };
    im.src = u;
  }))).then((all) => all.filter(Boolean));
}
window.VYFORO = { loadClip, loadFrames, PHONE, SAVE, reduceMotion };
const afterLoad = (fn) => { if (document.readyState === 'complete') fn(); else window.addEventListener('load', fn, { once: true }); };

if (!reduceMotion && !SAVE && 'IntersectionObserver' in window) {
  afterLoad(() => {
    const near = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { loadClip(e.target); near.unobserve(e.target); } }), { rootMargin: '300px 0px' });
    const seen = new IntersectionObserver((es) => es.forEach((e) => {
      const v = e.target;
      v.dataset.seen = e.isIntersecting ? '1' : '';
      if (e.isIntersecting) {
        if (v.hasAttribute('data-once') && v.ended) v.currentTime = 0;
        loadClip(v).play().catch(() => {});
      } else v.pause();
    }), { threshold: 0.25 });
    document.querySelectorAll('.clip video[data-loop], .clip video[data-once]').forEach((v) => {
      if (PHONE && !v.dataset.srcM) return;  // phones keep the still picture here
      v.loop = v.hasAttribute('data-loop');
      v.addEventListener('playing', () => v.classList.add('ready'), { once: true });
      near.observe(v); seen.observe(v);
    });
    // iPhones in Low Power Mode refuse clips that start by themselves, but allow them after a tap
    const wake = () => document.querySelectorAll('.clip video').forEach((v) => { if (v.dataset.seen && v.paused && !v.ended) v.play().catch(() => {}); });
    ['touchend', 'click'].forEach((ev) => document.addEventListener(ev, wake, { passive: true }));
  });
}

/* ---- the gate: the flight over the ridge to the lake, then the shop ---- */
const gate = document.querySelector('.gate');
if (gate) {
  const pass = gate.querySelector('video[data-pass]');
  const links = document.querySelectorAll('[data-gate]');
  if (pass && !reduceMotion && !SAVE) {
    const get = () => loadClip(pass);
    links.forEach((l) => ['pointerenter', 'focus', 'touchstart'].forEach((ev) => l.addEventListener(ev, get, { once: true, passive: true })));
    // otherwise it waits until the page has settled
    afterLoad(() => window.setTimeout(get, PHONE ? 5000 : 3000));
  }
  links.forEach((link) => {
    link.addEventListener('click', (e) => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
      if (reduceMotion || SAVE || !pass) return;
      e.preventDefault();
      const href = link.getAttribute('href');
      let done = false;
      const leave = () => { if (done) return; done = true; window.location.href = href; };
      if (gate.classList.contains('is-passing')) { leave(); return; }  // a second click skips it
      try { sessionStorage.setItem('vyforo-gate', '1'); } catch (err) { /* storage blocked */ }
      gate.classList.add('is-passing');
      document.body.classList.add('gate-opening');
      if (window.scrollY > 4) window.scrollTo({ top: 0, behavior: 'smooth' });
      loadClip(pass);
      const start = () => {
        if (done) return;
        const bg = gate.querySelector('.intro video');
        if (bg) bg.pause();  // only one clip runs at a time
        pass.classList.add('ready');
        pass.play().catch(leave);
        window.setTimeout(leave, ((pass.duration || 6) + 1.5) * 1000);
      };
      pass.addEventListener('ended', leave, { once: true });
      pass.addEventListener('error', leave, { once: true });
      if (pass.readyState >= 3) start();
      else {
        // slow connection: never keep anyone waiting for a clip
        const t = window.setTimeout(leave, 1800);
        pass.addEventListener('canplay', () => { window.clearTimeout(t); start(); }, { once: true });
      }
      link.addEventListener('click', leave, { once: true });
    });
  });
  // coming back with the browser's Back button: close the gate again
  window.addEventListener('pageshow', (e) => {
    if (!e.persisted) return;
    gate.classList.remove('is-passing'); document.body.classList.remove('gate-opening');
    if (pass) { pass.classList.remove('ready'); pass.currentTime = 0; }
  });
}

/* ---- how far down the page you are; on the home page also a rail with the sections ---- */
(function () {
  const bar = document.createElement('div');
  bar.className = 'read-bar'; bar.setAttribute('aria-hidden', 'true');
  document.body.appendChild(bar);
  const rail = document.querySelector('[data-rail]');
  const secs = rail ? [...rail.querySelectorAll('[data-rail-name]')] : [];
  let links = [];
  if (secs.length) {
    const nav = document.createElement('nav');
    nav.className = 'rail'; nav.setAttribute('aria-label', RO ? 'Unde ești în pagină' : 'Where you are on the page');
    links = secs.map((s) => { const a = document.createElement('a'); a.href = '#' + s.id; a.innerHTML = '<span></span><i></i>'; a.firstChild.textContent = s.dataset.railName; nav.appendChild(a); return a; });
    document.body.appendChild(nav);
  }
  let q = 0;
  const upd = () => {
    q = 0;
    const max = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = `scaleX(${max > 200 ? Math.min(1, scrollY / max) : 0})`;
    if (!links.length) return;
    let cur = -1;
    secs.forEach((s, i) => { if (s.getBoundingClientRect().top < innerHeight * 0.5) cur = i; });
    links[0].parentNode.classList.toggle('show', cur >= 0);
    links.forEach((a, i) => { if (i === cur) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
  };
  const ask = () => { if (!q) q = requestAnimationFrame(upd); };
  addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); upd();
})();

/* ---- sections rise gently into place once ---- */
if (!reduceMotion && 'IntersectionObserver' in window) {
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('.band .eyebrow, .band h2, .band .lead, .principles li, .winter-grid > *, .product, .card, .article .photo').forEach((el) => {
    if (el.getBoundingClientRect().top < window.innerHeight) return;  // already visible: leave it alone
    el.classList.add('rise'); io.observe(el);
  });
}

/* ---- arriving through the gate: finish the zoom on the next page ---- */
const hero = document.querySelector('[data-arrive]');
if (hero) {
  let came = false;
  try { came = sessionStorage.getItem('vyforo-gate') === '1'; sessionStorage.removeItem('vyforo-gate'); } catch (err) { /* storage blocked */ }
  if (came && !reduceMotion) hero.classList.add('arrive');
}

/* ---- forms: launch list and contact ---- */
document.querySelectorAll('form[data-form]').forEach((form) => {
  const msg = form.parentElement.querySelector('.form-msg');
  const say = (text, ok) => { msg.textContent = text; msg.classList.toggle('ok', !!ok); };
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const email = form.querySelector('input[type=email]');
    if (!email.value.trim() || !email.checkValidity()) {
      say(MSG.email);
      email.focus();
      return;
    }
    if (!FORM_ENDPOINT) {
      say(MSG.closed);
      return;
    }
    const btn = form.querySelector('button[type=submit]');
    btn.disabled = true;
    say(MSG.sending);
    try {
      const res = await fetch(FORM_ENDPOINT, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
      if (!res.ok) throw new Error(String(res.status));
      form.reset();
      say(form.dataset.form === 'contact' ? MSG.sentContact : MSG.sentLaunch, true);
    } catch (err) {
      say(MSG.failed);
    } finally {
      btn.disabled = false;
    }
  });
});

/* current year in the footer */
document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = String(new Date().getFullYear()); });

/* ---- between pages: a veil of mist crosses the screen ---- */
(function () {
  const veil = document.querySelector('.mist-veil');
  if (!veil || reduceMotion) return;
  veil.querySelector('img').loading = 'eager';
  let came = false;
  try { came = sessionStorage.getItem('vyforo-mist') === '1'; sessionStorage.removeItem('vyforo-mist'); } catch (err) { /* storage blocked */ }
  if (came) {
    veil.classList.add('arriving');
    requestAnimationFrame(() => requestAnimationFrame(() => veil.classList.add('go')));
    window.setTimeout(() => veil.classList.remove('arriving', 'go'), 700);
  }
  document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href]');
    if (!a || a.hasAttribute('data-gate') || e.defaultPrevented) return;
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0 || a.target === '_blank') return;
    const url = new URL(a.href, location.href);
    if (url.origin !== location.origin || !/\.html$|\/$/.test(url.pathname)) return;
    if (url.pathname === location.pathname) return;  // same page (anchors) stays instant
    e.preventDefault();
    try { sessionStorage.setItem('vyforo-mist', '1'); } catch (err) { /* storage blocked */ }
    veil.classList.add('leaving');
    window.setTimeout(() => { location.href = url.href; }, 260);
  });
  window.addEventListener('pageshow', (e) => { if (e.persisted) veil.classList.remove('leaving', 'arriving', 'go'); });
})();

/* ---- checking a phone from afar: add ?test=1 to any address and send a screenshot of the box ---- */
if (new URLSearchParams(location.search).get('test') === '1') {
  const box = document.createElement('pre');
  box.style.cssText = 'position:fixed;z-index:99;left:8px;right:8px;top:72px;margin:0;padding:10px;background:rgba(0,0,0,.88);color:#fff;font:12px/1.45 monospace;white-space:pre-wrap;border:1px solid #E4572E;pointer-events:none';
  document.body.appendChild(box);
  const errs = [];
  window.addEventListener('error', (e) => errs.push(e.message || 'file: ' + (e.target.src || e.target.href || '').split('/').pop()), true);
  window.addEventListener('unhandledrejection', (e) => errs.push(String(e.reason)));
  let touch = '-';
  ['pointerdown', 'pointermove', 'pointerup', 'pointercancel'].forEach((ev) => window.addEventListener(ev, (e) => { touch = ev + ' ' + Math.round(e.clientX) + ',' + Math.round(e.clientY); }, { passive: true }));
  let auto = '...';
  const t = document.createElement('video'); t.muted = true; t.playsInline = true;
  const some = document.querySelector('.clip video[data-src]');
  if (some) { t.src = some.dataset.srcM || some.dataset.src; t.play().then(() => { auto = 'yes'; t.pause(); }).catch((e) => { auto = 'NO: ' + e.name; }); }
  setInterval(() => {
    const T = window.VYFORO.turnState ? window.VYFORO.turnState() : null;
    box.textContent = 'VYFORO test ' + innerWidth + 'x' + innerHeight + ' @' + devicePixelRatio
      + '\nreduce motion: ' + (reduceMotion ? 'ON' : 'off') + '   save data: ' + (SAVE ? 'ON' : 'off')
      + '\nclips may start alone: ' + auto
      + '\nclips: ' + ([...document.querySelectorAll('.clip video')].map((v) => (v.src ? v.src.split('/').pop().split('?')[0] : 'waiting') + ' ' + (v.error ? 'ERROR ' + v.error.code : v.paused ? 'paused' : 'playing') + ' r' + v.readyState).join(', ') || 'none')
      + (T ? '\nturn: ' + T : '')
      + '\ntouch: ' + touch
      + '\nerrors: ' + (errs.slice(-3).join(' | ') || 'none')
      + '\n' + navigator.userAgent.replace(/^Mozilla\/5.0 /, '');
  }, 400);
}
