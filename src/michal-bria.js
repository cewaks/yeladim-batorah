// "מיכל והעולם של ה'": a Criação, um dia por página, para 3 anos.
// tap(palavra, desenho, [cx, cy, raio]) torna o desenho tocável: ele pula e a palavra é dita.
const tap = (w, c, hit, fx = 'pop') => `<g class="tap" data-w="${w}" data-fx="${fx}">${hit ? `<circle cx="${hit[0]}" cy="${hit[1]}" r="${hit[2]}" fill="transparent"/>` : ''}<g class="in">${c}</g></g>`;
const mic = (x, y, s, o) => tap('מיכל!', A.girl(x, y, s, o), [x, y - 55 * s, 48 * s]);

const BRIA = {
  title: "מיכל והעולם של ה'",
  pages: [
    { cover: true, art: () => A.sky('gDay') + A.sun(330, 56) + A.rainbow(200, 270, 170, 9) + A.cloud(70, 60, .8) + A.hill(214, '#9fd36a', '#7fc05a') + A.flower(70, 236, 1.1) + A.flower(110, 246, .9, '#a259ff') + A.flower(300, 240, 1, '#ff9f1c') + A.flower(340, 248, 1.1, '#ffd23f') + A.bird(290, 110, 1) + mic(200, 244, 1.25, { cheer: true }) },
    { gate: true, pre: ['בהתחלה, הכל היה חושך.'], pr0: 'געי באור!',
      t: ["ה' אמר: יהי אור!", 'ונהיה אור גדול.'], ref: "וה' ראה שזה טוב!",
      art: () => A.sky('gDay') + A.cloud(80, 60, .8) + A.cloud(320, 70, .7) + A.hill(214, '#9fd36a', '#7fc05a') + A.flower(90, 240, 1) + A.flower(320, 242, 1, '#ffd23f') + mic(200, 244, 1.1, { wow: true }) + `<rect class="dark" x="-50" y="-50" width="500" height="360" fill="#0a0f24"/>` + tap('אור!', A.orb(200, 92, 30), [200, 92, 50], 'light') },
    { t: ["ביום השני, ה' עשה", 'את השמיים ואת המים.'], ref: "וה' ראה שזה טוב!", pr: 'געי בענן ובמים!',
      art: () => A.sky('gDay') + tap('ענן', A.cloud(120, 70, 1.3), [120, 66, 52]) + tap('ענן', A.cloud(310, 50, .9), [310, 46, 38]) + tap('מים', A.sea(170)) + `<path d="M-10 270 L-10 204 Q70 190 150 214 Q175 240 182 270Z" fill="#f3d38a"/>` + mic(75, 246, 1, { wave: true }) },
    { t: ['ביום השלישי צמחו', 'עצים, פרחים ועשב.'], ref: "וה' ראה שזה טוב!", pr: 'געי בעץ ובפרחים!',
      art: () => A.sky('gDay') + A.cloud(90, 50, .7) + A.hill(200, '#9fd36a', '#7fc05a') + tap('עץ', A.tree(305, 222, 1.15) + `<circle cx="285" cy="100" r="7" fill="#e23b4e"/><circle cx="320" cy="84" r="7" fill="#e23b4e"/><circle cx="300" cy="126" r="7" fill="#e23b4e"/>`, [300, 130, 70]) + tap('פרח', A.flower(55, 240, 1.3), [55, 190, 32]) + tap('פרח', A.flower(110, 250, 1.1, '#a259ff'), [110, 205, 28]) + tap('פרח', A.flower(230, 252, 1.2, '#ff9f1c'), [230, 204, 30]) + mic(170, 248, 1, { point: true }) },
    { t: ["ביום הרביעי, ה' שם בשמיים", 'שמש, ירח וכוכבים.'], ref: "וה' ראה שזה טוב!", pr: 'געי בשמש, בירח ובכוכבים!',
      art: () => `<rect x="-50" y="-50" width="250" height="360" fill="url(#gNight)"/><rect x="200" y="-50" width="250" height="360" fill="url(#gDay)"/>` + tap('ירח', A.moon(90, 70, 26), [90, 70, 40]) + [[40, 40, 9], [150, 50, 11], [60, 130, 8], [160, 120, 10]].map(([x, y, r]) => tap('כוכב', A.star(x, y, r), [x, y, 22])).join('') + tap('שמש', A.sun(310, 70, 30), [310, 70, 50]) + A.cloud(360, 140, .6) + A.hill(214, '#9fd36a', '#7fc05a') + mic(200, 246, 1.05, { cheer: true }) },
    { t: ['ביום החמישי, דגים שוחים בים,', 'וציפורים עפות בשמיים.'], ref: "וה' ראה שזה טוב!", pr: 'געי בדגים ובציפורים!',
      art: () => A.sky('gDay') + tap('ציפור', A.bird(110, 60, 1.6), [110, 56, 34]) + tap('ציפור', A.bird(260, 40, 1.3, { color: '#4cc9f0', wing: '#2a9ac8', flip: true }), [260, 36, 30]) + A.sea(140) + tap('דג', A.fish(190, 200, 1.2), [190, 200, 32]) + tap('דג', A.fish(300, 228, 1.1, '#4cc9f0', true), [300, 228, 30]) + tap('דג', A.fish(340, 180, .9, '#ff5d8f'), [340, 180, 26]) + `<path d="M-10 270 L-10 214 Q50 200 100 222 Q118 246 122 270Z" fill="#f3d38a"/>` + mic(55, 250, .95, { point: true }) },
    { t: ["ביום השישי, ה' ברא את כל החיות,", 'וגם את האנשים.'], ref: "וה' ראה שזה טוב מאוד!", pr: 'געי בחיות!',
      art: () => A.sky('gDay') + A.sun(60, 50, 22) + A.hill(196, '#9fd36a', '#7fc05a') + tap("ג'ירפה", A.giraffe(352, 236, .62), [362, 170, 50]) + tap('פיל', A.elephant(262, 234, .72), [272, 200, 46]) + tap('אריה', A.lion(78, 240, .85), [92, 204, 42]) + tap('בלה! הב הב!', A.bella(200, 254, .6, { wag: true }), [212, 224, 30]) + mic(150, 250, .95, { cheer: true }) },
    { t: ["ביום השביעי, ה' נח.", 'זאת שבת!'], ref: 'שבת שלום, מיכל!', pr: 'געי בנרות ובחלה!',
      art: () => A.room('night') + `<rect x="60" y="164" width="250" height="110" fill="#fff"/><path d="M60 164 H310" stroke="#ffd23f" stroke-width="5"/>` + tap('נרות שבת', A.candles(120, 166, 1), [120, 120, 48]) + tap('חלה', A.challah(240, 162, 1), [240, 146, 50]) + tap('חיים!', A.haim(30, 248, .7, { wave: true }), [30, 186, 40]) + mic(350, 248, .95, { cheer: true }) },
    { end: true, t: ['סוף!'], pr: 'עוד פעם?',
      art: () => A.sky('gDay') + A.rainbow(200, 270, 190, 10) + A.cloud(70, 60, .8) + A.cloud(330, 54, .7) + A.hill(214, '#9fd36a', '#7fc05a') + tap('פרח', A.flower(80, 242, 1.2), [80, 196, 30]) + tap('פרח', A.flower(320, 244, 1.2, '#ffd23f'), [320, 198, 30]) + mic(200, 246, 1.2, { cheer: true }) }
  ]
};
