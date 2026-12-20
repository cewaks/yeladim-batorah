// Desenhos extras para os livros da Michal (3 anos).
// Michal: menina pequena, cabeça grande, marias-chiquinhas castanhas com laços amarelos, vestido rosa.
A.girl = (x, y, s = 1, o = {}) => {
  const sk = '#f6cfae', dr = o.dress || '#ff5d8f';
  let L = [-24, -36], R = [24, -36];
  if (o.wave) R = [30, -82];
  if (o.cheer) { L = [-30, -84]; R = [30, -84]; }
  if (o.point) R = [34, -70];
  const arm = (sx, [hx, hy]) => `<path d="M${sx} -52 L${hx} ${hy}" stroke="${dr}" stroke-width="8" stroke-linecap="round"/><circle cx="${hx}" cy="${hy}" r="5" fill="${sk}"/>`;
  return G(T(x, y, s, o.flip), `${shadow(20)}
  <rect x="-9" y="-26" width="7" height="24" rx="3" fill="${sk}"/><rect x="2" y="-26" width="7" height="24" rx="3" fill="${sk}"/>
  <ellipse cx="-6" cy="-3" rx="7" ry="4.5" fill="#e23b4e"/><ellipse cx="6" cy="-3" rx="7" ry="4.5" fill="#e23b4e"/>
  <path d="M-12 -58 Q0 -62 12 -58 L24 -22 Q0 -16 -24 -22Z" fill="${dr}"/>
  <path d="M4 -61 Q12 -60 12 -58 L24 -22 Q16 -19 10 -19Z" fill="#000" opacity=".1"/>
  ${[[-10, -40], [6, -34], [-2, -50], [14, -44], [-14, -28], [2, -26]].map(([a, b]) => `<circle cx="${a}" cy="${b}" r="2" fill="#fff" opacity=".8"/>`).join('')}
  ${arm(-11, L)}${arm(11, R)}
  <circle cx="-25" cy="-82" r="9" fill="#5a3420"/><circle cx="25" cy="-82" r="9" fill="#5a3420"/>
  <path d="M-30 -94 l-8 -5 v10Z M-30 -94 l8 -5 v10Z" fill="#ffd23f" transform="translate(4 0)"/><path d="M30 -94 l-8 -5 v10Z M30 -94 l8 -5 v10Z" fill="#ffd23f" transform="translate(-4 0)"/>
  <circle cy="-78" r="21" fill="${sk}"/>
  <path d="M-21 -80 Q-22 -102 0 -102 Q22 -102 21 -80 Q16 -92 6 -92 Q-2 -86 -12 -90 Q-18 -88 -21 -80Z" fill="#5a3420"/>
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
