/* ==========================================================================
   Runtime for the Introductory Meeting & Possible Intake deck.
   No storage, no network calls: the patient's name lives in this page only.
   ========================================================================== */
(() => {
  const deck = document.querySelector('deck-stage');
  const slides = [...document.querySelectorAll('deck-stage > section')];
  const TOTAL = slides.length + 1;   // the welcome screen is page 01 of the record
  const DECK_NAME = 'Introductory Meeting & Possible Intake — Optimal Clinic, Barrie';
  const pad = (n) => String(n).padStart(2, '0');

  /* ── 1. Every slide gets the same footer, numbered as printed, with a mark
          on the progress line where each Part of the meeting begins ── */
  const partAt = slides.map((x, j) => (x.hasAttribute('data-part') ? j : -1)).filter((j) => j >= 0);
  slides.forEach((s, i) => {
    if (s.hasAttribute('data-nofoot')) return;
    const f = document.createElement('div');
    f.className = 'foot';
    f.innerHTML =
      '<span><img class="logo logo-light" src="assets/logos/OptimalLogo-Green.png" alt="Optimal">' +
      '<img class="logo logo-dark" src="assets/logos/Optimal-Logo-Inverted.png" alt="Optimal"></span>' +
      '<span class="track"><i></i></span>' +
      '<span class="meta"><span class="pg"></span><span class="nm"></span></span>';
    f.querySelector('.pg').textContent = pad(i + 2) + ' / ' + pad(TOTAL);
    f.querySelector('.nm').textContent = DECK_NAME;
    const bar = f.querySelector('.track i');
    bar.style.setProperty('--p0', ((i + 1) / TOTAL).toFixed(4));
    bar.style.setProperty('--p', ((i + 2) / TOTAL).toFixed(4));
    partAt.forEach((j) => {
      const m = document.createElement('b');
      m.style.left = ((j + 2) / TOTAL * 100).toFixed(3) + '%';
      if (j <= i) m.className = 'past';
      bar.parentNode.appendChild(m);
    });
    s.appendChild(f);
  });

  /* Glass panes catch the light once as they arrive (unless a slide already
     draws something of its own on top of the pane). */
  document.querySelectorAll('deck-stage > section :is(.glass, .glass-dark)').forEach((g) => {
    if (getComputedStyle(g, '::after').content !== 'none') return;
    if (getComputedStyle(g).position === 'static') g.style.position = 'relative';
    g.classList.add('has-sheen');
  });

  /* A figure marked data-count counts up to itself when its slide arrives. */
  const counters = [...document.querySelectorAll('deck-stage [data-count]')].map((el) => {
    const m = el.textContent.match(/^(\D*)(\d[\d,]*)(.*)$/);
    return m && { el, pre: m[1], n: +m[2].replace(/,/g, ''), comma: m[2].includes(','), post: m[3], text: el.textContent };
  }).filter(Boolean);
  const countUp = (s) => counters.filter((c) => s.contains(c.el)).forEach((c) => {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const t0 = performance.now() + (+c.el.dataset.countDelay || 250), dur = +c.el.dataset.countDur || 1400;
    const tick = (now) => {
      const p = Math.min(1, Math.max(0, (now - t0) / dur));
      const v = Math.round(c.n * (1 - Math.pow(1 - p, 3)));
      c.el.textContent = p < 1 ? c.pre + (c.comma ? v.toLocaleString('en-CA') : v) + c.post : c.text;
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  });
  window.addEventListener('beforeprint', () => counters.forEach((c) => { c.el.textContent = c.text; }));

  /* Geese: each flock is drawn, not pictured. A V of birds whose wings beat,
     each a little out of step and bobbing on the air, while kit.css carries
     the whole flock across the sky. Replaces every img.geese in place. */
  const NS = 'http://www.w3.org/2000/svg';
  const WINGS = [
    'M-16 -9 Q-8 -7.5 0 1 Q8 -7.5 16 -9',    // up
    'M-17.5 -1 Q-8 -3.5 0 1 Q8 -3.5 17.5 -1', // through
    'M-13.5 8 Q-7 -0.5 0 1 Q7 -0.5 13.5 8',  // down
  ];
  const FLOCK = [[26, 70, 1], [60, 54, 0.94], [95, 40, 0.9], [131, 27, 0.86], [167, 15, 0.82], [62, 88, 0.95], [98, 103, 0.9], [135, 117, 0.85]];
  const flock = (img) => {
    const svg = document.createElementNS(NS, 'svg');
    svg.setAttribute('viewBox', '0 0 300 136');
    svg.setAttribute('aria-hidden', 'true');
    svg.setAttribute('class', img.getAttribute('class'));
    if (img.getAttribute('style')) svg.setAttribute('style', img.getAttribute('style'));
    FLOCK.forEach(([x, y, k], i) => {
      const beat = (0.86 + ((i * 37) % 9) * 0.04).toFixed(2);
      const g = document.createElementNS(NS, 'g');
      g.setAttribute('transform', `translate(${x} ${y}) scale(${k})`);
      g.innerHTML =
        `<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="${(2.6 + (i % 4) * 0.3).toFixed(1)}s" begin="-${(i * 0.7).toFixed(1)}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>` +
        `<path d="${WINGS[0]}" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">` +
        `<animate attributeName="d" values="${WINGS[0]};${WINGS[1]};${WINGS[2]};${WINGS[1]};${WINGS[0]}" keyTimes="0;0.22;0.42;0.7;1" dur="${beat}s" begin="-${((i * 0.29) % 1).toFixed(2)}s" repeatCount="indefinite" calcMode="spline" keySplines="0.4 0 0.6 1;0.4 0 0.6 1;0.4 0 0.6 1;0.4 0 0.6 1"/></path>` +
        `<ellipse cx="0" cy="1.6" rx="2.6" ry="1.7" fill="currentColor"/></g>`;
      svg.appendChild(g);
    });
    img.replaceWith(svg);
    if (matchMedia('(prefers-reduced-motion: reduce)').matches && svg.pauseAnimations) svg.pauseAnimations();
  };
  document.querySelectorAll('img.geese').forEach(flock);

  /* Part numbers: an outline of the same numeral, laid exactly over the text
     (which keeps the layout), draws itself in and then fills (kit.css). */
  const drawNums = () => document.querySelectorAll('.divider .div-num').forEach((el) => {
    if (el.classList.contains('drawn')) return;
    const n = el.textContent.trim();
    const probe = document.createElement('span');
    probe.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline';
    el.appendChild(probe);
    const base = probe.offsetTop;
    probe.remove();
    const cs = getComputedStyle(el);
    const svg = document.createElementNS(NS, 'svg');
    svg.setAttribute('aria-hidden', 'true');
    svg.setAttribute('width', el.offsetWidth);
    svg.setAttribute('height', el.offsetHeight);
    const t = document.createElementNS(NS, 'text');
    t.setAttribute('x', '0');
    t.setAttribute('y', String(base));
    t.style.fontSize = cs.fontSize;
    t.style.letterSpacing = cs.letterSpacing;
    t.textContent = n;
    svg.appendChild(t);
    el.appendChild(svg);
    el.classList.add('drawn');
  });
  (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(drawNums);

  /* ── 2. Slides come alive only while they are up, and only once the
          meeting has started (nothing plays behind the cover screens) ── */
  const hooks = (window.DeckHooks = window.DeckHooks || {});
  let live = false;
  let current = null;
  const hookOf = (s) => (s && s.dataset.hook ? hooks[s.dataset.hook] : null);
  const replay = (s) => {
    s.classList.remove('in-view');
    void s.offsetWidth;   // restart every CSS animation in the slide
    s.classList.add('in-view');
  };
  /* Step slides that share the computer and phone. */
  const devices = (x) => !!(x && x.classList.contains('sys') && x.querySelector('.stage .comp'));
  const stepOf = (x) => (x && x.classList.contains('sys') ? [...x.querySelectorAll('.steps li')].findIndex((li) => li.classList.contains('on')) : -1);
  /* The steps list's marker starts where the last step slide left it. */
  const placePip = (s, prev) => {
    const list = s.classList.contains('sys') && s.querySelector('.steps');
    if (!list) return;
    const lis = [...list.querySelectorAll('li')];
    const on = lis.findIndex((li) => li.classList.contains('on'));
    if (on < 0) return;
    let pip = list.querySelector('.pip');
    if (!pip) {
      pip = document.createElement('span');
      pip.className = 'pip';
      pip.setAttribute('aria-hidden', 'true');
      list.appendChild(pip);
      list.classList.add('has-pip');
    }
    const y = (i) => lis[i].offsetTop + (lis[i].offsetHeight - 12) / 2;
    const from = prev && prev !== s ? stepOf(prev) : -1;
    pip.style.transition = 'none';
    pip.style.transform = 'translateY(' + y(from >= 0 ? from : on) + 'px)';
    void pip.offsetWidth;
    pip.style.transition = '';
    requestAnimationFrame(() => { pip.style.transform = 'translateY(' + y(on) + 'px)'; });
  };
  const activate = (s) => {
    const prev = current;
    if (prev && prev !== s) {
      // The next slide fades in over this one (kit.css), so it keeps its
      // finished state until it is covered, then rests.
      setTimeout(() => {
        if (current === prev) return;
        prev.classList.remove('in-view', 'cont');
        const h = hookOf(prev);
        if (h && h.leave) h.leave(prev);
      }, 600);
    }
    current = s;
    if (!s) return;
    s.classList.toggle('cont', !!prev && prev !== s && devices(prev) && devices(s));
    placePip(s, prev);
    replay(s);
    if (live) countUp(s);
    const h = hookOf(s);
    if (live && h && h.enter) h.enter(s);
  };
  deck.addEventListener('slidechange', (e) => activate(e.detail.slide));
  const start = () => {
    live = true;
    const s = document.querySelector('deck-stage > section[data-deck-active]') || slides[0];
    current = null;
    activate(s);
  };
  window.__deckStop = () => {
    live = false;
    const h = hookOf(current);
    if (h && h.leave) h.leave(current);
  };

  /* ── 3. Fullscreen: F, the floating control, or the preparation screen ── */
  const root = document.documentElement;
  const isFs = () => !!(document.fullscreenElement || document.webkitFullscreenElement);
  const fsOK = !!(root.requestFullscreen || root.webkitRequestFullscreen);
  const toggleFs = () => {
    if (!fsOK) return;
    const p = isFs()
      ? (document.exitFullscreen || document.webkitExitFullscreen).call(document)
      : (root.requestFullscreen || root.webkitRequestFullscreen).call(root);
    if (p && p.catch) p.catch(() => {});
  };
  const syncFs = () => document.querySelectorAll('[data-fullscreen-toggle]').forEach((b) => {
    const on = isFs();
    b.classList.toggle('on', on);
    b.setAttribute('aria-pressed', String(on));
    const l = b.querySelector('.fs-label');
    if (l) l.textContent = on ? 'Exit fullscreen' : 'Fullscreen';
  });
  ['fullscreenchange', 'webkitfullscreenchange'].forEach((ev) => document.addEventListener(ev, syncFs));
  document.querySelectorAll('[data-fullscreen-toggle]').forEach((b) => {
    if (!fsOK) { b.hidden = true; b.dataset.unsupported = '1'; return; }
    b.addEventListener('click', (e) => { e.stopPropagation(); toggleFs(); });
  });
  window.addEventListener('keydown', (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.target && /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    if (e.key === 'f' || e.key === 'F') { e.preventDefault(); toggleFs(); }
  });
  syncFs();

  /* ── 4. Preparation → welcome → presentation, and the PDF record ── */
  const prep = document.getElementById('prep-screen');
  const welcome = document.getElementById('welcome-screen');
  const nameInput = document.getElementById('patient-name');
  const dateInput = document.getElementById('session-date');
  const welcomeName = document.getElementById('welcome-name');
  const welcomeMeta = document.getElementById('welcome-meta');
  const welcomeTtl = welcome.querySelector('.welcome-title');
  const beginBtn = document.getElementById('welcome-begin');
  const exportFab = document.getElementById('export-fab');
  const fsFab = document.getElementById('fullscreen-fab');
  const coverStage = document.getElementById('cover-stage');
  const coverCanvas = document.getElementById('cover-canvas');

  const fitCover = () => {
    const s = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
    coverCanvas.style.transform = 'scale(' + s + ')';
  };
  fitCover();
  window.addEventListener('resize', fitCover);

  const iso = (d) => d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
  const today = new Date();
  dateInput.value = iso(today);
  // Names are typed here only, never read from the address: a ?name= link
  // would put a patient's name in server logs and browser history.
  window.__deckLocked = true;
  const getName = () => (nameInput.value || '').trim();
  const fmtDate = (s) => {
    const [y, m, d] = (s || '').split('-').map(Number);
    if (!y) return '';
    return new Date(y, m - 1, d).toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
  };
  const syncWelcome = () => {
    const name = getName();
    welcomeName.textContent = name;
    welcomeMeta.textContent = [fmtDate(dateInput.value), 'Optimal Clinic, Barrie'].filter(Boolean).join('  ·  ');
    welcomeTtl.classList.toggle('no-name', !name);
  };
  nameInput.addEventListener('input', syncWelcome);
  dateInput.addEventListener('input', syncWelcome);
  syncWelcome();

  let started = false;
  let coverTimer;
  const openWelcome = () => {
    clearTimeout(coverTimer);
    syncWelcome();
    prep.classList.add('fade-out');
    welcome.hidden = false;
    welcome.classList.remove('fade-out', 'is-on');
    coverTimer = setTimeout(() => { prep.hidden = true; }, 640);
    requestAnimationFrame(() => requestAnimationFrame(() => {
      welcome.classList.add('is-on');
      beginBtn.focus({ preventScroll: true });
    }));
  };
  const backToPrep = () => {
    clearTimeout(coverTimer);
    welcome.classList.add('fade-out');
    prep.hidden = false;
    prep.classList.remove('fade-out');
    coverTimer = setTimeout(() => { welcome.hidden = true; welcome.classList.remove('is-on'); }, 640);
    setTimeout(() => { nameInput.focus({ preventScroll: true }); nameInput.select(); }, 60);
  };
  const begin = () => {
    if (started) return;
    started = true;
    clearTimeout(coverTimer);
    window.__deckLocked = false;
    coverStage.classList.add('fade-out');
    coverTimer = setTimeout(() => { coverStage.hidden = true; }, 640);
    if (document.activeElement && document.activeElement.blur) document.activeElement.blur();
    exportFab.hidden = false;
    if (fsFab.dataset.unsupported !== '1') fsFab.hidden = false;
    start();
  };
  document.getElementById('prep-form').addEventListener('submit', (e) => { e.preventDefault(); openWelcome(); });
  welcome.addEventListener('click', begin);
  window.addEventListener('keydown', (e) => {
    if (started || coverStage.hidden || coverStage.classList.contains('fade-out')) return;
    const up = !welcome.hidden && !welcome.classList.contains('fade-out');
    if (!up) return;
    if (['ArrowRight', 'Enter', ' ', 'Spacebar', 'PageDown'].includes(e.key)) { e.preventDefault(); begin(); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); backToPrep(); }
  });

  const exportPDF = () => {
    syncWelcome();
    const prev = document.title;
    document.title = 'Optimal — Introductory Meeting — ' + (getName() || 'Patient') + ' — ' + (dateInput.value || iso(today));
    const done = () => { document.title = prev; window.removeEventListener('afterprint', done); };
    window.addEventListener('afterprint', done);
    setTimeout(() => window.print(), 60);
  };
  document.getElementById('prep-export').addEventListener('click', exportPDF);
  exportFab.addEventListener('click', exportPDF);
  document.querySelectorAll('[data-export-pdf]').forEach((b) => b.addEventListener('click', exportPDF));

  /* B (or .) blanks the screen to paper while the conversation takes over;
     any key, or a click, brings the slide back without moving the deck. */
  const blank = document.createElement('div');
  blank.id = 'blank';
  blank.setAttribute('aria-hidden', 'true');
  document.body.appendChild(blank);
  blank.addEventListener('click', () => blank.classList.remove('on'));
  window.addEventListener('keydown', (e) => {
    if (!started || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.target && /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    if (e.key === 'b' || e.key === 'B' || e.key === '.') {
      e.preventDefault(); e.stopImmediatePropagation();
      blank.classList.toggle('on');
    } else if (blank.classList.contains('on')) {
      e.preventDefault(); e.stopImmediatePropagation();
      blank.classList.remove('on');
    }
  }, true);

  let fabTimer;
  window.addEventListener('mousemove', () => {
    document.body.classList.remove('idle');
    if (!started) return;
    exportFab.classList.add('avail');
    fsFab.classList.add('avail');
    clearTimeout(fabTimer);
    fabTimer = setTimeout(() => {
      exportFab.classList.remove('avail'); fsFab.classList.remove('avail');
      document.body.classList.add('idle');
    }, 2600);
  }, { passive: true });

  // Review only: ?dev skips the cover screens (no name is ever read from the address).
  if (/[?&]dev\b/.test(location.search)) {
    coverStage.hidden = true;
    started = true;
    window.__deckLocked = false;
    requestAnimationFrame(start);
  } else {
    requestAnimationFrame(() => nameInput.focus({ preventScroll: true }));
  }
})();
