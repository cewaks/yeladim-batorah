// Leitor de livro: uma página por vez, com escolhas e navegação (sem áudio, para a criança ler sozinha).
function Reader(root, B, opt = {}) {
  let id = opt.id && B.pages[opt.id] ? opt.id : 'cover', hist = opt.hist || [];
  root.innerHTML = `<div class="book">
    <header><span class="ttl">${B.title}</span><span class="cnt"></span>
      ${opt.onClose ? '<button class="ic cls" type="button">לספרייה</button>' : ''}</header>
    <main class="stage"><div class="art"></div><div class="txt" aria-live="polite"></div></main>
    <nav><button class="prev" type="button">הקודם</button><button class="next" type="button">הבא</button></nav></div>`;
  const q = (s) => root.querySelector(s), art = q('.art'), txt = q('.txt'), cnt = q('.cnt'), prev = q('.prev'), next = q('.next');
  const tip = document.createElement('div'); tip.className = 'tip'; tip.hidden = true; tip.setAttribute('role', 'status'); root.appendChild(tip);
  let tw = null;
  const stop = () => { tip.hidden = true; if (tw) tw.classList.remove('on'); tw = null; };
  function nik(b) {
    if (tw === b) return stop();
    stop(); tw = b; b.classList.add('on');
    tip.textContent = b.dataset.n; tip.hidden = false;
    const r = b.getBoundingClientRect(), t = tip.getBoundingClientRect();
    const x = Math.min(Math.max(8, r.left + r.width / 2 - t.width / 2), innerWidth - t.width - 8);
    const y = r.top - t.height - 10 < 8 ? r.bottom + 10 : r.top - t.height - 10;
    tip.style.left = x + 'px'; tip.style.top = y + 'px';
  }
  document.addEventListener('pointerdown', e => { if (tw && !e.target.closest('.w,.tip')) stop(); });

  function show() {
    stop();
    const p = B.pages[id];
    art.innerHTML = svg(p.art());
    let h = '';
    if (id === 'cover') h = `<h1>${B.title}</h1><p class="sub">${B.sub}</p><p class="ded">${B.ded}</p><p class="hint">מילה קשה? לוחצים על מילה עם קו מנוקד, והיא מופיעה עם ניקוד.</p><button class="go" type="button" data-to="${p.next}">מתחילים!</button>`;
    else if (p.end) h = p.end;
    else h = p.text.map(t => `<p>${t.replace(/\{\{(.+?)\}\}/g, (m, w) => NIK[w] ? `<button class="w" type="button" data-n="${NIK[w]}">${w}</button>` : w)}</p>`).join('');
    if (p.choices) h += `<p class="ask">מה חיים בוחר?</p><div class="choices">${p.choices.map(c => `<button class="choice" type="button" data-to="${c.to}">${c.t}</button>`).join('')}</div>`;
    txt.innerHTML = h; txt.scrollTop = 0;
    cnt.textContent = p.n ? `עמוד ${p.n} מתוך ${B.total}` : '';
    prev.hidden = !hist.length;
    next.hidden = !p.next || id === 'cover';
    root.querySelector('.stage').classList.remove('turn'); void art.offsetWidth; root.querySelector('.stage').classList.add('turn');
    window.claude?.hot?.snapshot?.(() => ({ id, hist }));
    opt.onPage && opt.onPage(id);
  }
  function go(to) { if (!B.pages[to]) return; hist.push(id); id = to; show(); }
  function back() { if (!hist.length) return; id = hist.pop(); show(); }
  function fwd() { const p = B.pages[id]; if (p.next) go(p.next); }

  txt.addEventListener('scroll', stop);
  txt.addEventListener('click', e => {
    const w = e.target.closest('.w'); if (w) return nik(w);
    const b = e.target.closest('[data-to]'); if (b) go(b.dataset.to);
    if (e.target.closest('.again')) { hist = []; id = 'cover'; show(); }
  });
  next.onclick = fwd; prev.onclick = back;
  if (opt.onClose) q('.cls').onclick = () => { stop(); opt.onClose(); };
  document.addEventListener('keydown', e => {
    if (root.closest('[hidden]')) return;
    if (e.key === 'Escape') return stop();
    if (e.target.closest && e.target.closest('button') && (e.key === 'Enter' || e.key === ' ')) return;
    if (e.key === 'ArrowLeft') fwd(); if (e.key === 'ArrowRight') back();
  });
  // deslizar: em hebraico, arrastar para a direita avança
  let sx = null;
  art.addEventListener('pointerdown', e => sx = e.clientX);
  art.addEventListener('pointerup', e => { if (sx === null) return; const d = e.clientX - sx; sx = null; if (d > 50) fwd(); else if (d < -50) back(); });
  show();
  return { stop, focus: () => root.querySelector('button:not([hidden])')?.focus() };
}
