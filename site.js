document.getElementById('yr').textContent = new Date().getFullYear();

const menu = document.getElementById('menu'), nav = document.getElementById('nav');
const toggle = open => { nav.classList.toggle('open', open); menu.setAttribute('aria-expanded', open); };
menu.addEventListener('click', () => toggle(!nav.classList.contains('open')));
nav.addEventListener('click', e => { if (e.target.closest('a')) toggle(false); });

const q = document.getElementById('q');
if (q) {
  // Match regardless of hamza, taa marbuta, alef maqsura and diacritics.
  const norm = s => s.replace(/[\u064B-\u0652\u0640]/g, '').replace(/[أإآ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي').toLowerCase().trim();
  const rows = [...document.querySelectorAll('#list .row')].map(el => [el, norm(el.textContent)]);
  q.addEventListener('input', () => {
    const words = norm(q.value).split(/\s+/);
    let shown = 0;
    for (const [el, text] of rows) {
      el.hidden = !words.every(w => text.includes(w));
      if (!el.hidden) shown++;
    }
    document.getElementById('none').hidden = shown > 0;
  });
}
