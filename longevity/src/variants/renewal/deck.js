/* ==========================================================================
   Renewal deck: the optional "make it theirs" fields.
   Typed on the preparation screen, shown on the slides, never stored and
   never read from or written to the address. Everything is optional: a
   blank field leaves the slide's general wording in place.
   ========================================================================== */
(() => {
  const $ = (id) => document.getElementById(id);
  const val = (id) => (($(id) && $(id).value) || '').trim();
  const fills = [...document.querySelectorAll('deck-stage [data-fill]')];
  fills.forEach((el) => { el.dataset.was = el.textContent; });
  const fill = (key, text) => fills.forEach((el) => { if (el.dataset.fill === key) el.textContent = text || el.dataset.was; });
  const ORD = ['', 'first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth',
    'eleventh', 'twelfth', 'thirteenth', 'fourteenth', 'fifteenth', 'sixteenth', 'seventeenth', 'eighteenth', 'nineteenth', 'twentieth'];
  const longDate = (s) => {
    const [y, m, d] = (s || '').split('-').map(Number);
    return y ? new Date(y, m - 1, d).toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' }) : '';
  };
  const whole = (id) => { const v = val(id); return /^\d{1,4}$/.test(v) ? +v : null; };

  const year = document.querySelector('.s-year');
  const then = document.querySelector('.s-then');
  const ahead = document.querySelector('.s-ahead');
  const tiles = year ? [...year.querySelectorAll('.tile')].map((li) => ({
    li, b: li.querySelector('b'), span: li.querySelector('span'), word: li.querySelector('b').textContent, label: li.querySelector('span').textContent, n: null,
  })) : [];

  const sync = () => {
    // the coming year, and when it starts
    const done = whole('rn-years');
    const next = done && done >= 1 ? done + 1 : 0;
    const renew = longDate(val('rn-renew'));
    fill('chip-b', next ? 'Your ' + (ORD[next] || next + 'th') + ' year' : '');
    fill('chip-s', next ? (renew ? 'begins ' + renew : 'as an Optimal member') : (renew ? 'Renews ' + renew : ''));
    fill('renew-fact', renew);
    fill('renew-line', renew ? 'Renews on ' + renew + '.' : '');
    fill('renew-step', renew ? 'On ' + renew : '');

    // the year in numbers: a typed count replaces the tile's general wording
    tiles.forEach((t) => {
      t.n = whole('rn-' + t.li.dataset.stat);
      const has = t.n !== null;
      t.li.classList.toggle('has-n', has);
      t.b.textContent = has ? String(t.n) : t.word;
      t.span.textContent = has ? t.li.dataset.nLabel : t.label;
    });

    // then and now: a row shows when it has a marker and at least one value
    if (then) {
      let rows = 0;
      [1, 2, 3].forEach((i) => {
        const m = val('rn-m' + i), a = val('rn-a' + i), b = val('rn-b' + i);
        const on = !!m && (!!a || !!b);
        const row = then.querySelector('[data-row="' + i + '"]');
        row.hidden = !on;
        if (on) {
          rows++; fill('m' + i, m); fill('a' + i, a || '–'); fill('b' + i, b || '–');
          row.querySelectorAll('b').forEach((el) => el.classList.toggle('long', el.textContent.length > 7));
        }
      });
      then.classList.toggle('has-rows', rows > 0);
    }

    // goals for the year ahead
    if (ahead) {
      let goals = 0;
      [1, 2, 3].forEach((i) => {
        const g = val('rn-g' + i);
        const li = ahead.querySelector('[data-goal="' + i + '"]');
        li.hidden = !g;
        if (g) { goals++; li.querySelector('.dot-num').textContent = String(goals).padStart(2, '0'); fill('g' + i, g); }
      });
      ahead.classList.toggle('has-goals', goals > 0);
      fill('goals-over', goals ? "What we're working toward" : '');
    }
  };
  document.querySelectorAll('.prep-extra input').forEach((i) => i.addEventListener('input', sync));
  window.addEventListener('beforeprint', sync);
  sync();

  /* The year slide: each typed count runs up as its tile lands. */
  let rafs = [];
  const settle = () => { rafs.forEach(cancelAnimationFrame); rafs = []; tiles.forEach((t) => { if (t.n !== null) t.b.textContent = String(t.n); }); };
  (window.DeckHooks = window.DeckHooks || {}).year = {
    enter() {
      settle();
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      tiles.forEach((t) => {
        if (t.n === null || t.n < 2) return;
        const delay = (parseFloat(t.li.style.getPropertyValue('--d')) || 0) * 1000 + 250;
        const t0 = performance.now() + delay, dur = 1300;
        t.b.textContent = '0';
        const tick = (now) => {
          const p = Math.min(1, Math.max(0, (now - t0) / dur));
          t.b.textContent = String(Math.round(t.n * (1 - Math.pow(1 - p, 3))));
          if (p < 1) rafs.push(requestAnimationFrame(tick));
        };
        rafs.push(requestAnimationFrame(tick));
      });
    },
    leave: settle,
  };
  window.addEventListener('beforeprint', settle);
})();
