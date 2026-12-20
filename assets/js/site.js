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

const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---- mobile menu ---- */
document.querySelectorAll('.menu-btn').forEach((btn) => {
  const nav = document.getElementById(btn.getAttribute('aria-controls'));
  btn.addEventListener('click', () => {
    const open = btn.getAttribute('aria-expanded') !== 'true';
    btn.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('open', open);
  });
});

/* ---- the gate: the two mountains open, then the next page loads ---- */
const gate = document.querySelector('.gate');
if (gate) {
  const halves = gate.querySelectorAll('.half, .near');

  // a light drift of the mountains with the pointer (desktop only)
  if (!reduceMotion && window.matchMedia('(pointer: fine)').matches) {
    let raf = 0;
    gate.addEventListener('pointermove', (e) => {
      if (gate.classList.contains('is-opening')) return;
      const r = gate.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5;
      const y = (e.clientY - r.top) / r.height - 0.5;
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        halves.forEach((el) => {
          const depth = el.classList.contains('near') ? 16 : 7;
          el.style.translate = `${(-x * depth).toFixed(1)}px ${(-y * depth * 0.5).toFixed(1)}px`;
        });
      });
    });
    gate.addEventListener('pointerleave', () => halves.forEach((el) => { el.style.translate = ''; }));
  }

  document.querySelectorAll('[data-gate]').forEach((link) => {
    link.addEventListener('click', (e) => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
      e.preventDefault();
      const href = link.getAttribute('href');
      if (reduceMotion) { window.location.href = href; return; }
      try { sessionStorage.setItem('vyforo-gate', '1'); } catch (err) { /* storage blocked */ }
      const pass = gate.querySelector('video.pass');
      if (pass && !gate.classList.contains('is-passing')) {
        // play the valley clip once; a second click skips it
        let done = false;
        const leave = () => { if (done) return; done = true; window.location.href = href; };
        gate.classList.add('is-passing');
        document.body.classList.add('gate-opening');
        pass.currentTime = 0;
        pass.play().catch(leave);
        pass.addEventListener('ended', leave, { once: true });
        window.setTimeout(leave, ((pass.duration || 6) + 1) * 1000);
        link.addEventListener('click', leave, { once: true });
        return;
      }
      const go = () => {
        halves.forEach((el) => { el.style.translate = ''; });
        document.body.classList.add('gate-opening');
        gate.classList.add('is-opening');
        window.setTimeout(() => { window.location.href = href; }, 1650);
      };
      if (window.scrollY > 4) { window.scrollTo({ top: 0, behavior: 'smooth' }); window.setTimeout(go, 450); }
      else go();
    });
  });

  // coming back with the browser's Back button: close the gate again
  window.addEventListener('pageshow', (e) => {
    if (e.persisted) { gate.classList.remove('is-opening', 'is-passing'); document.body.classList.remove('gate-opening'); }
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

// Ambient video loops: still frame only for visitors who turn off motion,
// and paused while off screen to save battery.
(function () {
  const vids = document.querySelectorAll('video[data-ambient]');
  if (!vids.length) return;
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  vids.forEach(function (v) {
    if (still) { v.removeAttribute('autoplay'); v.pause(); return; }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { if (e.isIntersecting) { v.play().catch(function () {}); } else { v.pause(); } });
      }).observe(v);
    }
  });
})();

/* ---- between pages: a veil of mist crosses the screen ---- */
(function () {
  const veil = document.querySelector('.mist-veil');
  if (!veil || reduceMotion) return;
  const vid = veil.querySelector('video');
  let came = false;
  try { came = sessionStorage.getItem('vyforo-mist') === '1'; sessionStorage.removeItem('vyforo-mist'); } catch (err) { /* storage blocked */ }
  if (came) {
    veil.classList.add('arriving');
    requestAnimationFrame(() => requestAnimationFrame(() => veil.classList.add('go')));
    window.setTimeout(() => veil.classList.remove('arriving', 'go'), 1000);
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
    if (vid) { vid.currentTime = 0; vid.play().catch(() => {}); }
    veil.classList.add('leaving');
    window.setTimeout(() => { location.href = url.href; }, 600);
  });
  window.addEventListener('pageshow', (e) => { if (e.persisted) veil.classList.remove('leaving', 'arriving', 'go'); });
})();
