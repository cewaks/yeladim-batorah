// Ma'ayan: 10 anos, cabelo comprido castanho-claro solto, óculos transparentes cor de pêssego, blusa branca com florzinhas.
A.mayan = (x, y, s = 1, o = {}) => {
  const sk = '#f3c9a2', top = '#fbf7ef', skirt = '#3b4a6a', hair = '#a5763f';
  let L = [-26, -46], R = [26, -46];
  if (o.wave) R = [34, -106];
  if (o.book || o.hay) { L = [-15, -60]; R = [15, -60]; }
  if (o.leaf) R = [30, -84];
  if (o.cheer) { L = [-34, -106]; R = [34, -106]; }
  const arm = (sx, [hx, hy]) => `<path d="M${sx} -70 L${hx} ${hy}" stroke="#e3d6c2" stroke-width="10" stroke-linecap="round"/><path d="M${sx} -70 L${hx} ${hy}" stroke="${top}" stroke-width="7.5" stroke-linecap="round"/><circle cx="${hx}" cy="${hy}" r="5" fill="${sk}"/>`;
  const mouth = o.grumpy ? `<path d="M-6 -82 Q0 -87 6 -82" stroke="#7a3b2a" stroke-width="2.2" fill="none" stroke-linecap="round"/>`
    : o.wow ? `<ellipse cy="-83" rx="3.5" ry="4.5" fill="#7a3b2a"/>` : `<path d="M-7 -86 Q0 -78 7 -86" stroke="#7a3b2a" stroke-width="2.2" fill="none" stroke-linecap="round"/>`;
  return G(T(x, y, s, o.flip), `${shadow(22)}
  <path d="M-22 -100 Q-30 -60 -22 -44 L-12 -60 L-12 -84Z M22 -100 Q32 -60 24 -40 L12 -58 L12 -84Z" fill="${hair}"/>
  <rect x="-10" y="-36" width="8" height="32" rx="3" fill="#2d2a3a"/><rect x="2" y="-36" width="8" height="32" rx="3" fill="#2d2a3a"/>
  <ellipse cx="-8" cy="-4" rx="8" ry="4.5" fill="#7a2a3a"/><ellipse cx="8" cy="-4" rx="8" ry="4.5" fill="#7a2a3a"/>
  <path d="M-14 -52 L14 -52 L24 -22 Q0 -16 -24 -22Z" fill="${skirt}"/>
  <path d="M-17 -50 Q-19 -74 0 -76 Q19 -74 17 -50Z" fill="${top}" stroke="#e3d6c2" stroke-width="1.2"/>${[[-8, -66], [4, -70], [9, -58], [-3, -56], [-11, -57], [2, -63]].map(([a, b]) => `<path d="M${a} ${b} l2 -3 M${a} ${b} l-2 -2" stroke="#a88a7a" stroke-width="1"/>`).join('')}<path d="M-8 -75 q2 2 4 0 q2 2 4 0 q2 2 4 0 q2 2 4 0" stroke="#e3d6c2" stroke-width="1" fill="none"/><path d="M6 -75 Q19 -72 17 -50 L8 -50Z" fill="#000" opacity=".1"/>
  ${o.grumpy ? `<rect x="-20" y="-66" width="40" height="11" rx="5" fill="${top}"/><circle cx="-17" cy="-60" r="4.5" fill="${sk}"/><circle cx="17" cy="-60" r="4.5" fill="${sk}"/>` : arm(-14, L) + arm(14, R)}
  <rect x="-4.5" y="-82" width="9" height="8" fill="${sk}"/>
  <circle cy="-96" r="19" fill="${sk}"/>
  <path d="M-21 -94 Q-23 -118 0 -118 Q23 -118 21 -94 Q16 -108 3 -110 L0 -116 L-3 -110 Q-16 -108 -21 -94Z" fill="${hair}"/>
  <path d="M18 -98 Q26 -80 20 -62 L14 -66 Q18 -82 14 -94Z" fill="${hair}"/>
  <circle cx="-7" cy="-95" r="2.5" fill="#2a1a10"/><circle cx="7" cy="-95" r="2.5" fill="#2a1a10"/><g fill="#ffffff30" stroke="#e8b48a" stroke-width="2"><circle cx="-7.5" cy="-95" r="6.4"/><circle cx="7.5" cy="-95" r="6.4"/></g><path d="M-1.2 -95 H1.2 M-13.9 -96 L-19 -98 M13.9 -96 L19 -98" stroke="#e8b48a" stroke-width="1.8"/>
  <circle cx="-12" cy="-87" r="3.8" fill="#f08a7a" opacity=".45"/><circle cx="12" cy="-87" r="3.8" fill="#f08a7a" opacity=".45"/>${mouth}
  ${o.book ? `${A.glow(0, -68, 46)}<path d="M0 -60 L-24 -65 L-24 -82 L0 -77Z" fill="#fffdf4" stroke="#b08a50"/><path d="M0 -60 L24 -65 L24 -82 L0 -77Z" fill="#fffdf4" stroke="#b08a50"/><path d="M-20 -70 L-5 -67 M-20 -75 L-5 -72 M5 -67 L20 -70 M5 -72 L20 -75" stroke="#6b5a3a" stroke-width="1"/>` : ''}
  ${o.leaf ? `<g transform="translate(34 -90) rotate(-35)"><ellipse rx="5" ry="12" fill="#5a9a3c"/><path d="M0 -11 V11" stroke="#3d7028" stroke-width="1.2"/></g>` : ''}
  ${o.hay ? `<ellipse cx="0" cy="-62" rx="20" ry="9" fill="#e8c35a"/>` : ''}`);
};
// O herói do livro: Haim ou Ma'ayan, conforme a página.
A.hero = (x, y, s, o) => (HERO.g ? A.mayan : A.haim)(x, y, s, o);
A.sib = (x, y, s, o) => (HERO.g ? A.haim : A.mayan)(x, y, s, o);
