// Prateleira do Haim / da Ma'ayan: as 12 parashot de Bereshit, com estrelas nas que terminaram.
{
  const shelf = document.getElementById('shelf'), lib = document.getElementById('lib'), rd = document.getElementById('reader');
  document.getElementById('hero').innerHTML = svg(A.sky('gNight') + A.stars(50, 200) + A.moon(330, 54, 22) + G('translate(-60 0)', A.ark(160, 120, .22)) + A.tent(300, 150, .22) + `<path d="M0 230 Q200 190 400 230 V260 H0Z" fill="#1b2f6e"/>` + A.glow(200, 160, 110) + A.hero(200, 236, 1.05, { book: true }) + A.sparkles([[120, 140, 8], [280, 130, 7], [150, 90, 5], [250, 80, 6]]));
  const done = () => store.get(`${HERO.key}-done`, []);
  function draw() {
    const d = done(), nextK = (ADV.find(b => !d.includes(b.k)) || {}).k;
    document.getElementById('prog').textContent = `${d.length} מתוך ${ADV.length} פרשות`;
    document.getElementById('bar').style.width = (100 * d.length / ADV.length) + '%';
    shelf.innerHTML = ADV.map((b, n) => `<article class="ep${d.includes(b.k) ? ' done' : ''}"><div class="cov">${svg(b.pages.cover.art())}${b.k === nextK ? '<span class="new">הבא בתור</span>' : ''}${d.includes(b.k) ? '<span class="star" aria-label="סיימתי">★</span>' : ''}</div>
      <div class="meta"><span class="num">פרשה ${n + 1} · ${esc(b.p)}</span><h3>${esc(tpl(b.title))}</h3><p class="tag">${esc(tpl(b.sub))}</p><button class="read" type="button" data-open="${b.k}">${d.includes(b.k) ? 'לקרוא שוב' : 'לקריאה'}</button></div></article>`).join('');
  }
  let r = null;
  const key = () => location.hash.slice(1), find = k => ADV.find(b => b.k === k);
  const close = () => { r && r.destroy(); r = null; rd.hidden = true; rd.innerHTML = ''; lib.hidden = false; document.body.classList.remove('reading'); draw(); if (location.hash) history.replaceState(null, '', location.pathname); };
  const open = (k, d) => {
    const b = find(k); if (!b) return;
    r && r.destroy();
    lib.hidden = true; rd.hidden = false; document.body.classList.add('reading');
    r = Reader2(rd, b, { id: d && d.book === k ? d.id : null, hist: d && d.book === k ? d.hist : null, onClose: close });
    if (key() !== k) location.hash = k;
  };
  shelf.addEventListener('click', e => { const b = e.target.closest('[data-open]'); if (b) open(b.dataset.open); });
  addEventListener('hashchange', () => { if (find(key())) { if (!r || rd.hidden) open(key()); } else if (!rd.hidden) close(); });
  draw();
  const h = window.claude?.hot;
  const boot = d => { if (find(key())) open(key(), d); };
  h?.ready ? h.ready(boot) : boot(h?.data);
}
