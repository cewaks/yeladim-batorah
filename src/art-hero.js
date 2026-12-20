// Ma'ayan: 10 anos, cabelo castanho comprido num rabo de cavalo, tiara, saia.
A.mayan = (x, y, s = 1, o = {}) => {
  const sk = '#f3c9a2', top = '#2fa39a', skirt = '#3b4a8a', hair = '#5a3420';
  let L = [-26, -46], R = [26, -46];
  if (o.wave) R = [34, -106];
  if (o.book || o.hay) { L = [-15, -60]; R = [15, -60]; }
  if (o.leaf) R = [30, -84];
  if (o.cheer) { L = [-34, -106]; R = [34, -106]; }
  const arm = (sx, [hx, hy]) => `<path d="M${sx} -70 L${hx} ${hy}" stroke="${top}" stroke-width="8" stroke-linecap="round"/><circle cx="${hx}" cy="${hy}" r="5" fill="${sk}"/>`;
  const mouth = o.grumpy ? `<path d="M-6 -82 Q0 -87 6 -82" stroke="#7a3b2a" stroke-width="2.2" fill="none" stroke-linecap="round"/>`
    : o.wow ? `<ellipse cy="-83" rx="3.5" ry="4.5" fill="#7a3b2a"/>` : `<path d="M-7 -86 Q0 -78 7 -86" stroke="#7a3b2a" stroke-width="2.2" fill="none" stroke-linecap="round"/>`;
  return G(T(x, y, s, o.flip), `${shadow(22)}
  <path d="M10 -112 Q34 -104 28 -66 Q24 -76 18 -80Z" fill="${hair}"/>
  <rect x="-10" y="-36" width="8" height="32" rx="3" fill="#2d2a3a"/><rect x="2" y="-36" width="8" height="32" rx="3" fill="#2d2a3a"/>
  <ellipse cx="-8" cy="-4" rx="8" ry="4.5" fill="#7a2a3a"/><ellipse cx="8" cy="-4" rx="8" ry="4.5" fill="#7a2a3a"/>
  <path d="M-14 -52 L14 -52 L24 -22 Q0 -16 -24 -22Z" fill="${skirt}"/>
  <path d="M-17 -50 Q-19 -74 0 -76 Q19 -74 17 -50Z" fill="${top}"/><path d="M6 -75 Q19 -72 17 -50 L8 -50Z" fill="#000" opacity=".1"/>
  ${o.grumpy ? `<rect x="-20" y="-66" width="40" height="11" rx="5" fill="${top}"/><circle cx="-17" cy="-60" r="4.5" fill="${sk}"/><circle cx="17" cy="-60" r="4.5" fill="${sk}"/>` : arm(-14, L) + arm(14, R)}
  <rect x="-4.5" y="-82" width="9" height="8" fill="${sk}"/>
  <path d="M-20 -98 Q-24 -70 -16 -66 L-10 -80Z M20 -98 Q24 -70 16 -66 L10 -80Z" fill="${hair}"/>
  <circle cy="-96" r="19" fill="${sk}"/>
  <path d="M-20 -96 Q-22 -118 0 -118 Q22 -118 20 -96 Q14 -108 2 -108 Q-10 -104 -20 -96Z" fill="${hair}"/>
  <path d="M-17 -106 Q0 -118 17 -106" stroke="#e84a6a" stroke-width="3.5" fill="none"/>
  <circle cx="-7" cy="-95" r="2.5" fill="#2a1a10"/><circle cx="7" cy="-95" r="2.5" fill="#2a1a10"/>
  <circle cx="-12" cy="-87" r="3.8" fill="#f08a7a" opacity=".45"/><circle cx="12" cy="-87" r="3.8" fill="#f08a7a" opacity=".45"/>${mouth}
  ${o.book ? `${A.glow(0, -68, 46)}<path d="M0 -60 L-24 -65 L-24 -82 L0 -77Z" fill="#fffdf4" stroke="#b08a50"/><path d="M0 -60 L24 -65 L24 -82 L0 -77Z" fill="#fffdf4" stroke="#b08a50"/><path d="M-20 -70 L-5 -67 M-20 -75 L-5 -72 M5 -67 L20 -70 M5 -72 L20 -75" stroke="#6b5a3a" stroke-width="1"/>` : ''}
  ${o.leaf ? `<g transform="translate(34 -90) rotate(-35)"><ellipse rx="5" ry="12" fill="#5a9a3c"/><path d="M0 -11 V11" stroke="#3d7028" stroke-width="1.2"/></g>` : ''}
  ${o.hay ? `<ellipse cx="0" cy="-62" rx="20" ry="9" fill="#e8c35a"/>` : ''}`);
};
// O herói do livro: Haim ou Ma'ayan, conforme a página.
A.hero = (x, y, s, o) => (HERO.g ? A.mayan : A.haim)(x, y, s, o);
A.sib = (x, y, s, o) => (HERO.g ? A.haim : A.mayan)(x, y, s, o);
