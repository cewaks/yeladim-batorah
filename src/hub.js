// Biblioteca da coleção: um episódio por parashá.
const BOOKS = { noach: NOACH, vayera: VAYERA };
const EPS = [
  { n: 1, t: 'חיים ותיבת נח', p: 'פרשת נח', open: 'noach', art: () => A.sky('gCalm') + A.rainbow(200, 250, 190, 10) + A.sea(196, true) + A.ark(200, 196, .85) + A.haim(150, 162, .62, { wave: true }) + A.bird(320, 92, 1.1, { leaf: true }) },
  { n: 2, t: 'חיים והאורחים של אברהם', p: 'פרשת וירא', open: 'vayera', fresh: true, art: () => VAYERA.pages.cover.art() },
  { n: 3, t: 'חיים והסולם של יעקב', p: 'פרשת ויצא', art: () => A.sky('gNight') + A.stars(36, 200) + `<path d="M180 250 L215 10 M230 250 L265 10" stroke="#e3c27a" stroke-width="6"/>${[0, 1, 2, 3, 4, 5, 6, 7].map(i => `<path d="M${183 + i * 4.3} ${225 - i * 29} H${233 + i * 4.3}" stroke="#e3c27a" stroke-width="5"/>`).join('')}` + A.glow(222, 40, 70) + A.dunes(220) },
  { n: 4, t: 'חיים ויוסף בארמון', p: 'פרשת מקץ', art: () => A.sky('gDesert') + A.sun(320, 56, 26) + `<path d="M40 200 L120 90 L200 200Z" fill="#e8b264"/><path d="M120 90 L200 200 L150 200Z" fill="#000" opacity=".12"/><path d="M170 200 L230 120 L290 200Z" fill="#f3c97f"/>` + A.dunes(200) + A.palm(340, 216, .7) },
  { n: 5, t: 'חיים בקריעת ים סוף', p: 'פרשת בשלח', art: () => A.sky('gCalm') + `<path d="M0 60 Q90 50 150 90 L170 260 H0Z" fill="url(#gSea)"/><path d="M400 60 Q310 50 250 90 L230 260 H400Z" fill="url(#gSea)"/><path d="M170 260 L150 90 Q200 110 250 90 L230 260Z" fill="#f3c97f"/>` + A.glow(200, 70, 60) },
  { n: 6, t: 'חיים במעמד הר סיני', p: 'פרשת יתרו', art: () => A.sky('gStorm') + `<path d="M40 260 L200 70 L360 260Z" fill="#8a6a4a"/><path d="M200 70 L360 260 L250 260Z" fill="#000" opacity=".15"/>` + A.cloud(200, 74, 1.4, '#9aa6bb') + A.glow(200, 60, 80) + `<path d="M120 40 l-12 24 h10 l-8 22 M290 36 l-12 24 h10 l-8 22" stroke="#ffd93b" stroke-width="4" fill="none"/>` }
];

{
  const shelf = document.getElementById('shelf');
  shelf.innerHTML = EPS.map(e => {
    const lock = !e.open;
    const act = e.open ? `<button class="read" type="button" data-open="${e.open}">לקריאה</button>`
        : `<span class="soon">בקרוב</span>`;
    return `<article class="ep${lock ? ' lock' : ''}"><div class="cov">${svg(e.art())}${e.fresh ? '<span class="new">חדש השבוע</span>' : ''}</div>
      <div class="meta"><span class="num">פרק ${e.n} · ${e.p}</span><h3>${e.t}</h3>${act}</div></article>`;
  }).join('');
  document.getElementById('hero').innerHTML = svg(A.sky('gNight') + A.stars(50, 200) + `<circle cx="330" cy="54" r="22" fill="#fff6c8"/><circle cx="340" cy="48" r="20" fill="#16285e"/>` +
    G('translate(-60 0)', A.ark(160, 120, .22)) + A.tent(300, 150, .22) + `<path d="M0 230 Q200 190 400 230 V260 H0Z" fill="#1b2f6e"/>` + A.glow(200, 160, 110) + A.haim(200, 236, 1.05, { book: true }) +
    A.sparkles([[120, 140, 8], [280, 130, 7], [150, 90, 5], [250, 80, 6], [92, 190, 5], [312, 186, 6]]));

  const lib = document.getElementById('lib'), rd = document.getElementById('reader');
  let r = null;
  const close = () => { r && r.stop(); rd.hidden = true; lib.hidden = false; document.body.classList.remove('reading'); if (location.hash) history.replaceState(null, '', location.pathname + location.search); };
  const key = () => location.hash.slice(1);
  const open = (k, d) => {
    if (!BOOKS[k]) return;
    r && r.stop();
    lib.hidden = true; rd.hidden = false; document.body.classList.add('reading');
    r = Reader(rd, BOOKS[k], { id: d && d.id, hist: d && d.hist, onClose: close });
    if (key() !== k) location.hash = k;
    r.focus();
  };
  shelf.addEventListener('click', e => { const b = e.target.closest('[data-open]'); if (b) open(b.dataset.open); });
  addEventListener('hashchange', () => { if (BOOKS[key()]) open(key()); else if (!rd.hidden) close(); });
  const h = window.claude?.hot;
  const boot = (d) => { if (BOOKS[key()]) open(key(), d); };
  h?.ready ? h.ready(boot) : boot(h?.data);
}
