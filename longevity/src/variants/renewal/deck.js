
/* ── Renewal deck only: the family-discount switch on the preparation screen.
   On, the pricing slide shows the family price. It is a class on the slide and
   nothing more: not stored, not sent, not in the address. ── */
(() => {
  const plans = document.querySelector('deck-stage .s-plans');
  const radios = [...document.querySelectorAll('input[name="family-discount"]')];
  if (!plans || !radios.length) return;
  const sync = () => plans.classList.toggle('is-family', radios.some((r) => r.checked && r.value === 'on'));
  radios.forEach((r) => r.addEventListener('change', sync));
  window.addEventListener('pageshow', sync);
  window.addEventListener('beforeprint', sync);
  sync();
})();
