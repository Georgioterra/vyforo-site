/* VYFORO questionnaire: one short page at a time, with ideas to start from under every open question.
   Answers are kept in this browser while someone fills it in, and sent once at the end to the address
   in <main data-endpoint> (a Google Apps Script web app that writes them into a Google Sheet:
   build/survey_sheet.gs). Without an address the last page says the form is not open yet. */
(function () {
  'use strict';

  // kind: one (pick one), many (pick several, max to limit), text (with starters), line (one line), email, contact (email or phone), yesno
  const STEPS = [
    {
      title: 'Tu, pe munte',
      intro: 'Câteva lucruri despre cum mergi pe munte, ca să înțelegem restul răspunsurilor.',
      q: [
        { id: 'frecventa', kind: 'one', label: 'Cât de des ajungi pe munte?', options: ['Aproape în fiecare săptămână', 'De câteva ori pe lună', 'Cam o dată pe lună', 'De câteva ori pe an', 'Rar'] },
        { id: 'activitati', kind: 'many', label: 'Ce faci de obicei acolo?', help: 'Alege tot ce se potrivește.', options: ['Drumeții de o zi', 'Trasee de mai multe zile', 'Alpinism sau escaladă', 'Ture de schi', 'Schi pe pârtie', 'Snowboard', 'Drumeții pe zăpadă', 'Alergare montană', 'Camping'] },
        { id: 'anotimpuri', kind: 'many', label: 'În ce anotimpuri?', options: ['Primăvara', 'Vara', 'Toamna', 'Iarna'] },
      ],
    },
    {
      title: 'Ce nu a mers',
      intro: 'Gândește-te la o tură în care echipamentul te-a încurcat. Povestește cum i-ai spune unui prieten.',
      q: [
        { id: 'probleme', kind: 'text', label: 'Ce probleme ai avut cu echipamentul?', starters: ['Rucsacul mă freca la…', 'Am transpirat în geacă când…', 'M-am udat pentru că…', 'Mi s-a stricat…', 'Nu ajungeam ușor la…', 'Cu mănușile pe mâini nu puteam…'] },
        { id: 'dezamagire', kind: 'text', label: 'Care piesă te-a dezamăgit cel mai tare?', starters: ['Cel mai tare m-a dezamăgit… pentru că…', 'Am dat mulți bani pe… și…', 'După o singură tură…'] },
      ],
    },
    {
      title: 'Ce ți-a lipsit',
      intro: 'Lucrurile pe care le-ai fi vrut și nu le-ai avut. Chiar și cele mici contează.',
      q: [
        { id: 'in_plus', kind: 'text', label: 'Ce ți-ar fi plăcut să aibă echipamentul în plus?', starters: ['Mi-ar fi prins bine un buzunar pentru…', 'Aș fi vrut să pot regla…', 'Am improvizat singur…', 'Mi-ar fi plăcut să se poată prinde…'] },
      ],
    },
    {
      title: 'Rucsacul de o zi',
      intro: 'Primul nostru produs e un rucsac de 20 de litri. Ne ajută mult să știm ce contează pentru tine.',
      q: [
        { id: 'rucsac_conteaza', kind: 'many', max: 3, label: 'Ce contează cel mai mult la un rucsac de o zi?', help: 'Alege cel mult trei.', options: ['Să fie ușor', 'Confortul pe umeri și șold', 'Spatele ventilat', 'Să reziste la ploaie', 'Multe buzunare', 'Acces rapid la lucruri', 'Prinderi pentru bețe sau piolet', 'Loc pentru sistem de hidratare', 'Prețul', 'Cum arată'] },
        { id: 'rucsac_volum', kind: 'one', label: 'Ce volum folosești cel mai des?', options: ['Sub 15 L', '15–25 L', '25–35 L', '35–50 L', 'Peste 50 L', 'Nu știu sigur'] },
      ],
    },
    {
      title: 'Materiale',
      intro: 'Nu trebuie să știi denumiri tehnice. Spune ce ai simțit: cald, ud, greu, foșnitor, plăcut.',
      q: [
        { id: 'materiale', kind: 'text', label: 'Ce materiale ți-au plăcut și ce ai evita?', starters: ['Mi-a plăcut… pentru că…', 'Aș evita… pentru că…', 'Mă simt cel mai bine în…'],
          words: ['membrană impermeabilă', 'softshell', 'puf', 'umplutură sintetică', 'lână merinos', 'fleece', 'bumbac', 'nailon ripstop'] },
      ],
    },
    {
      title: 'Ce iei cu tine',
      intro: 'Accesoriile fără de care nu pleci. Scrie-le ca pe o listă, pe rând sau cu virgulă.',
      q: [
        { id: 'acc_vara', kind: 'text', short: true, label: 'Vara', starters: ['frontală', 'ochelari de soare', 'pălărie sau șapcă', 'bețe', 'apă de rezervă', 'trusă de prim ajutor'] },
        { id: 'acc_iarna', kind: 'text', short: true, label: 'Iarna', starters: ['mănuși de schimb', 'cagulă', 'parazăpezi', 'ceai cald', 'colțari', 'încălzitoare pentru mâini'] },
        { id: 'acc_vreme_rea', kind: 'text', short: true, label: 'Pe ploaie, vânt sau ceață', starters: ['husă de ploaie pentru rucsac', 'geacă de ploaie', 'busolă sau GPS', 'pungi impermeabile', 'strat cald în plus'] },
      ],
    },
    {
      title: 'Mărci și prețuri',
      intro: 'Ne ajută să înțelegem cu cine ne comparăm și cât e corect să coste.',
      q: [
        { id: 'marci', kind: 'text', label: 'Ce mărci porți acum și de ce le-ai ales?', starters: ['Port… pentru că…', 'Am ales… după ce…', 'Nu mă uit la marcă, mă uit la…'] },
        { id: 'pret_rucsac', kind: 'one', label: 'Cât ai da pe un rucsac bun de 20 L?', options: ['Sub 200 lei', '200–400 lei', '400–600 lei', '600–900 lei', 'Peste 900 lei'] },
        { id: 'pret_geaca', kind: 'one', label: 'Și pe o geacă bună de ploaie și vânt?', options: ['Sub 400 lei', '400–800 lei', '800–1200 lei', '1200–2000 lei', 'Peste 2000 lei'] },
      ],
    },
    {
      title: 'Un brand nou',
      intro: 'VYFORO e la început. Spune-ne sincer ce te-ar convinge să ne dai o șansă.',
      q: [
        { id: 'brand_nou', kind: 'text', label: 'Ce te-ar face să cumperi de la un brand nou din România?', starters: ['Aș avea încredere dacă…', 'Aș vrea să văd întâi…', 'M-ar convinge…', 'M-ar opri…'] },
        { id: 'site', kind: 'many', label: 'Ce vrei să găsești pe site-ul unui brand de echipament?', options: ['Teste reale pe teren', 'Specificații detaliate', 'Ghid de mărimi', 'Păreri de la oameni reali', 'Rapoarte de expediție', 'Trasee recomandate', 'Garanție și reparații', 'Livrare și retur simple'] },
      ],
    },
    {
      title: 'Despre tine',
      intro: 'Ne ajută la mărimi și la teste. Mai e o singură pagină după asta, cea la care țin cel mai mult.',
      q: [
        { id: 'croiala', kind: 'one', label: 'Ce croială ți se potrivește?', options: ['Femei', 'Bărbați', 'Oricare'] },
        { id: 'marime', kind: 'one', label: 'Ce mărime porți la geci?', options: ['XS', 'S', 'M', 'L', 'XL', 'XXL'] },
        { id: 'prototip', kind: 'yesno', label: 'Ai vrea să testezi prototipuri VYFORO pe munte?' },
        { id: 'altceva', kind: 'text', short: true, label: 'Mai vrei să ne spui ceva?', starters: ['Mi-ar plăcea ca VYFORO să…', 'Un sfat de la mine…'] },
      ],
    },
    {
      title: 'Hai cu mine pe creastă',
      eyebrow: 'VYFORO 12',
      photo: true,
      intro: 'VYFORO 12 înseamnă 12 vârfuri, în România și în Europa. Începem cu Moldoveanu și Negoiu, iarna, pentru răsărit.',
      letter: ['În august am plecat în Retezat cu un singur prieten. Pe traseu am cunoscut o gașcă din alt oraș și am urcat mai departe împreună.', 'De data asta aș vrea să pornim împreună de la început. Nu trebuie să vii la toate 12. Alegi un vârf pe măsura ta, iar la turele grele mergem doar cu ghid.'],
      sign: 'George',
      q: [
        { id: 'expeditie', kind: 'one', label: 'Vii?', options: ['Da, contează pe mine', 'Da, la o tură pe măsura mea', 'Poate, vreau întâi detalii', 'Nu acum, dar vă urmăresc'] },
        { id: 'expeditie_unde', kind: 'many', label: 'Unde ai merge?', help: 'Alege tot ce te tentează.', options: ['Moldoveanu, iarna', 'Negoiu, iarna', 'Un vârf din țară, vara', 'Un vârf din afara țării', 'Oriunde, doar să fie gașcă bună'] },
        { id: 'expeditie_iarna', kind: 'one', label: 'Ce experiență ai pe munte iarna?', help: 'Orice răspuns e bun. Ne ajută să alegem tura potrivită.', options: ['Niciuna încă', 'Drumeții pe zăpadă', 'Am mers cu colțari și piolet', 'Merg des iarna'] },
        { id: 'varfuri', kind: 'text', short: true, label: 'Ce vârf ai pune tu pe listă?', starters: ['Neapărat… iarna', 'Cel mai frumos traseu pe care l-am făcut…', 'În Europa aș începe cu…'] },
        { id: 'nume', kind: 'line', label: 'Numele tău', placeholder: 'Ca să știu cine vine' },
        { id: 'email', kind: 'contact', label: 'Email sau telefon', help: 'Opțional. Îl folosim doar pentru expediții și pentru testele de echipament.', placeholder: 'Ca să te anunț când pornim' },
      ],
    },
  ];

  const KEY = 'vyforo-survey-v1';
  const root = document.getElementById('survey');
  if (!root) return;
  const ENDPOINT = root.dataset.endpoint || '';
  const stage = root.querySelector('.sv-stage');
  const bar = root.querySelector('.sv-bar i');
  const count = root.querySelector('.sv-count');
  const still = matchMedia('(prefers-reduced-motion: reduce)');

  let answers = {}, sent = false, resume = -1;  // resume: the page reached last time
  let at = -1;  // -1: the welcome page, STEPS.length: the thank-you page
  try { const s = JSON.parse(localStorage.getItem(KEY) || 'null'); if (s && s.answers) { answers = s.answers; resume = Math.min(s.at ?? -1, STEPS.length - 1); if (s.sent) { sent = true; at = STEPS.length; } } } catch (e) { /* a private window: nothing kept */ }
  // it always opens on the welcome page, which offers to go on from the page reached last time
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify({ answers, at: resume, sent })); } catch (e) { /* ignore */ } };

  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
  const btn = (cls, text, onClick) => { const b = el('button', cls, text); b.type = 'button'; b.addEventListener('click', onClick); return b; };

  function choice(q) {
    const wrap = el('div', 'sv-chips');
    wrap.setAttribute('role', 'group');
    const many = q.kind === 'many';
    const sel = () => (many ? (answers[q.id] || []) : answers[q.id]);
    const note = q.max ? el('p', 'sv-note') : null;
    const paint = () => {
      wrap.querySelectorAll('button').forEach((b) => {
        const on = many ? sel().includes(b.dataset.v) : sel() === b.dataset.v;
        b.setAttribute('aria-pressed', String(on));
        b.disabled = !!(many && q.max && !on && sel().length >= q.max);
      });
      if (note) note.textContent = sel().length >= q.max ? `Ai ales ${q.max}. Ca să schimbi, atinge una dintre ele.` : '';
    };
    for (const o of q.options) {
      const b = btn('sv-chip', o, () => {
        if (many) { const cur = new Set(sel()); cur.has(o) ? cur.delete(o) : cur.add(o); answers[q.id] = [...cur]; }
        else answers[q.id] = answers[q.id] === o ? '' : o;
        paint(); save();
      });
      b.dataset.v = o;
      wrap.append(b);
    }
    paint();
    return note ? [wrap, note] : [wrap];
  }

  function textQ(q) {
    const ta = el('textarea', 'sv-text');
    ta.id = 'sv-' + q.id;
    ta.rows = q.short ? 2 : 4;
    ta.value = answers[q.id] || '';
    ta.placeholder = q.short ? 'Scrie aici sau atinge o idee de mai jos' : 'Scrie aici, cu cuvintele tale';
    const grow = () => { ta.style.height = 'auto'; ta.style.height = Math.min(ta.scrollHeight + 2, 420) + 'px'; };
    ta.addEventListener('input', () => { answers[q.id] = ta.value; grow(); save(); });
    requestAnimationFrame(grow);
    const out = [ta];
    const add = (s, list) => {
      const cur = ta.value.trimEnd();
      const piece = s.replace(/(\S)…/g, '$1 …');  // "la…" becomes "la …", so the words you type stand apart
      // a list (accessories) joins with commas; a sentence starts on its own line
      const start = cur ? cur.length + (list ? 2 : 1) : 0;
      ta.value = cur ? cur + (list ? ', ' : '\n') + piece : piece;
      answers[q.id] = ta.value; save(); grow();
      ta.focus();
      const dot = piece.indexOf('…');
      // the first "…" is selected, so typing replaces it; with none, the cursor goes to the end
      if (dot >= 0) ta.setSelectionRange(start + dot, start + dot + 1); else ta.setSelectionRange(ta.value.length, ta.value.length);
    };
    if (q.starters) {
      const box = el('div', 'sv-ideas');
      box.append(el('p', 'sv-ideas-h', q.short ? 'Idei:' : 'Poți începe cu:'));
      const row = el('div', 'sv-ideas-row');
      for (const s of q.starters) row.append(btn('sv-idea', s, () => add(s, q.short)));
      box.append(row);
      out.push(box);
    }
    if (q.words) {
      const box = el('div', 'sv-ideas');
      box.append(el('p', 'sv-ideas-h', 'Ca idee, materiale des întâlnite:'));
      const row = el('div', 'sv-ideas-row');
      for (const w of q.words) row.append(btn('sv-idea word', w, () => add(w, true)));
      box.append(row);
      out.push(box);
    }
    return out;
  }

  function inputQ(q) {
    const i = el('input', 'sv-line');
    i.id = 'sv-' + q.id;
    i.type = q.kind === 'email' ? 'email' : 'text';
    if (q.kind === 'email') { i.autocomplete = 'email'; i.inputMode = 'email'; } else i.autocomplete = q.kind === 'contact' ? 'on' : 'name';
    i.placeholder = q.placeholder || '';
    i.value = answers[q.id] || '';
    i.addEventListener('input', () => { answers[q.id] = i.value.trim(); save(); });
    i.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); next(); } });
    return [i];
  }

  function yesno(q) {
    const wrap = el('div', 'sv-chips');
    const paint = () => wrap.querySelectorAll('button').forEach((b) => b.setAttribute('aria-pressed', String(answers[q.id] === b.dataset.v)));
    for (const o of ['Da', 'Poate', 'Nu']) {
      const b = btn('sv-chip', o, () => { answers[q.id] = answers[q.id] === o ? '' : o; paint(); save(); });
      b.dataset.v = o; wrap.append(b);
    }
    paint();
    return [wrap];
  }

  function question(q) {
    const f = el('div', 'sv-q');
    const id = 'sv-' + q.id;
    const isField = ['text', 'line', 'email', 'contact'].includes(q.kind);
    const lab = el(isField ? 'label' : 'p', 'sv-label', q.label);
    if (isField) lab.htmlFor = id; else lab.id = id + '-l';
    f.append(lab);
    if (q.help) f.append(el('p', 'sv-help', q.help));
    const parts = q.kind === 'text' ? textQ(q) : ['line', 'email', 'contact'].includes(q.kind) ? inputQ(q) : q.kind === 'yesno' ? yesno(q) : choice(q);
    if (!isField) parts[0].setAttribute('aria-labelledby', id + '-l');
    f.append(...parts);
    return f;
  }

  function nav(backTo, nextLabel, onNext) {
    const n = el('div', 'sv-nav');
    if (backTo !== null) n.append(btn('btn ghost sv-back', 'Înapoi', () => go(backTo)));
    const b = btn('btn sv-next', nextLabel, onNext);
    b.append(Object.assign(el('span', 'arrow'), { ariaHidden: 'true' }));
    n.append(b);
    return n;
  }

  function page() {
    const p = el('section', 'sv-page');
    p.tabIndex = -1;
    if (at < 0) {
      p.classList.add('sv-welcome');
      p.append(el('p', 'eyebrow', 'Chestionar VYFORO'));
      p.append(el('h1', 'sv-h', 'Ajută-ne să facem echipament mai bun.'));
      p.append(el('p', 'sv-intro', 'Vrem să pornim de la ce trăiesc oamenii pe munte, nu de la ce credem noi. Spune-ne ce te-a încurcat, ce ți-a lipsit și ce iei cu tine.'));
      const facts = el('ul', 'sv-facts');
      for (const t of ['10 pagini scurte, cam 7 minute', 'Toate întrebările sunt opționale', 'Sub fiecare întrebare ai idei de unde să începi', 'Răspunsurile rămân salvate dacă închizi pagina', 'La final te așteaptă o invitație']) facts.append(el('li', '', t));
      p.append(facts);
      if (resume > 0) {
        p.append(el('p', 'sv-help', `Ai început deja și ai ajuns la pagina ${resume + 1}. Răspunsurile tale sunt păstrate.`));
        const n = nav(null, 'Continuă', () => go(resume));
        n.prepend(btn('btn ghost', 'De la început', () => { answers = {}; go(0); }));
        p.append(n);
      } else p.append(nav(null, 'Începem', () => go(0)));
      return p;
    }
    if (at >= STEPS.length) {
      p.classList.add('sv-welcome');
      p.append(el('p', 'eyebrow', 'Gata'));
      p.append(el('h1', 'sv-h', 'Mulțumim. Chiar contează.'));
      p.append(el('p', 'sv-intro', 'Citim fiecare răspuns. Din ele pornim primul rucsac și ce urmează după el.'));
      if ((answers.expeditie || '').startsWith('Da')) p.append(el('p', 'sv-intro', answers.email ? 'Și ne vedem pe creastă. Te anunț când stabilim prima tură.' : 'Și ne vedem pe creastă. Scrie-mi, ca să știu cum te anunț când stabilim prima tură.'));
      const a = el('a', 'btn', 'Vezi site-ul VYFORO'); a.href = 'index.html';
      // a phone passed to someone else: a fresh, empty questionnaire
      const again = btn('btn ghost', 'Completează din nou', () => { answers = {}; sent = false; resume = -1; try { localStorage.removeItem(KEY); } catch (e) { /* ignore */ } go(-1); });
      const n = el('div', 'sv-nav'); n.append(again, a); p.append(n);
      return p;
    }
    const s = STEPS[at];
    if (s.photo && root.dataset.photo) {
      const im = el('img', 'sv-photo'); im.src = root.dataset.photo; im.width = 1440; im.height = 900;
      im.alt = 'George pe un traseu stâncos din Retezat, cu rucsacul în spate, un lac și creste în depărtare';
      p.append(im);
    }
    p.append(el('p', 'eyebrow', s.eyebrow || `${at + 1} · ${s.title}`));
    p.append(el('h1', 'sv-h', s.title));
    p.append(el('p', 'sv-intro', s.intro));
    if (s.letter) {
      const b = el('blockquote', 'sv-letter');
      for (const t of s.letter) b.append(el('p', '', t));
      b.append(el('footer', '', s.sign));
      p.append(b);
    }
    for (const q of s.q) p.append(question(q));
    const last = at === STEPS.length - 1;
    const msg = el('p', 'sv-msg'); msg.setAttribute('role', 'status');
    p.append(nav(at === 0 ? -1 : at - 1, last ? 'Trimite răspunsurile' : 'Mai departe', last ? () => send(msg) : next));
    p.append(msg);
    return p;
  }

  function render(dir) {
    const p = page();
    const old = stage.firstElementChild;
    stage.replaceChildren(p);
    if (old && !still.matches) p.animate([{ opacity: 0, transform: `translateX(${dir * 28}px)` }, { opacity: 1, transform: 'none' }], { duration: 320, easing: 'cubic-bezier(.2,.7,.2,1)' });
    const shown = Math.max(0, Math.min(at, STEPS.length));
    bar.style.width = `${(shown / STEPS.length) * 100}%`;
    count.textContent = at >= 0 && at < STEPS.length ? `Pagina ${at + 1} din ${STEPS.length}` : '';
    root.dataset.at = at < 0 ? 'start' : at >= STEPS.length ? 'end' : 'step';
    window.scrollTo({ top: 0, behavior: 'instant' });
    if (old) p.focus({ preventScroll: true });
  }
  function go(n) { const dir = n > at ? 1 : -1; at = n; if (at >= 0) resume = Math.min(at, STEPS.length - 1); save(); if (history.state?.sv !== at) history.pushState({ sv: at }, ''); render(dir); }
  function next() { go(at + 1); }
  window.addEventListener('popstate', (e) => { if (e.state && typeof e.state.sv === 'number' && at < STEPS.length) { const dir = e.state.sv > at ? 1 : -1; at = e.state.sv; if (at >= 0) resume = at; save(); render(dir); } });

  async function send(msg) {
    const hp = document.getElementById('sv-hp');
    if (hp && hp.value) { go(STEPS.length); return; }  // filled by a bot
    if (!ENDPOINT) { msg.textContent = 'Chestionarul nu primește încă răspunsuri. Răspunsurile tale rămân salvate pe acest telefon sau calculator.'; return; }
    const b = root.querySelector('.sv-next');
    b.disabled = true; msg.textContent = 'Se trimit…';
    const row = { trimis: new Date().toISOString(), limba: document.documentElement.lang };
    for (const s of STEPS) for (const q of s.q) { const v = answers[q.id]; row[q.id] = Array.isArray(v) ? v.join(', ') : (v || ''); }
    try {
      // text/plain keeps it a simple request, which Apps Script accepts from any site
      await fetch(ENDPOINT, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(row) });
      sent = true;
      go(STEPS.length);
    } catch (e) {
      b.disabled = false;
      msg.textContent = 'Nu s-a putut trimite. Verifică internetul și încearcă din nou; răspunsurile au rămas salvate.';
    }
  }

  history.replaceState({ sv: at }, '');
  render(1);
})();
