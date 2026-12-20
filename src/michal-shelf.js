// Prateleira da Michal: uma capa grande por parashá. Tocar na capa abre o livro.
{
  const shelf = document.getElementById('shelf'), rd = document.getElementById('reader'), lib = document.getElementById('lib');
  const KEY = 'michal-done';
  const done = () => { try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) { return []; } };
  const mark = k => { try { const d = done(); if (!d.includes(k)) { d.push(k); localStorage.setItem(KEY, JSON.stringify(d)); } } catch (e) { } };
  const star = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2l3 7h7l-5.5 4.5 2 7.5L12 17l-6.5 4 2-7.5L2 9h7z" fill="#ffd23f"/></svg>';
  function draw() {
    const d = done();
    shelf.innerHTML = MICHAL_BOOKS.map(b => `<button class="mcov" type="button" data-k="${b.k}" aria-label="${b.B.title}">${svg(b.B.pages[0].art())}<span>${b.p}${d.includes(b.k) ? star : ''}</span></button>`).join('');
  }
  const key = () => location.hash.slice(1);
  const find = k => MICHAL_BOOKS.find(b => b.k === k);
  function close() { try { speechSynthesis.cancel(); } catch (e) { } rd.hidden = true; lib.hidden = false; rd.innerHTML = ''; draw(); if (location.hash) history.replaceState(null, '', location.pathname); }
  function open(k) {
    const b = find(k); if (!b) return;
    lib.hidden = true; rd.hidden = false;
    Toddler(rd, b.B, { onClose: close, onDone: () => mark(k) });
    if (key() !== k) location.hash = k;
  }
  shelf.addEventListener('click', e => { const c = e.target.closest('[data-k]'); if (c) open(c.dataset.k); });
  addEventListener('hashchange', () => { if (find(key())) open(key()); else if (!rd.hidden) close(); });
  draw();
  if (find(key())) open(key());
}
