// Leitor para quem ainda não lê: desenho grande, frase curta dita em voz alta, tocar para descobrir.
const NUMS = ['אחת', 'שתיים', 'שלוש', 'ארבע', 'חמש', 'שש', 'שבע', 'שמונה', 'תשע', 'עשר', 'אחת עשרה', 'שתים עשרה'];
let AC = null;
function Toddler(root, B, opt = {}) {
  let i = 0, lit = false, cnt = 0;
  const ico = {
    play: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg>',
    say: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9H4z" fill="currentColor"/><path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" stroke="currentColor" stroke-width="2.2" fill="none" stroke-linecap="round"/></svg>',
    next: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" stroke="currentColor" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    prev: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" stroke="currentColor" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    home: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11l9-7 9 7v9h-6v-6H9v6H3z" fill="currentColor"/></svg>',
    again: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12a7 7 0 1 0 2.1-5" stroke="currentColor" stroke-width="2.8" fill="none" stroke-linecap="round"/><path d="M4 3v5h5" stroke="currentColor" stroke-width="2.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
  };
  root.innerHTML = `${opt.onClose ? `<button class="home" type="button" aria-label="למדף">${ico.home}</button>` : ''}<div class="tb"><div class="tart"></div>
    <div class="tband"><div class="tline" aria-live="polite"></div><div class="dots" aria-hidden="true"></div></div>
    <nav class="tnav"><button class="big tprev" type="button" aria-label="אחורה">${ico.prev}</button><button class="big tsay" type="button" aria-label="להקשיב שוב">${ico.say}</button><button class="big tnext" type="button" aria-label="קדימה">${ico.next}</button></nav></div>`;
  const q = s => root.querySelector(s), art = q('.tart'), line = q('.tline'), dots = q('.dots'), nav = q('.tnav'), prev = q('.tprev'), next = q('.tnext'), sayB = q('.tsay');
  const synth = window.speechSynthesis;
  if (!synth) sayB.hidden = true;

  function speak(t) {
    if (!synth || !t) return;
    try {
      synth.cancel();
      // ה' se lê "Hashem" (também com prefixo: וה' = ve-Hashem)
      t = t.replace(/(^|[^א-ת])([ובלכמש]?)ה['׳]/g, '$1$2השם');
      const u = new SpeechSynthesisUtterance(t); u.lang = 'he-IL'; u.rate = .85; u.pitch = 1.1;
      const v = synth.getVoices().find(v => /^he|^iw/i.test(v.lang)); if (v) u.voice = v;
      synth.speak(u);
    } catch (e) { }
  }
  function blip(n) {
    const ac = AC; if (!ac) return;
    try {
      const o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime, f = 420 + (n % 7) * 70;
      o.type = 'sine'; o.frequency.setValueAtTime(f, t); o.frequency.exponentialRampToValueAtTime(f * 1.6, t + .15);
      g.gain.setValueAtTime(.18, t); g.gain.exponentialRampToValueAtTime(.001, t + .35);
      o.connect(g).connect(ac.destination); o.start(t); o.stop(t + .36);
    } catch (e) { }
  }
  const hash = w => [...w].reduce((a, c) => a + c.charCodeAt(0), 0);
  const P = () => B.pages[i];
  const lines = () => { const p = P(); return p.gate && !lit ? p.pre : p.t || []; };
  const prompt = () => { const p = P(); return p.gate && !lit ? p.pr0 : p.pr; };
  const spoken = () => { const p = P(); return [...lines(), p.gate && !lit ? '' : p.ref, prompt()].filter(Boolean).join(' '); };

  function text() {
    const p = P();
    if (p.cover) { line.innerHTML = `<h1>${B.title}</h1><button class="startb" type="button" aria-label="מתחילים">${ico.play}</button>`; return; }
    line.innerHTML = lines().map(t => `<p>${t}</p>`).join('') + (p.ref && (!p.gate || lit) ? `<p class="ref">${p.ref}</p>` : '') +
      (p.end ? `<button class="startb again" type="button" aria-label="עוד פעם">${ico.again}</button>` : prompt() ? `<p class="pr">${prompt()}</p>` : '');
  }
  function show(talk = true) {
    const p = P(); lit = false; cnt = 0;
    if (p.end && opt.onDone) opt.onDone();
    art.innerHTML = svg(p.art());
    text();
    dots.innerHTML = p.cover ? '' : B.pages.slice(1).map((_, k) => `<i class="${k + 1 === i ? 'on' : ''}"></i>`).join('');
    nav.hidden = !!p.cover;
    prev.disabled = i <= 1; next.disabled = i >= B.pages.length - 1;
    art.classList.remove('turn'); void art.offsetWidth; art.classList.add('turn');
    window.claude?.hot?.snapshot?.(() => ({ i }));
    if (talk) speak(spoken());
  }
  function go(n) { if (n < 1 || n >= B.pages.length) return; i = n; show(); }
  function begin() {
    try { AC = AC || new (window.AudioContext || window.webkitAudioContext)(); AC.resume(); } catch (e) { }
    go(1);
  }

  art.addEventListener('click', e => {
    const g = e.target.closest('.tap'); if (!g) return;
    if (P().cover) return begin();
    if (g.dataset.fx === 'light' && !lit) { lit = true; art.querySelector('svg').classList.add('lit'); text(); blip(3); speak(spoken()); return; }
    g.classList.remove('go'); void g.getBBox(); g.classList.add('go');
    if (g.dataset.fx === 'count') {
      if (g.classList.contains('done')) return;
      g.classList.add('done'); const all = art.querySelectorAll('[data-fx=count]').length;
      blip(cnt * 2); speak(NUMS[cnt++] + (cnt === all ? '! כל הכבוד!' : '')); return;
    }
    blip(hash(g.dataset.w)); speak(g.dataset.w);
  });
  line.addEventListener('click', e => { if (e.target.closest('.again')) return go(1); if (e.target.closest('.startb')) begin(); });
  next.onclick = () => go(i + 1); prev.onclick = () => go(i - 1);
  sayB.onclick = () => speak(spoken());
  document.addEventListener('keydown', e => { if (P().cover) return; if (e.key === 'ArrowLeft') go(i + 1); if (e.key === 'ArrowRight') go(i - 1); });
  let sx = null;
  art.addEventListener('pointerdown', e => sx = e.clientX);
  art.addEventListener('pointerup', e => { if (sx === null || P().cover) return; const d = e.clientX - sx; sx = null; if (d > 60) go(i + 1); else if (d < -60) go(i - 1); });
  if (opt.onClose) root.querySelector('.home').onclick = () => { try { synth && synth.cancel(); } catch (e) { } opt.onClose(); };
  if (opt.direct) { i = 1; show(); } else show(false);
}
