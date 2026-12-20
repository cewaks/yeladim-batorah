// Desenhos extras para os livros da Michal (3 anos).
// Michal: menina pequena, cabeça grande, marias-chiquinhas castanhas com laços amarelos, vestido rosa.
A.girl = (x, y, s = 1, o = {}) => {
  const sk = '#f6d3b6', dr = '#fffdf6', ln = '#e3d6c2', hair = '#a8784a';
  let L = [-24, -36], R = [24, -36];
  if (o.wave) R = [30, -82];
  if (o.cheer) { L = [-30, -84]; R = [30, -84]; }
  if (o.point) R = [34, -70];
  if (o.hips) { L = [-20, -44]; R = [20, -44]; }
  const arm = (sx, [hx, hy]) => `<path d="M${sx} -52 L${hx} ${hy}" stroke="${ln}" stroke-width="9.5" stroke-linecap="round"/><path d="M${sx} -52 L${hx} ${hy}" stroke="#fff" stroke-width="7" stroke-linecap="round"/><circle cx="${hx}" cy="${hy}" r="5" fill="${sk}"/>`;
  const braid = (sx) => [0, 1, 2, 3].map(k => `<ellipse cx="${sx * (22 + k * 1.2)}" cy="${-84 + k * 7}" rx="4.6" ry="4.2" fill="${hair}" stroke="#8a5d38" stroke-width=".8"/>`).join('') + `<circle cx="${sx * 22}" cy="-88" r="3" fill="#ff7aa8"/><path d="M${sx * 26} -58 l${sx * 2} 7" stroke="${hair}" stroke-width="3" stroke-linecap="round"/>`;
  return G(T(x, y, s, o.flip), `${shadow(20)}
  <rect x="-9" y="-26" width="7" height="24" rx="3" fill="#fbf7f2" stroke="${ln}" stroke-width=".8"/><rect x="2" y="-26" width="7" height="24" rx="3" fill="#fbf7f2" stroke="${ln}" stroke-width=".8"/>
  <ellipse cx="-6" cy="-3" rx="7" ry="4.5" fill="#d4b06a"/><ellipse cx="6" cy="-3" rx="7" ry="4.5" fill="#d4b06a"/><circle cx="-7" cy="-4" r="1" fill="#fff"/><circle cx="5" cy="-4" r="1" fill="#fff"/>
  <path d="M-12 -42 Q0 -46 12 -42 L28 -18 Q0 -10 -28 -18Z" fill="${dr}" stroke="${ln}" stroke-width="1.2"/>
  <path d="M-8 -40 L-16 -16 M0 -42 L0 -13 M8 -40 L16 -16" stroke="${ln}" stroke-width=".8" opacity=".8"/>
  <path d="M-12 -58 Q0 -62 12 -58 L13 -42 Q0 -38 -13 -42Z" fill="#fff" stroke="${ln}" stroke-width="1.2"/>
  ${[[-6, -52], [-1, -48], [5, -53], [7, -46], [-7, -45], [1, -55]].map(([a, b]) => `<circle cx="${a}" cy="${b}" r="1.3" fill="#e8c9d6"/>`).join('')}
  <path d="M-6 -50 q2 2 4 0 M2 -50 q2 2 4 0" stroke="#5a5a7a" stroke-width=".9" fill="none"/>
  ${arm(-11, L)}${arm(11, R)}
  ${braid(-1)}${braid(1)}
  <circle cy="-78" r="21" fill="${sk}"/>
  <path d="M-21 -80 Q-22 -102 0 -102 Q22 -102 21 -80 Q18 -92 2 -94 L0 -100 L-2 -94 Q-18 -92 -21 -80Z" fill="${hair}"/>
  <circle cx="-7" cy="-77" r="3" fill="#2a1a10"/><circle cx="7" cy="-77" r="3" fill="#2a1a10"/><circle cx="-6" cy="-78" r="1" fill="#fff"/><circle cx="8" cy="-78" r="1" fill="#fff"/>
  <circle cx="-13" cy="-69" r="4.5" fill="#ff8a9a" opacity=".5"/><circle cx="13" cy="-69" r="4.5" fill="#ff8a9a" opacity=".5"/>
  ${o.wow ? `<ellipse cy="-66" rx="3.5" ry="4.5" fill="#8a3b2a"/>` : `<path d="M-6 -68 Q0 -61 6 -68" stroke="#8a3b2a" stroke-width="2.2" fill="none" stroke-linecap="round"/>`}`);
};

A.flower = (x, y, s = 1, c = '#ff5d8f') => G(T(x, y, s), `<path d="M0 0 Q-2 -18 0 -34" stroke="#3d8a3a" stroke-width="4" fill="none"/><ellipse cx="-8" cy="-14" rx="7" ry="3.5" fill="#4e9a45" transform="rotate(-30 -8 -14)"/>
  ${[0, 72, 144, 216, 288].map(a => `<ellipse cx="0" cy="-45" rx="6" ry="10" fill="${c}" transform="rotate(${a} 0 -36)"/>`).join('')}<circle cy="-36" r="6" fill="#ffd23f"/>`);
A.fish = (x, y, s = 1, c = '#ff9f1c', flip) => G(T(x, y, s, flip), `<path d="M-18 0 L-32 -12 L-32 12Z" fill="${c}"/><ellipse rx="22" ry="13" fill="${c}"/><path d="M-4 -12 Q4 -22 10 -12" fill="${c}"/>
  <path d="M-6 -10 Q0 0 -6 10" stroke="#fff" stroke-width="2" fill="none" opacity=".6"/><circle cx="11" cy="-3" r="3.5" fill="#fff"/><circle cx="12" cy="-3" r="2" fill="#222"/>`);
A.moon = (x, y, r = 22) => `<circle cx="${x}" cy="${y}" r="${r * 1.8}" fill="url(#gGlow)" opacity=".6"/><circle cx="${x}" cy="${y}" r="${r}" fill="#fff6c8"/><circle cx="${x + r * .45}" cy="${y - r * .3}" r="${r * .85}" fill="#1c2b5e"/>`;
A.star = (x, y, r = 10) => `<path d="M${x} ${y - r} L${x + r * .3} ${y - r * .3} L${x + r} ${y - r * .2} L${x + r * .45} ${y + r * .25} L${x + r * .6} ${y + r} L${x} ${y + r * .55} L${x - r * .6} ${y + r} L${x - r * .45} ${y + r * .25} L${x - r} ${y - r * .2} L${x - r * .3} ${y - r * .3}Z" fill="#ffd23f"/>`;
A.orb = (x, y, r = 30) => `<circle cx="${x}" cy="${y}" r="${r * 2.6}" fill="url(#gGlow)"/><circle cx="${x}" cy="${y}" r="${r}" fill="#fff4b0"/><circle cx="${x - r * .3}" cy="${y - r * .3}" r="${r * .45}" fill="#fff"/>`;
A.candles = (x, y, s = 1) => G(T(x, y, s), `${[-16, 16].map(k => `<rect x="${k - 5}" y="-46" width="10" height="46" fill="#d9a441"/><rect x="${k - 9}" y="-6" width="18" height="6" rx="2" fill="#b8862e"/><rect x="${k - 4}" y="-70" width="8" height="24" fill="#fffdf4"/><circle cx="${k}" cy="-82" r="16" fill="url(#gGlow)"/><path d="M${k} -90 q7 9 0 16 q-7 -7 0 -16Z" fill="#ffb020"/>`).join('')}`);
A.challah = (x, y, s = 1) => G(T(x, y, s), `<ellipse cy="0" rx="52" ry="8" fill="#000" opacity=".1"/><path d="M-46 -4 Q-50 -30 -26 -30 Q-14 -40 0 -32 Q14 -40 26 -30 Q50 -30 46 -4Z" fill="#d9903e"/>
  <path d="M-30 -10 Q-22 -26 -12 -12 M-8 -12 Q0 -28 8 -12 M12 -12 Q22 -26 30 -10" stroke="#b86f26" stroke-width="3" fill="none"/><path d="M-36 -24 Q0 -36 36 -24" stroke="#f2c07a" stroke-width="3" fill="none" opacity=".7"/>`);

A.bella = (x, y, s = 1, o = {}) => G(T(x, y, s, o.flip), `${shadow(34)}
  ${[-22, -12, 14, 24].map(lx => `<rect x="${lx - 4}" y="-30" width="9" height="30" rx="4" fill="#ecd3a6"/>`).join('')}
  <path d="M-30 -38 Q-46 -46 ${o.wag ? '-44 -66' : '-48 -54'}" stroke="#ecd3a6" stroke-width="7" fill="none" stroke-linecap="round"/>
  <ellipse cy="-36" rx="32" ry="16" fill="#f5e2bd"/><path d="M-26 -46 Q0 -56 26 -46" stroke="#fff" stroke-width="4" opacity=".35" fill="none"/>
  <path d="M18 -44 L26 -62 L40 -58 L34 -38Z" fill="#f5e2bd"/>
  <circle cx="36" cy="-62" r="14" fill="#f5e2bd"/><ellipse cx="49" cy="-56" rx="11" ry="7.5" fill="#f9ecd2"/><ellipse cx="58" cy="-58" rx="4" ry="3.2" fill="#3a2a22"/>
  <path d="M42 -50 Q48 -47 54 -51" stroke="#8a6a4a" stroke-width="1.5" fill="none"/>${o.tongue === false ? '' : `<path d="M46 -50 q2 9 7 6 q2 -3 0 -7" fill="#ff7a9a"/>`}
  <path d="M30 -72 Q20 -70 22 -52 Q28 -54 32 -62Z" fill="#d9a05b"/>
  <circle cx="42" cy="-66" r="2.3" fill="#2a1a10"/>
  <path d="M22 -50 Q30 -42 38 -48" stroke="#c2185b" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="31" cy="-44" r="2.4" fill="#c0c4cc"/>`);
