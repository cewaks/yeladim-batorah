// Gera haim/noach3d/index.html: a parashat Noach do Haim em 3D, com o texto de adv1.js e a ajuda de nikud.
const fs = require('fs'), path = require('path'), R = p => fs.readFileSync(path.join(__dirname, p), 'utf8');
const ADV = new Function('const A={},S={};' + R('adv1.js') + ';return ADV')(), NIK = new Function(R('nikud.js') + ';return NIK')();
const b = ADV.find(x => x.k === 'noach'), tpl = s => s.replace(/\{H\}/g, 'חיים').replace(/\{([^{}|]*)\|([^{}|]*)\}/g, '$1').replace(/\{([^{}|]*)\|([^{}|]*)\}/g, '$1');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'), T = a => a.map(t => '<p>' + esc(tpl(t)).replace(/\[\[(.+?)\]\]/g, (m, w) => NIK[w] ? `<button class="w" type="button" data-n="${NIK[w]}">${w}</button>` : w) + '</p>').join('');
const p = b.pages, t2 = [...p.p2.t]; t2[0] = '{H} {עמד|עמדה} ליד ספינת עץ ענקית. איש זקן עם זקן לבן וארוך חייך {אליו|אליה}: "שלום, אני נח."';
const P = {
  p1: { n: 1, t: p.p1.t, next: 'p2', o: { fx: .42 } }, p2: { n: 2, t: t2, next: 'p3', o: { fx: .47 } }, p3: { n: 3, t: p.p3.t, ask: p.p3.ask, ch: p.p3.choices, o: { fx: .5 } },
  pA: { n: 4, t: p.pA.t, next: 'p4', o: { fx: .5 } }, pB: { n: 4, t: p.pB.t, next: 'p4', o: { fx: .5 } },
  p4: { n: 5, t: ['החיות הגיעו מכל קצות העולם, שתיים שתיים: אריות וזברות, פילים וג\'ירפות.', '"איך הן יודעות לאן לבוא?" {שאל|שאלה} {H}. "ה\' שולח אותן," חייך נח.', 'ואז נפלה טיפה אחת. ועוד אחת. "בהתחלה זה רק [[גשם]] רגיל," אמר נח בשקט. "ה\' נותן להם הזדמנות אחרונה. רק אם לא יחזרו בתשובה, הגשם יהפוך [[למבול]]."'], next: 'storm', o: { pan: [.22, .74] } },
  storm: { n: 6, live: 1, t: ['אבל אף אחד לא חזר. ה\' סגר את הדלת, והתיבה התחילה לצוף.', 'ארבעים יום וארבעים לילה ירד הגשם. הגלים היו גבוהים כמו הרים, אבל בתוך התיבה כולם היו בטוחים.'], next: 'p5' },
  p5: { n: 7, t: p.p5.t, next: 'p6', o: { pan: [.2, .6], flick: 1 } }, p6: { n: 8, t: p.p6.t, next: 'p7', o: { fx: .5 } },
  p7: { n: 9, t: ['ווּש! {H} {חזר|חזרה} הביתה. בחוץ, אחרי הגשם, הופיעה קשת.', '"זה היה חלום?" {שאל|שאלה} את {עצמו|עצמה}. ואז {הסתכל|הסתכלה} על היד: ענף זית ירוק!', ...p.p7.t.slice(1)], next: 'end', o: { fx: .45 } }
};
for (const k in P) { const q = P[k]; q.t = T(q.t); if (q.ask) q.ask = tpl(q.ask); if (q.ch) q.ch = q.ch.map(c => ({ t: tpl(c.t), to: c.to })); }
P.cover = { o: { pan: [.24, .52], water: .42 }, next: 'p1', cover: 1 }; P.end = { o: { fx: .5, water: .42 }, img: 'cover', end: 1 };
fs.writeFileSync(path.join(__dirname, '../haim/noach3d/index.html'), R('noach3d.html').replace('/*PAGES*/', () => 'const P=' + JSON.stringify(P) + ',TOTAL=9;'));
console.log('built haim/noach3d/index.html');
