// Ilustrações em SVG. Cada função recebe a posição dos pés (x,y) e a escala.
const A = {};
const T = (x, y, s = 1, flip) => `translate(${x} ${y}) scale(${flip ? -s : s} ${s})`;
const G = (t, c) => `<g transform="${t}">${c}</g>`;
const shadow = (rx) => `<ellipse cy="2" rx="${rx}" ry="${rx / 5}" fill="#000" opacity=".15"/>`;

const DEFS = `<defs>
<linearGradient id="gDay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5db7ee"/><stop offset="1" stop-color="#d4efff"/></linearGradient>
<linearGradient id="gStorm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2e3a52"/><stop offset="1" stop-color="#6f7f99"/></linearGradient>
<linearGradient id="gDesert" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffa94d"/><stop offset="1" stop-color="#ffe7a8"/></linearGradient>
<linearGradient id="gCalm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd0f5"/><stop offset="1" stop-color="#ffe3c2"/></linearGradient>
<linearGradient id="gNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1c46"/><stop offset="1" stop-color="#2b3f86"/></linearGradient>
<linearGradient id="gSea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f86c9"/><stop offset="1" stop-color="#174a86"/></linearGradient>
<linearGradient id="gWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7e6c8"/><stop offset="1" stop-color="#eccf9f"/></linearGradient>
<linearGradient id="gWood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6e4426"/><stop offset="1" stop-color="#8a5a32"/></linearGradient>
<radialGradient id="gGlow"><stop offset="0" stop-color="#fff2a8" stop-opacity=".95"/><stop offset="1" stop-color="#ffd84d" stop-opacity="0"/></radialGradient>
<pattern id="pStripe" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#fff"/><rect width="8" height="4" fill="#3d7fd9"/></pattern>
<pattern id="pTent" width="28" height="28" patternUnits="userSpaceOnUse"><rect width="28" height="28" fill="#b94a32"/><rect width="14" height="28" fill="#e3a043"/></pattern>
</defs>`;

// as definições ficam uma vez só, fora de qualquer área oculta, para todos os desenhos
document.body.insertAdjacentHTML('afterbegin', `<svg width="0" height="0" style="position:absolute" aria-hidden="true">${DEFS}</svg>`);
const svg = (c) => `<svg viewBox="0 0 400 260" preserveAspectRatio="xMidYMid slice" role="img" aria-hidden="true">${c}</svg>`;

// ---------- cenário ----------
A.sky = (id) => `<rect width="400" height="260" fill="url(#${id})"/>`;
A.sun = (x, y, r = 26) => `<circle cx="${x}" cy="${y}" r="${r * 1.9}" fill="url(#gGlow)"/><circle cx="${x}" cy="${y}" r="${r}" fill="#ffd93b"/><circle cx="${x - r * .3}" cy="${y - r * .3}" r="${r * .55}" fill="#ffe98a"/>`;
A.cloud = (x, y, s = 1, f = '#fff') => G(T(x, y, s), `<circle cx="-26" cy="0" r="16" fill="${f}"/><circle cx="0" cy="-10" r="22" fill="${f}"/><circle cx="26" cy="-2" r="17" fill="${f}"/><rect x="-42" y="0" width="86" height="14" rx="7" fill="${f}"/>`);
A.rain = (n = 46, h = 230) => { let s = ''; for (let i = 0; i < n; i++) { const x = (i * 37) % 410, y = (i * 53) % h; s += `M${x} ${y} l-5 14 `; } return `<path d="${s}" stroke="#cfe3ff" stroke-width="2" stroke-linecap="round" opacity=".75"/>`; };
A.rainbow = (cx, cy, r, w = 9) => ['#e84a3c', '#f39a2e', '#f7d23c', '#58b34a', '#3a8ee0', '#4b55c4', '#8a4fc1'].map((c, i) => `<circle cx="${cx}" cy="${cy}" r="${r - i * w}" fill="none" stroke="${c}" stroke-width="${w + .5}"/>`).join('');
A.stars = (n = 30, h = 140) => { let s = ''; for (let i = 0; i < n; i++) { const x = (i * 71) % 400, y = (i * 29) % h + 6, r = i % 3 ? 1.3 : 2.2; s += `<circle cx="${x}" cy="${y}" r="${r}" fill="#fff" opacity="${i % 2 ? .7 : 1}"/>`; } return s; };
A.sea = (y = 180, calm) => `<path d="M0 ${y} Q25 ${y - 8} 50 ${y} T100 ${y} T150 ${y} T200 ${y} T250 ${y} T300 ${y} T350 ${y} T400 ${y} V260 H0Z" fill="url(#gSea)"/>` + (calm ? '' : `<path d="M10 ${y + 22} q15 -8 30 0 M120 ${y + 34} q15 -8 30 0 M240 ${y + 18} q15 -8 30 0 M320 ${y + 44} q15 -8 30 0" stroke="#bfe3ff" stroke-width="3" fill="none" stroke-linecap="round"/>`);
A.hill = (y, f, f2) => `<path d="M-10 ${y} Q100 ${y - 40} 210 ${y - 6} T420 ${y - 14} V270 H-10Z" fill="${f}"/>` + (f2 ? `<path d="M-10 ${y + 30} Q140 ${y} 260 ${y + 24} T420 ${y + 18} V270 H-10Z" fill="${f2}"/>` : '');
A.sparkles = (pts) => pts.map(([x, y, r = 6]) => `<path d="M${x} ${y - r} Q${x} ${y} ${x + r} ${y} Q${x} ${y} ${x} ${y + r} Q${x} ${y} ${x - r} ${y} Q${x} ${y} ${x} ${y - r}Z" fill="#ffe27a"/>`).join('');
A.glow = (x, y, r) => `<circle cx="${x}" cy="${y}" r="${r}" fill="url(#gGlow)"/>`;
A.tree = (x, y, s = 1) => G(T(x, y, s), `${shadow(40)}<path d="M-6 0 Q-4 -50 -10 -80 L6 -80 Q4 -40 8 0Z" fill="#6b4423"/><circle cx="-26" cy="-92" r="26" fill="#4e8f3a"/><circle cx="16" cy="-100" r="30" fill="#4e8f3a"/><circle cx="-4" cy="-122" r="26" fill="#5fa046"/><circle cx="-14" cy="-104" r="16" fill="#6fb455" opacity=".8"/>`);
A.palm = (x, y, s = 1) => G(T(x, y, s), `<path d="M-4 0 Q4 -60 -4 -120 L4 -120 Q12 -60 6 0Z" fill="#8a5a32"/>${[[-50, -100], [-40, -136], [40, -136], [52, -100], [0, -150]].map(([a, b]) => `<path d="M0 -120 Q${a / 2} ${b - 14} ${a} ${b}" stroke="#4e8f3a" stroke-width="9" fill="none" stroke-linecap="round"/>`).join('')}`);

// quarto de casa
A.room = (win = 'rain') => {
  const inside = {
    rain: `<rect width="110" height="90" fill="#8ea6c0"/><circle cx="20" cy="22" r="14" fill="#c9d6e4"/><circle cx="42" cy="16" r="16" fill="#c9d6e4"/><path d="M10 40 l-4 10 M30 55 l-4 10 M52 38 l-4 10 M74 60 l-4 10 M90 34 l-4 10 M66 20 l-4 10 M18 70 l-4 10" stroke="#e6eef7" stroke-width="2"/>`,
    rainbow: `<rect width="110" height="90" fill="#8fd0f5"/>${A.rainbow(55, 100, 70, 6)}<circle cx="18" cy="70" r="14" fill="#fff"/><circle cx="96" cy="74" r="12" fill="#fff"/>`,
    night: `<rect width="110" height="90" fill="#1c2b5e"/><circle cx="80" cy="24" r="11" fill="#fff6c8"/><circle cx="20" cy="18" r="1.6" fill="#fff"/><circle cx="44" cy="40" r="1.4" fill="#fff"/><circle cx="30" cy="62" r="1.6" fill="#fff"/>`
  }[win];
  return `<rect width="400" height="205" fill="url(#gWall)"/>
  <rect x="248" y="34" width="116" height="96" fill="#8a5a32" rx="3"/><svg x="251" y="37" width="110" height="90" viewBox="0 0 110 90">${inside}</svg>
  <path d="M306 37 V127 M251 82 H361" stroke="#8a5a32" stroke-width="4"/>
  <rect x="18" y="48" width="78" height="118" fill="#8a5a32" rx="3"/><rect x="24" y="54" width="66" height="106" fill="#5c3a20"/>
  ${[[28, 58, '#d1495b'], [40, 62, '#3a8ee0'], [52, 58, '#f2b630'], [64, 60, '#58b34a'], [76, 64, '#8a4fc1'], [30, 112, '#3a8ee0'], [42, 108, '#f39a2e'], [54, 112, '#d1495b'], [68, 110, '#f2b630']].map(([x, y, c]) => `<rect x="${x}" y="${y}" width="10" height="${y < 100 ? 40 - (y - 58) : 44 - (y - 108)}" fill="${c}"/>`).join('')}
  <rect x="24" y="102" width="66" height="5" fill="#8a5a32"/>
  <rect y="200" width="400" height="60" fill="#c98f5a"/><rect y="198" width="400" height="6" fill="#a8743f"/>
  <ellipse cx="190" cy="232" rx="140" ry="24" fill="#2e5fb3"/><ellipse cx="190" cy="232" rx="118" ry="17" fill="none" stroke="#f2b630" stroke-width="3"/>`;
};

// ---------- personagens ----------
// Chaim: 8 anos, cabelo cacheado, kipá azul, camisa listrada, tsitsit
A.haim = (x, y, s = 1, o = {}) => {
  const sk = '#f3c9a2', sl = '#3d7fd9';
  let L = [-27, -44], R = [27, -44];
  if (o.wave) R = [34, -104];
  if (o.book || o.hay) { L = [-15, -58]; R = [15, -58]; }
  if (o.leaf) R = [30, -82];
  if (o.cheer) { L = [-34, -104]; R = [34, -104]; }
  const arm = (sx, [hx, hy]) => `<path d="M${sx} -68 L${hx} ${hy}" stroke="${sl}" stroke-width="9" stroke-linecap="round"/><circle cx="${hx}" cy="${hy}" r="5.5" fill="${sk}"/>`;
  const hair = `<path d="M-21 -92 Q-24 -117 0 -118 Q24 -117 21 -92 Q18 -104 8 -106 Q2 -101 -6 -105 Q-14 -104 -21 -92Z" fill="#8a5d38"/><path d="M-12 -112 Q0 -118 12 -112" stroke="#a87a4e" stroke-width="2" fill="none"/>`;
  const specs = `<g fill="#ffffff22" stroke="#1f2a4a" stroke-width="2.2"><circle cx="-7.5" cy="-93" r="6.2"/><circle cx="7.5" cy="-93" r="6.2"/></g><path d="M-1.5 -93 H1.5 M-13.7 -94 L-19 -96 M13.7 -94 L19 -96" stroke="#1f2a4a" stroke-width="2"/>`;
  const mouth = o.grumpy ? `<path d="M-6 -79 Q0 -84 6 -79" stroke="#7a3b2a" stroke-width="2.2" fill="none" stroke-linecap="round"/>`
    : o.wow ? `<ellipse cy="-81" rx="4" ry="5" fill="#7a3b2a"/>`
      : `<path d="M-7 -84 Q0 -76 7 -84" stroke="#7a3b2a" stroke-width="2.2" fill="none" stroke-linecap="round"/>`;
  return G(T(x, y, s, o.flip), `${shadow(24)}
  <rect x="-12" y="-42" width="10" height="38" rx="4" fill="#2d3a5a"/><rect x="2" y="-42" width="10" height="38" rx="4" fill="#2d3a5a"/>
  <ellipse cx="-9" cy="-4" rx="9" ry="5" fill="#3b2a20"/><ellipse cx="9" cy="-4" rx="9" ry="5" fill="#3b2a20"/>
  <path d="M-17 -44 L-18 -24 M-14 -44 L-14 -22 M17 -44 L18 -24 M14 -44 L14 -22" stroke="#fff" stroke-width="2" stroke-linecap="round"/>
  <path d="M-20 -42 Q-22 -72 0 -74 Q22 -72 20 -42 Z" fill="url(#pStripe)"/>
  <path d="M8 -73 Q22 -70 20 -42 L10 -42Z" fill="#000" opacity=".1"/>
  ${o.grumpy ? `<rect x="-22" y="-64" width="44" height="12" rx="6" fill="${sl}"/><circle cx="-18" cy="-58" r="5" fill="${sk}"/><circle cx="18" cy="-58" r="5" fill="${sk}"/>` : arm(-17, L) + arm(17, R)}
  <rect x="-5" y="-80" width="10" height="8" fill="${sk}"/>
  <circle cx="-20" cy="-92" r="4.5" fill="${sk}"/><circle cx="20" cy="-92" r="4.5" fill="${sk}"/>
  <circle cy="-94" r="20" fill="${sk}"/>${hair}
  <path d="M-12 -112 Q0 -125 12 -112 Q0 -115 -12 -112Z" fill="#1f5fbf"/><path d="M-11 -113 Q0 -116 11 -113" stroke="#fff" stroke-width="1.5" fill="none"/>
  <circle cx="-7.5" cy="-93" r="2.4" fill="#2a1a10"/><circle cx="7.5" cy="-93" r="2.4" fill="#2a1a10"/>${specs}
  <circle cx="-12" cy="-84" r="4" fill="#f08a7a" opacity=".45"/><circle cx="12" cy="-84" r="4" fill="#f08a7a" opacity=".45"/>${mouth}
  ${o.book ? `${A.glow(0, -66, 46)}<path d="M0 -58 L-24 -63 L-24 -80 L0 -75Z" fill="#fffdf4" stroke="#b08a50"/><path d="M0 -58 L24 -63 L24 -80 L0 -75Z" fill="#fffdf4" stroke="#b08a50"/><path d="M-20 -68 L-5 -65 M-20 -73 L-5 -70 M5 -65 L20 -68 M5 -70 L20 -73" stroke="#6b5a3a" stroke-width="1"/>` : ''}
  ${o.leaf ? `<g transform="translate(34 -88) rotate(-35)"><ellipse rx="5" ry="12" fill="#5a9a3c"/><path d="M0 -11 V11" stroke="#3d7028" stroke-width="1.2"/></g>` : ''}
  ${o.hay ? `<ellipse cx="0" cy="-60" rx="20" ry="9" fill="#e8c35a"/><path d="M-16 -62 L16 -58 M-14 -57 L14 -63 M-18 -60 L18 -60" stroke="#c99b2e" stroke-width="1.5"/>` : ''}
  ${o.flour ? `<circle cx="-10" cy="-86" r="2" fill="#fff"/><circle cx="9" cy="-101" r="2.4" fill="#fff"/><circle cx="-14" cy="-62" r="3" fill="#fff"/><circle cx="12" cy="-52" r="3" fill="#fff"/>` : ''}`);
};

// homem idoso de túnica (Noé, Abraão, visitantes)
A.elder = (x, y, s = 1, o = {}) => {
  const robe = o.robe || '#7b4a2a', cloth = o.cloth || '#efe6d2', sk = o.skin || '#e9b892', beard = o.beard === undefined ? '#f4f1ea' : o.beard;
  let L = [-30, -50], R = [30, -50];
  if (o.out) { L = [-46, -106]; R = [46, -106]; }
  if (o.staff) R = [34, -74];
  if (o.hammer) R = [40, -100];
  if (o.point) R = [36, -126];
  if (o.give) { L = [-8, -64]; R = [40, -72]; }
  const arm = (sx, [hx, hy]) => `<path d="M${sx} -90 L${hx} ${hy}" stroke="${robe}" stroke-width="13" stroke-linecap="round"/><circle cx="${hx}" cy="${hy}" r="6.5" fill="${sk}"/>`;
  return G(T(x, y, s, o.flip), `${o.halo ? A.glow(0, -80, 90) : ''}${shadow(34)}
  ${o.staff ? `<path d="M36 -156 Q39 -80 38 2" stroke="#6b4423" stroke-width="5" fill="none" stroke-linecap="round"/>` : ''}
  <path d="M-24 -96 Q-30 -48 -34 0 L34 0 Q30 -48 24 -96 Q0 -104 -24 -96Z" fill="${robe}"/>
  <path d="M8 -99 Q18 -50 14 0 L34 0 Q30 -48 24 -96Z" fill="#000" opacity=".13"/>
  <path d="M-28 -52 Q0 -45 28 -52" stroke="${o.belt || '#d9a441'}" stroke-width="6" fill="none"/>
  ${arm(-20, L)}${arm(20, R)}
  ${o.hammer ? `<path d="M40 -100 L52 -122" stroke="#6b4423" stroke-width="4"/><rect x="44" y="-132" width="20" height="10" rx="2" fill="#7d8694" transform="rotate(-30 54 -127)"/>` : ''}
  ${o.kippah || o.short ? '' : `<path d="M-21 -116 Q-22 -144 0 -145 Q22 -144 21 -116 L26 -92 L-26 -92Z" fill="${cloth}"/>`}
  <circle cy="-118" r="16" fill="${sk}"/>
  ${o.kippah || o.short ? `<path d="M-17 -118 Q-18 -140 0 -140 Q18 -140 17 -118 Q14 -128 4 -129 Q-6 -126 -14 -128 Q-16 -124 -17 -118Z" fill="${o.hair || '#3a2618'}"/>${o.kippah ? `<path d="M-9 -134 Q0 -142 9 -134Z" fill="#222"/>` : ''}` : `<path d="M-18 -122 Q-16 -142 0 -142 Q16 -142 18 -122 Q0 -131 -18 -122Z" fill="${cloth}"/><path d="M-18 -124 Q0 -132 18 -124" stroke="${o.band || '#6b4423'}" stroke-width="3" fill="none"/>`}
  ${beard ? `<path d="M-15 -118 Q-17 -95 0 -84 Q17 -95 15 -118 Q8 -107 0 -109 Q-8 -107 -15 -118Z" fill="${beard}"/><path d="M-5 -108 Q0 -105 5 -108" stroke="#8a6a5a" stroke-width="1.6" fill="none"/>` : `<path d="M-6 -110 Q0 -104 6 -110" stroke="#7a3b2a" stroke-width="2" fill="none" stroke-linecap="round"/>`}
  <circle cx="-6" cy="-122" r="2.3" fill="#2a1a10"/><circle cx="6" cy="-122" r="2.3" fill="#2a1a10"/>`);
};

// mulher com lenço (Sara, a mãe de Chaim)
A.woman = (x, y, s = 1, o = {}) => {
  const dress = o.dress || '#b04a6a', scarf = o.scarf || '#2f5fa8', sk = o.skin || '#efc19c';
  let L = [-28, -50], R = [28, -50];
  if (o.knead) { L = [-14, -60]; R = [14, -60]; }
  if (o.wave) R = [40, -110];
  const arm = (sx, [hx, hy]) => `<path d="M${sx} -88 L${hx} ${hy}" stroke="${dress}" stroke-width="12" stroke-linecap="round"/><circle cx="${hx}" cy="${hy}" r="6" fill="${sk}"/>`;
  return G(T(x, y, s, o.flip), `${shadow(32)}
  <path d="M-20 -94 Q-28 -46 -34 0 L34 0 Q28 -46 20 -94 Q0 -100 -20 -94Z" fill="${dress}"/>
  <path d="M6 -97 Q16 -50 14 0 L34 0 Q28 -46 20 -94Z" fill="#000" opacity=".12"/>
  ${o.apron ? `<path d="M-16 -70 L16 -70 L20 -10 L-20 -10Z" fill="#fff" opacity=".9"/>` : ''}
  ${arm(-17, L)}${arm(17, R)}
  <circle cy="-114" r="16" fill="${sk}"/>
  <path d="M-19 -114 Q-20 -138 0 -139 Q20 -138 19 -114 Q16 -126 0 -127 Q-16 -126 -19 -114Z" fill="${scarf}"/>
  <path d="M15 -118 Q26 -112 22 -96 L16 -100Z" fill="${scarf}"/>
  <circle cx="-6" cy="-116" r="2.3" fill="#2a1a10"/><circle cx="6" cy="-116" r="2.3" fill="#2a1a10"/>
  <circle cx="-10" cy="-108" r="3.5" fill="#f08a7a" opacity=".45"/><circle cx="10" cy="-108" r="3.5" fill="#f08a7a" opacity=".45"/>
  ${o.laugh ? `<path d="M-6 -106 Q0 -99 6 -106Z" fill="#7a3b2a"/>` : `<path d="M-6 -106 Q0 -100 6 -106" stroke="#7a3b2a" stroke-width="2" fill="none" stroke-linecap="round"/>`}`);
};

// ---------- animais ----------
A.elephant = (x, y, s = 1, o = {}) => G(T(x, y, s, o.flip), `${shadow(50)}
  ${[-32, -12, 12, 30].map(lx => `<rect x="${lx - 7}" y="-36" width="15" height="36" rx="5" fill="#7d8694"/>`).join('')}
  <path d="M-48 -44 Q-62 -40 -58 -24" stroke="#7d8694" stroke-width="4" fill="none"/>
  <ellipse cy="-48" rx="48" ry="32" fill="#949dab"/><path d="M-36 -66 Q0 -86 36 -66 Q0 -76 -36 -66Z" fill="#fff" opacity=".2"/>
  <circle cx="44" cy="-62" r="24" fill="#949dab"/>
  <path d="M60 -56 ${o.up ? 'Q88 -70 80 -106' : 'Q74 -30 70 -6'}" stroke="#949dab" stroke-width="13" fill="none" stroke-linecap="round"/>
  <ellipse cx="32" cy="-60" rx="15" ry="21" fill="#7d8694"/>
  <circle cx="52" cy="-69" r="3.2" fill="#222"/><path d="M57 -48 Q64 -42 70 -48" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>`);

A.giraffe = (x, y, s = 1, o = {}) => G(T(x, y, s, o.flip), `${shadow(30)}
  ${[-22, -10, 10, 22].map(lx => `<rect x="${lx - 3}" y="-64" width="6" height="64" rx="3" fill="#d99b30"/>`).join('')}
  <path d="M-30 -70 Q-40 -62 -38 -48" stroke="#d99b30" stroke-width="3" fill="none"/>
  <ellipse cy="-68" rx="31" ry="16" fill="#f2b84b"/>
  <path d="M14 -76 L30 -152 L44 -148 L30 -70Z" fill="#f2b84b"/>
  <path d="M33 -160 L31 -172 M41 -160 L42 -172" stroke="#b8742a" stroke-width="3" stroke-linecap="round"/><circle cx="31" cy="-173" r="3" fill="#8a5a1f"/><circle cx="42" cy="-173" r="3" fill="#8a5a1f"/>
  <ellipse cx="42" cy="-154" rx="14" ry="9" fill="#f2b84b"/><ellipse cx="54" cy="-151" rx="7" ry="5.5" fill="#e6a63d"/>
  <circle cx="44" cy="-157" r="2.2" fill="#222"/>
  ${[[-14, -72, 6], [2, -62, 5], [14, -74, 4], [-24, -62, 4], [24, -100, 4], [30, -126, 3.5], [21, -84, 3.5], [36, -110, 3]].map(([a, b, r]) => `<circle cx="${a}" cy="${b}" r="${r}" fill="#b8742a"/>`).join('')}`);

A.lion = (x, y, s = 1, o = {}) => G(T(x, y, s, o.flip), `${shadow(34)}
  ${[-24, -12, 14, 26].map(lx => `<rect x="${lx - 4}" y="-30" width="9" height="30" rx="4" fill="#d99a3c"/>`).join('')}
  <path d="M-32 -40 Q-50 -52 -46 -66" stroke="#d99a3c" stroke-width="4" fill="none"/><circle cx="-46" cy="-67" r="5" fill="#b8641f"/>
  <ellipse cy="-40" rx="34" ry="18" fill="#e8ad4f"/>
  ${o.f ? '' : `<circle cx="34" cy="-56" r="23" fill="#b8641f"/>`}
  <circle cx="37" cy="-55" r="14" fill="#f0c063"/><circle cx="${o.f ? 27 : 26}" cy="-66" r="4" fill="#e8ad4f"/>
  <circle cx="33" cy="-58" r="2" fill="#222"/><circle cx="42" cy="-58" r="2" fill="#222"/><path d="M36 -51 L40 -51 L38 -48Z" fill="#6b3a1a"/>`);

A.turtle = (x, y, s = 1, o = {}) => G(T(x, y, s, o.flip), `${shadow(30)}
  <ellipse cx="-20" cy="-2" rx="8" ry="5" fill="#8cbf6a"/><ellipse cx="18" cy="-2" rx="8" ry="5" fill="#8cbf6a"/>
  <circle cx="35" cy="-11" r="9" fill="#8cbf6a"/><circle cx="38" cy="-13" r="1.8" fill="#222"/><path d="M36 -7 Q40 -5 43 -8" stroke="#3d7028" stroke-width="1.4" fill="none"/>
  <path d="M-30 -4 Q-30 -38 0 -38 Q30 -38 30 -4Z" fill="#4f9a52"/>
  <path d="M-12 -4 L-8 -22 L8 -22 L12 -4 M-8 -22 L0 -36 L8 -22 M-22 -14 L-8 -22 M22 -14 L8 -22" stroke="#357a3a" stroke-width="2.4" fill="none"/>
  <path d="M-18 -30 Q0 -40 18 -30" stroke="#fff" stroke-width="2" opacity=".35" fill="none"/>
  <rect x="-33" y="-7" width="66" height="7" rx="3.5" fill="#357a3a"/>`);

A.rabbit = (x, y, s = 1, o = {}) => G(T(x, y, s, o.flip), `${shadow(16)}
  <circle cx="-14" cy="-14" r="5" fill="#fff"/><ellipse cy="-14" rx="15" ry="12" fill="#e6ded4"/>
  <ellipse cx="9" cy="-48" rx="4" ry="13" fill="#e6ded4"/><ellipse cx="18" cy="-46" rx="4" ry="13" fill="#e6ded4" transform="rotate(14 18 -46)"/>
  <circle cx="14" cy="-28" r="10" fill="#e6ded4"/><circle cx="17" cy="-30" r="1.8" fill="#222"/><circle cx="23" cy="-26" r="2" fill="#e88a9a"/>`);

A.bird = (x, y, s = 1, o = {}) => {
  const b = o.color || '#f8f8f6', w = o.wing || '#d8dde3';
  return G(T(x, y, s, o.flip), `<path d="M-14 0 L-28 -6 L-26 6Z" fill="${w}"/><ellipse rx="15" ry="9" fill="${b}"/>
  <path d="M-6 -2 Q-2 -30 14 -34 Q8 -12 6 0Z" fill="${w}"/>
  <circle cx="13" cy="-6" r="7" fill="${b}"/><circle cx="15" cy="-8" r="1.6" fill="#222"/><path d="M19 -7 L27 -5 L19 -3Z" fill="#f39a2e"/>
  ${o.leaf ? `<g transform="translate(30 -4) rotate(20)"><ellipse rx="8" ry="3.5" fill="#5a9a3c"/><path d="M-8 0 H8" stroke="#3d7028" stroke-width="1"/></g>` : ''}`);
};

A.calf = (x, y, s = 1, o = {}) => G(T(x, y, s, o.flip), `${shadow(28)}
  ${[-18, -8, 10, 20].map(lx => `<rect x="${lx - 3}" y="-24" width="7" height="24" rx="3" fill="#a8693c"/>`).join('')}
  <path d="M-26 -30 Q-36 -26 -34 -14" stroke="#a8693c" stroke-width="3" fill="none"/>
  <ellipse cy="-30" rx="27" ry="14" fill="#c98b5a"/><ellipse cx="-8" cy="-32" rx="8" ry="6" fill="#fff" opacity=".85"/>
  <circle cx="28" cy="-38" r="11" fill="#c98b5a"/><ellipse cx="34" cy="-33" rx="7" ry="5" fill="#f0c3a6"/>
  <ellipse cx="20" cy="-46" rx="6" ry="3" fill="#a8693c" transform="rotate(-25 20 -46)"/><circle cx="29" cy="-41" r="1.8" fill="#222"/>`);

// ---------- objetos ----------
A.ark = (x, y, s = 1, o = {}) => G(T(x, y, s, o.flip), `${o.ramp ? `<path d="M64 -40 L176 28 L190 28 L80 -40Z" fill="#a8743f"/>` : ''}
  <path d="M-150 -40 L150 -40 Q140 12 96 22 L-96 22 Q-140 12 -150 -40Z" fill="#8a5a32"/>
  <path d="M-146 -26 L146 -26 M-138 -10 L138 -10 M-122 6 L122 6" stroke="#6e4426" stroke-width="2.4"/>
  <path d="M40 -40 L150 -40 Q140 12 96 22 L60 22Z" fill="#000" opacity=".12"/>
  <path d="M-150 -40 L150 -40" stroke="#c08a52" stroke-width="5"/>
  <rect x="-95" y="-100" width="190" height="60" fill="#a8743f"/>
  <path d="M-62 -100 V-40 M-30 -100 V-40 M2 -100 V-40 M34 -100 V-40 M66 -100 V-40" stroke="#8a5a32" stroke-width="2"/>
  <rect x="30" y="-100" width="65" height="60" fill="#000" opacity=".1"/>
  <path d="M-110 -98 L0 -134 L110 -98Z" fill="#6e4426"/><path d="M0 -134 L110 -98 L40 -98Z" fill="#000" opacity=".15"/>
  <rect x="-16" y="-124" width="32" height="13" rx="2" fill="#3b2410"/>
  <rect x="40" y="-86" width="30" height="46" rx="3" fill="${o.closed ? '#6e4426' : '#3b2410'}"/>${o.closed ? `<path d="M40 -86 h30 v46 h-30Z" fill="none" stroke="#4a2c14" stroke-width="2"/>` : ''}`);

A.tent = (x, y, s = 1) => G(T(x, y, s), `<ellipse cy="4" rx="150" ry="14" fill="#000" opacity=".14"/>
  <rect x="-118" y="-72" width="236" height="72" fill="#5c3a20" opacity=".25"/>
  <ellipse cy="-4" rx="80" ry="10" fill="#c0533a" opacity=".7"/>
  ${[-112, -40, 40, 112].map(px => `<rect x="${px - 3}" y="-76" width="6" height="76" fill="#6b4423"/>`).join('')}
  <path d="M-128 -100 L128 -100 L146 -72 L-146 -72Z" fill="url(#pTent)"/>
  <path d="M-146 -72 L146 -72" stroke="#7a2e1c" stroke-width="4"/>
  ${Array.from({ length: 15 }, (_, i) => `<circle cx="${-140 + i * 20}" cy="-70" r="5" fill="#e3a043"/>`).join('')}
  <path d="M-128 -100 L128 -100" stroke="#fff" stroke-width="3" opacity=".3"/>`);

A.dunes = (y = 190) => `<path d="M-10 ${y} Q80 ${y - 30} 180 ${y - 4} T420 ${y - 10} V270 H-10Z" fill="#f3c97f"/><path d="M-10 ${y + 26} Q120 ${y + 2} 240 ${y + 22} T420 ${y + 16} V270 H-10Z" fill="#e8b264"/>`;
A.bowl = (x, y, s = 1) => G(T(x, y, s), `<rect x="-40" y="-36" width="80" height="36" fill="#8a5a32"/><rect x="-44" y="-40" width="88" height="6" rx="3" fill="#a8743f"/><path d="M-30 -40 Q-30 -62 0 -62 Q30 -62 30 -40Z" fill="#c98f5a"/><ellipse cx="0" cy="-58" rx="22" ry="9" fill="#f6e7c8"/><circle cx="-34" cy="-46" r="6" fill="#fff"/><circle cx="34" cy="-47" r="5" fill="#fff"/>`);
A.feast = (x, y, w) => `<rect x="${x - w / 2}" y="${y}" width="${w}" height="${260 - y}" fill="#f6efe0"/><path d="M${x - w / 2} ${y} H${x + w / 2}" stroke="#c0533a" stroke-width="6"/>
  ${[-0.36, -0.12, 0.12, 0.36].map((k, i) => `<ellipse cx="${x + k * w}" cy="${y + 18}" rx="15" ry="7" fill="${i % 2 ? '#d99b5a' : '#c98f5a'}"/><path d="M${x + k * w - 8} ${y + 16} q8 -6 16 0" stroke="#a8693c" stroke-width="2" fill="none"/>`).join('')}
  ${[-0.24, 0.24].map(k => `<path d="M${x + k * w - 7} ${y + 4} h14 l-2 18 h-10Z" fill="#7d8694"/>`).join('')}`;
A.shabbat = (x, y) => `<rect x="${x - 90}" y="${y}" width="180" height="12" fill="#fff"/><path d="M${x - 90} ${y + 12} h180 l-6 40 h-168Z" fill="#f4f1ea"/>
  ${[-60, -36].map(k => `<rect x="${x + k - 4}" y="${y - 34}" width="8" height="34" fill="#d9a441"/><rect x="${x + k - 3}" y="${y - 52}" width="6" height="18" fill="#fffdf4"/><path d="M${x + k} ${y - 66} q6 8 0 14 q-6 -6 0 -14Z" fill="#ffb020"/>${A.glow(x + k, y - 58, 16)}`).join('')}
  <path d="M${x + 10} ${y} q30 -34 60 0Z" fill="#2f5fa8"/><path d="M${x + 18} ${y - 8} h44" stroke="#f2b630" stroke-width="3"/>`;
A.door = (x, y, open) => `<rect x="${x - 4}" y="${y - 4}" width="98" height="184" fill="#6e4426"/><rect x="${x}" y="${y}" width="90" height="176" fill="${open ? 'url(#gNight)' : '#a8743f'}"/>
  ${open ? `<g opacity=".9">${[[x + 16, y + 20], [x + 60, y + 36], [x + 34, y + 54], [x + 74, y + 14]].map(([a, b]) => `<circle cx="${a}" cy="${b}" r="1.8" fill="#fff"/>`).join('')}</g><path d="M${x} ${y} L${x - 30} ${y + 12} L${x - 30} ${y + 188} L${x} ${y + 176}Z" fill="#a8743f"/>` : ''}`;
