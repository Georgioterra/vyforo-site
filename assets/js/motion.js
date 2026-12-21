/* VYFORO: the parts tied to scrolling. GSAP + ScrollTrigger measure the scroll, CSS sticky holds the scene.
   With reduced motion only the backpack turns, because the visitor's own finger moves it; the rest stays a plain list. */
(function () {
  if (!window.gsap || !window.ScrollTrigger) return;
  const STILL = document.documentElement.classList.contains('still');
  gsap.registerPlugin(ScrollTrigger);
  ScrollTrigger.config({ ignoreMobileResize: true });
  const V = window.VYFORO || {};
  const clamp = (v) => Math.max(0, Math.min(1, v));
  const ramp = (p, a, b) => clamp((p - a) / (b - a));
  const ease = (t) => t * t * (3 - 2 * t);

  /* a value that follows the scroll of one section, slightly softened */
  function follow(el, draw, soft) {
    const st = { p: 0 };
    draw(0);
    gsap.to(st, { p: 1, ease: 'none', onUpdate: () => draw(st.p), scrollTrigger: { trigger: el, start: 'top top', end: 'bottom bottom', scrub: soft } });
  }

  /* ---- the backpack tour ----
     Computers: the scene holds still while you scroll down and the backpack turns.
     Phones: the same five views side by side; one swipe is always one view, and the backpack turns under the finger. */
  const tour = document.getElementById('tour');
  const SWIPE = window.matchMedia('(max-width: 760px), (max-height: 520px) and (orientation: landscape)');
  if (tour) {
    const steps = [...tour.querySelectorAll('.tour-step')];
    const track = tour.querySelector('.tour-track');
    const canvas = tour.querySelector('.tour-turn'), ctx = canvas.getContext('2d');
    const ghost = tour.querySelector('.tour-ghost');
    const swipe = SWIPE.matches;
    SWIPE.addEventListener('change', () => location.reload());  // a tablet turned sideways
    tour.classList.add(swipe ? 'swipe' : 'live');
    const START = [0, 0.2, 0.4, 0.6, 0.8, 1.0001];
    const nav = document.createElement('nav');
    nav.className = 'tour-nav'; nav.setAttribute('aria-label', tour.getAttribute('aria-label'));
    const dots = steps.map((s, i) => {
      const b = document.createElement('button');
      b.type = 'button'; b.innerHTML = '<span></span><i></i>'; b.firstChild.textContent = s.dataset.name;
      b.addEventListener('click', () => {
        if (swipe) { track.scrollTo({ left: i * track.clientWidth, behavior: STILL ? 'instant' : 'smooth' }); return; }
        const top = tour.getBoundingClientRect().top + scrollY, len = tour.offsetHeight - innerHeight;
        scrollTo({ top: top + len * (START[i] + 0.1), behavior: STILL ? 'instant' : 'smooth' });
      });
      nav.appendChild(b); return b;
    });
    tour.querySelector('.tour-stage').appendChild(nav);

    /* the turn. On phones every frame is painted once into its own small canvas while nothing moves,
       so that swiping only copies ready pictures (the first paint of a picture is what made it stutter). */
    const N = Number(tour.dataset.frames || 0), SIDE = Number(tour.dataset.side || 0.47);
    let frames = [], asked = false, turnReady = false, last = -1, cur = -1;
    function loadTurn() {
      if (!N || asked || V.SAVE) return;
      asked = true;
      const urls = [];
      for (let i = 0; i < N; i += swipe ? 2 : 1) urls.push(`${tour.dataset.src}${String(i).padStart(3, '0')}.webp${tour.dataset.v}`);
      V.loadFrames(urls).then((got) => {
        if (got.length < 8) return;
        if (!swipe) { frames = got; ready(); return; }
        const w = Math.round(Math.min(900, canvas.clientWidth * Math.min(2, devicePixelRatio || 1)) || 450), h = Math.round(w * 1203 / 900);
        canvas.width = w; canvas.height = h;
        const out = [];
        const paint = () => {  // a few at a time, between frames
          for (let k = 0; k < 3 && out.length < got.length; k += 1) {
            const c = document.createElement('canvas'); c.width = w; c.height = h;
            c.getContext('2d').drawImage(got[out.length], 0, 0, w, h); out.push(c);
          }
          if (out.length < got.length) setTimeout(paint, 16); else { frames = out; ready(); }
        };
        paint();
      });
    }
    function ready() { turnReady = true; tour.classList.add('has-turn'); last = -1; show(P); }
    new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { loadTurn(); o.disconnect(); } }, { rootMargin: '900px 0px' }).observe(tour);

    let P = 0;
    function turnAt(a) {  // a: 0 front, SIDE profile, 1 back
      if (!turnReady) return;
      const f = Math.round(Math.max(0, Math.min(1, a)) * (frames.length - 1));
      if (f === last) return;
      last = f;
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.drawImage(frames[f], 0, 0, canvas.width, canvas.height);
    }
    function mark(i) {
      if (i === cur) return;
      cur = i;
      steps.forEach((s, k) => { s.classList.toggle('on', k === i); s.classList.toggle('past', k < i); });
      dots.forEach((d, k) => { if (k === i) d.setAttribute('aria-current', 'step'); else d.removeAttribute('aria-current'); });
      tour.dataset.at = i;
    }
    let show;
    if (swipe) {
      /* q: which view, 0 to 4, with the fraction while the finger is between two */
      show = (q) => {
        P = q;
        mark(Math.round(q));
        turnAt(q <= 1 ? q * SIDE : SIDE + (q - 1) * (1 - SIDE));
        canvas.style.opacity = String(Math.max(0, Math.min(1, 2.6 - q)));
        canvas.style.transform = `translate(-50%, -50%) translateX(${(-Math.max(0, q - 2) * track.clientWidth).toFixed(1)}px)`;
      };
      let ask = 0;
      track.addEventListener('scroll', () => { if (!ask) ask = requestAnimationFrame(() => { ask = 0; show(track.scrollLeft / track.clientWidth); }); }, { passive: true });
      track.addEventListener('scroll', () => tour.classList.add('moved'), { once: true, passive: true });
      show(0);
    } else {
      show = (p) => {
        P = p;
        let i = 0; while (p >= START[i + 1]) i += 1;
        mark(i);
        if (!STILL) ghost.style.transform = `translate3d(${(12 - p * 40).toFixed(2)}%, 0, 0)`;
        turnAt(ease(ramp(p, 0.1, 0.27)) * SIDE + ease(ramp(p, 0.33, 0.47)) * (1 - SIDE));
      };
      follow(tour, show, STILL ? true : 0.5);
    }
  }

  /* ---- the journal: walking between the photos ---- */
  const depth = document.getElementById('depth');
  if (depth) {
    depth.classList.add('live');
    const cam = depth.querySelector('.depth-cam'), title = depth.querySelector('.depth-title');
    const figs = [...cam.children], GAP = 1000;
    figs.forEach((f) => { f.querySelector('img').loading = 'eager'; });
    let place = [];
    const lay = () => {
      const wide = innerWidth > 760;
      place = figs.map((f, i) => {
        const side = i % 2 ? 1 : -1;
        const x = side * innerWidth * (wide ? 0.21 + (i % 3) * 0.03 : 0.16), y = innerHeight * [-0.05, 0.07, -0.09, 0.03][i % 4];
        return { x, y, z: -(i + 1) * GAP - 3200 };
      });
    };
    let Q = 0;
    const draw = (p) => {
      Q = p;
      const c = p * (figs.length * GAP + 3150);
      title.style.opacity = (1 - ramp(p, 0.02, 0.09)).toFixed(3);
      title.style.visibility = p > 0.095 ? 'hidden' : 'visible';
      figs.forEach((f, i) => {
        const { x, y, z } = place[i], d = z + c;  // distance to the viewer, 0 = life size
        const end = i === figs.length - 1;
        const o = d > 60 && !end ? 1 - ramp(d, 60, 420) : ramp(d, -4200, -2400);
        f.style.visibility = o < 0.01 ? 'hidden' : 'visible';
        f.style.opacity = o.toFixed(3);
        const zz = end ? Math.min(d, -60) : d;
        const k = end ? ramp(d, -1400, -60) : 0;  // the last photo comes to rest in the middle
        f.style.transform = `translate(-50%, -50%) translate3d(${(x * (1 - k)).toFixed(1)}px, ${(y * (1 - k)).toFixed(1)}px, ${zz.toFixed(1)}px)`;
        f.style.zIndex = String(100 - i);
      });
    };
    lay(); draw(0);
    addEventListener('resize', () => { lay(); draw(Q); });
    follow(depth, draw, 0.5);
  }

  /* ---- home: the winter clip opens up, the panorama drifts ---- */
  const strip = document.querySelector('.winter-grid .strip');
  if (strip) gsap.fromTo(strip, { clipPath: 'inset(9% 12% 9% 12% round 18px)' }, { clipPath: 'inset(0% 0% 0% 0% round 12px)', ease: 'none', scrollTrigger: { trigger: strip, start: 'top 95%', end: 'top 25%', scrub: 0.4 } });
  const pano = document.querySelector('.pano > img');
  if (pano) gsap.fromTo(pano, { yPercent: -7, scale: 1.16 }, { yPercent: 7, scale: 1.16, ease: 'none', scrollTrigger: { trigger: pano.parentNode, start: 'top bottom', end: 'bottom top', scrub: 0.4 } });
  const hero = document.querySelector('.pack-hero .clip');
  if (hero) gsap.to(hero, { scale: 1.12, yPercent: 6, ease: 'none', scrollTrigger: { trigger: hero.parentNode, start: 'top top', end: 'bottom top', scrub: 0.4 } });
})();
