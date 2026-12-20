// Leitor do Haim e da Ma'ayan: história com escolhas, desafio de perguntas, diário e "você sabia?".
// No texto: {H} = nome do herói, {S} = nome do irmão/irmã, {ele|ela} = forma conforme o herói,
// <ele|ela> = forma conforme o irmão/irmã, [[palavra]] = palavra com ajuda de nikud.
const tpl = (s) => s.replace(/\{H\}/g, HERO.name).replace(/\{S\}/g, HERO.sib)
  .replace(/\{([^{}|]*)\|([^{}|]*)\}/g, (m, a, b) => HERO.g ? b : a)
  .replace(/<([^<>|]*)\|([^<>|]*)>/g, (m, a, b) => HERO.sg ? b : a);
const esc = (s) => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const nikud = (s) => s.replace(/\[\[(.+?)\]\]/g, (m, w) => NIK[w] ? `<button class="w" type="button" data-n="${tpl(NIK[w])}">${w}</button>` : w);
const store = { get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } } };

function Reader2(root, B, opt = {}) {
  const P = Object.assign({}, B.pages, {
    quiz: { art: B.quizArt || B.pages.cover.art, quiz: true, next: 'journal' },
    journal: { art: B.pages.cover.art, journal: true, next: 'end' },
    end: { art: B.pages.cover.art, end: true }
  });
  let id = opt.id && P[opt.id] ? opt.id : 'cover', hist = opt.hist || [];
  root.innerHTML = `<div class="book">
    <header><span class="ttl">${esc(tpl(B.title))}</span><span class="cnt"></span>${opt.onClose ? '<button class="ic cls" type="button">למדף</button>' : ''}</header>
    <main class="stage"><div class="art"></div><div class="txt" aria-live="polite"></div></main>
    <nav><button class="prev" type="button">הקודם</button><button class="next" type="button">הבא</button></nav></div>`;
  const q = (s) => root.querySelector(s), art = q('.art'), txt = q('.txt'), cnt = q('.cnt'), prev = q('.prev'), next = q('.next');
  const tip = document.createElement('div'); tip.className = 'tip'; tip.hidden = true; root.appendChild(tip);
  let tw = null;
  const stop = () => { tip.hidden = true; if (tw) tw.classList.remove('on'); tw = null; };
  function nik(b) {
    if (tw === b) return stop();
    stop(); tw = b; b.classList.add('on'); tip.textContent = b.dataset.n; tip.hidden = false;
    const r = b.getBoundingClientRect(), t = tip.getBoundingClientRect();
    tip.style.left = Math.min(Math.max(8, r.left + r.width / 2 - t.width / 2), innerWidth - t.width - 8) + 'px';
    tip.style.top = (r.top - t.height - 10 < 8 ? r.bottom + 10 : r.top - t.height - 10) + 'px';
  }
  const jkey = `${HERO.key}-diary-${B.k}`, qkey = `${HERO.key}-quiz-${B.k}`;
  const para = (t) => `<p>${nikud(esc(tpl(t)).replace(/\[\[(.+?)\]\]/g, '[[$1]]'))}</p>`;

  function quizHtml() {
    const ans = store.get(qkey, {});
    const ok = B.quiz.filter((x, k) => ans[k] === x.ok).length;
    return `<h2>האתגר של {H}</h2>`.replace('{H}', esc(HERO.name)) + B.quiz.map((x, k) => `<div class="qz"><p class="qq">${k + 1}. ${esc(tpl(x.q))}</p><div class="qa">${x.a.map((a, j) => {
      const c = ans[k] === undefined ? '' : j === x.ok ? ' ok' : ans[k] === j ? ' no' : '';
      return `<button class="qb${c}" type="button" data-q="${k}" data-a="${j}" ${ans[k] === x.ok ? 'disabled' : ''}>${esc(tpl(a))}</button>`;
    }).join('')}</div>${ans[k] === undefined ? '' : ans[k] === x.ok ? `<p class="fb ok">נכון! ${esc(tpl(x.why || ''))}</p>` : '<p class="fb no">כמעט! {נסה|נסי} שוב.</p>'.replace(/\{([^{}|]*)\|([^{}|]*)\}/, (m, a, b) => HERO.g ? b : a)}</div>`).join('') +
      `<p class="score">${'<span class="st">★</span>'.repeat(ok)}${'<span class="st off">★</span>'.repeat(B.quiz.length - ok)}</p>`;
  }
  function show() {
    stop();
    const p = P[id];
    art.innerHTML = svg(p.art());
    let h = '';
    if (id === 'cover') h = `<h1>${esc(tpl(B.title))}</h1><p class="sub">פרשת ${esc(B.p)}</p><p class="ded">${esc(tpl(B.sub))}</p><p class="hint">מילה קשה? לוחצים על מילה עם קו מנוקד, והיא מופיעה עם ניקוד.</p><button class="go" type="button" data-to="${p.next}">מתחילים!</button>`;
    else if (p.quiz) h = quizHtml();
    else if (p.journal) h = `<h2>היומן של ${esc(HERO.name)}</h2><p>${esc(tpl(B.journal))}</p><textarea id="diary-${B.k}" rows="6" placeholder="${esc(tpl('{כתוב|כתבי} כאן...'))}"></textarea><p class="hint">נשמר רק בטלפון הזה.</p>`;
    else if (p.end) h = `<div class="end"><h2>${esc(tpl('כל הכבוד, {H}!'))}</h2><h3>הידעת?</h3><p class="bracha">${esc(tpl(B.fact))}</p><h3>לשולחן השבת</h3><ul>${B.table.map(t => `<li>${esc(tpl(t))}</li>`).join('')}</ul><button class="again finish" type="button">${esc(tpl('{סיימתי|סיימתי} את הפרשה!'))}</button></div>`;
    else h = p.t.map(para).join('');
    if (p.choices) h += `<p class="ask">${esc(tpl(p.ask || 'מה {H} {בוחר|בוחרת}?'))}</p><div class="choices">${p.choices.map(c => `<button class="choice" type="button" data-to="${c.to}">${esc(tpl(c.t))}</button>`).join('')}</div>`;
    txt.innerHTML = h; txt.scrollTop = 0;
    if (p.journal) { const ta = txt.querySelector('textarea'); ta.value = store.get(jkey, ''); ta.addEventListener('input', () => store.set(jkey, ta.value)); }
    cnt.textContent = p.n ? `עמוד ${p.n} מתוך ${B.total}` : p.quiz ? 'אתגר' : p.journal ? 'יומן' : '';
    prev.hidden = !hist.length;
    next.hidden = !p.next || id === 'cover';
    q('.stage').classList.remove('turn'); void art.offsetWidth; q('.stage').classList.add('turn');
    window.claude?.hot?.snapshot?.(() => ({ book: B.k, id, hist }));
  }
  function go(to) { if (!P[to]) return; hist.push(id); id = to; show(); }
  function back() { if (!hist.length) return; id = hist.pop(); show(); }
  txt.addEventListener('scroll', stop);
  txt.addEventListener('click', e => {
    const w = e.target.closest('.w'); if (w) return nik(w);
    const qb = e.target.closest('.qb');
    if (qb) { const a = store.get(qkey, {}); a[qb.dataset.q] = +qb.dataset.a; store.set(qkey, a); const y = txt.scrollTop; txt.innerHTML = quizHtml(); txt.scrollTop = y; return; }
    if (e.target.closest('.finish')) { const d = store.get(`${HERO.key}-done`, []); if (!d.includes(B.k)) { d.push(B.k); store.set(`${HERO.key}-done`, d); } return opt.onClose ? opt.onClose() : (hist = [], id = 'cover', show()); }
    const b = e.target.closest('[data-to]'); if (b) go(b.dataset.to);
  });
  document.addEventListener('pointerdown', e => { if (tw && !e.target.closest('.w,.tip')) stop(); });
  next.onclick = () => { const p = P[id]; if (p.next) go(p.next); }; prev.onclick = back;
  if (opt.onClose) q('.cls').onclick = () => { stop(); opt.onClose(); };
  const onKey = e => {
    if (!root.isConnected || root.closest('[hidden]')) return;
    if (e.target.closest && e.target.closest('button,textarea')) return;
    if (e.key === 'Escape') return stop();
    if (e.key === 'ArrowLeft') next.onclick(); if (e.key === 'ArrowRight') back();
  };
  document.addEventListener('keydown', onKey);
  let sx = null;
  art.addEventListener('pointerdown', e => sx = e.clientX);
  art.addEventListener('pointerup', e => { if (sx === null) return; const d = e.clientX - sx; sx = null; if (d > 50) next.onclick(); else if (d < -50) back(); });
  show();
  return { stop, destroy: () => document.removeEventListener('keydown', onKey), focus: () => root.querySelector('button:not([hidden])')?.focus() };
}
