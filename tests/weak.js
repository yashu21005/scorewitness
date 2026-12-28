// Weak-spot finder: false alarms when errors are random, and how often a planted weak spot is found.
const S = require('../app/engine.js'), D = require('../app/demo.json'), P = require('../app/published.json'), r = S.rng(91);
console.log('published filter', S.examine(P.answers, P.scores, 'accuracy', .90).verdict, S.acc(P.answers, P.scores).toFixed(4));
for (const [k, e] of Object.entries(D.exams)) console.log(k, JSON.stringify(S.weakSpots(e.rows, e.answers, e.scores, D.columns).found.map(f => [f.name, f.op, f.t, +f.rate.toFixed(2), +f.rest.toFixed(2), f.n])));
const run = (rows, bad, lo, hi) => { const y = rows.map(() => r() < .5 ? 1 : 0), p = y.map((v, i) => (r() < (bad(rows[i]) ? hi : lo)) ? 1 - v : v); return S.weakSpots(rows, y, p, D.columns).found; };
let R = D.seller, big = [...R, ...R.map(x => x.slice())]; const old = x => x[0] >= 60, T = 1000;
for (const [n, rows] of [[303, R], [606, big]]) { let fa = 0, hit = 0; for (let t = 0; t < T; t++) { fa += run(rows, () => false, .2, .2).length > 0; hit += run(rows, old, .1, .35).some(f => f.name === 'age' && f.op === 'at least'); } console.log(`n=${n}: false alarm ${(100 * fa / T).toFixed(1)}% | planted weak spot (35% wrong vs 10%) found ${(100 * hit / T).toFixed(1)}%`); }
