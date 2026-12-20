// Cenários comuns das histórias do Haim e da Ma'ayan.
const S = {
  home: (win = 'rain', o = { book: true }) => A.room(win) + A.hero(190, 236, .95, o) + A.sparkles([[140, 120, 7], [245, 110, 6], [120, 170, 5], [260, 160, 8]]),
  back: (win = 'rainbow', o = { cheer: true }) => A.room(win) + A.hero(190, 236, .95, o),
  field: () => A.sky('gDay') + A.hill(200, '#b7d68a', '#e2c27f'),
  desert: (sun = true) => A.sky('gDesert') + (sun ? A.sun(330, 50, 26) : '') + A.dunes(190),
  night: () => A.sky('gNight') + A.stars(50, 180),
  tentIn: () => `<rect width="400" height="260" fill="#e9b77a"/><rect width="400" height="40" fill="url(#pTent)"/><rect y="40" width="400" height="6" fill="#7a2e1c"/><rect y="214" width="400" height="46" fill="#c98f5a"/>`,
  palace: () => A.sky('gDesert') + A.palace(200, 220, 1) + `<rect y="216" width="400" height="44" fill="#e8b264"/>`,
  ark: () => `<rect width="400" height="260" fill="url(#gWood)"/><path d="M0 40 H400 M0 90 H400 M0 140 H400 M0 190 H400" stroke="#5c3a20" stroke-width="3"/><rect y="226" width="400" height="34" fill="#c9a15a"/>` + A.glow(200, 30, 70)
};
const AV = { robe: '#2f5fa8' }, YAAKOV = { robe: '#3a6b8a', beard: '#5a3a26' }, YOSEF = { robe: '#fff', belt: '#f2c94c' }, ESAV = { robe: '#a8443a', hair: '#c0533a' };
