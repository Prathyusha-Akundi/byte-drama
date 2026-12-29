// The shot in knife paint. Still things are painted once; only her head, breath, face and the phone move.
import {Impasto, Strokes, KNIFE, BRUSH, DAB, hex, mixc} from './engine/impasto.js';
import {Ref, paintRef} from './engine/plate.js';
import {perf, mix} from '../shot.js';

const W = 1080, H = 1920, smooth = (x, p, close = true) => {   // smooth curve through midpoints
  const m = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], n = p.length;
  if (close) { const s = m(p[n - 1], p[0]); x.moveTo(...s); p.forEach((q, i) => x.quadraticCurveTo(...q, ...m(q, p[(i + 1) % n]))); x.closePath(); }
  else { x.moveTo(...p[0]); for (let i = 1; i < n - 1; i++) x.quadraticCurveTo(...p[i], ...m(p[i], p[i + 1])); x.lineTo(...p[n - 1]); }
};
const poly = (...p) => x => { p.forEach((q, i) => i ? x.lineTo(...q) : x.moveTo(...q)); x.closePath(); };
const shape = (...p) => x => smooth(x, p), curve = (...p) => x => smooth(x, p, false);
const rect = (a, b, w, h) => x => x.rect(a, b, w, h), oval = (a, b, r, s, q = 0) => x => x.ellipse(a, b, r, s, q, 0, 7);
const grad = (x0, y0, x1, y1, ...st) => x => { const g = x.createLinearGradient(x0, y0, x1, y1); st.forEach(s => g.addColorStop(...s)); return g; };

function room() {
  const r = new Ref(W, H, 1);
  r.fill(rect(0, 0, W, H), grad(0, 0, 0, 1080, [0, '#38316f'], [.25, '#6d4486'], [.48, '#c45f7a'], [.68, '#f28a58'], [.88, '#ffc877']), {dir: 4, aj: .35, group: 'sky', jit: .07});
  [['#7d4f94', 90, 110, 420], ['#a0588c', 260, 150, 300], ['#d56f7c', 560, 300, 520], ['#ef9068', 700, 338, 380], ['#c9657e', 60, 470, 330], ['#ffb070', 90, 560, 420], ['#ffcb8a', 40, 604, 300], ['#ffd79a', 700, 560, 400]]
    .forEach(([c, x, y, w]) => r.fill(shape([x, y], [x + w * .3, y - 13], [x + w * .55, y - 7], [x + w, y - 2], [x + w * .7, y + 8], [x + w * .35, y + 13]), c, {dir: 3, aj: .2, group: 'sky', maxR: 10, len: 1.5}));
  [[110, 700, 130], [230, 790, 120], [780, 730, 120], [890, 640, 110], [990, 770, 110]].forEach(([x, y, w], i) => {
    r.fill(rect(x, y, w, 420), i % 2 ? '#4a3569' : '#3b2b5c', {dir: 90, maxR: 24});
    for (let k = 0; k < 7; k++) if ((k * 5 + i) % 3) r.fill(rect(x + 18 + (k % 3) * 36, y + 40 + Math.floor(k / 3) * 74, 15, 25), k % 2 ? '#ffd27e' : '#f7a85c', {dir: 90, maxR: 8});
  });
  r.fill(rect(0, 0, 112, 1200), '#2f2340', {dir: 90, maxR: 40}); r.fill(rect(100, 0, 34, 1130), '#4d2f45', {dir: 90, maxR: 14}); r.fill(rect(130, 0, 8, 1100), '#e38b6a', {dir: 90, maxR: 5});
  r.fill(rect(668, 0, 34, 1130), '#3f2840', {dir: 90, maxR: 14}); r.fill(rect(700, 0, 7, 1100), '#e38b6a', {dir: 90, maxR: 5});
  r.fill(rect(110, 384, 970, 30), '#3f2840', {dir: 0, maxR: 14}); r.fill(rect(110, 380, 970, 7), '#d98270', {dir: 0, maxR: 5});
  r.fill(rect(0, 1085, W, 480), '#33253f', {dir: 0, maxR: 40}); r.fill(rect(60, 1070, W, 34), '#6b4152', {dir: 0, maxR: 16});
  return r;
}

const HAIR = '#24161b', CX = 540;
function body() {
  const r = new Ref(W, H, 1), red = {group: 'kurta', aj: .4};
  r.fill(shape([540, 420], [330, 520], [285, 760], [262, 960], [235, 1160], [285, 1320], [540, 1330], [800, 1320], [838, 1160], [815, 960], [796, 760], [750, 520]), '#1b1016', {dir: 88, maxR: 26});
  r.fill(shape([462, 820], [618, 820], [622, 960], [660, 1040], [540, 1110], [420, 1040], [458, 960]), grad(440, 0, 640, 0, [0, '#8a6272'], [.45, '#7d4a3f'], [1, '#8c4730']), {dir: 80, maxR: 14, group: 'neck'});
  r.fill(shape([470, 905], [612, 905], [600, 985], [540, 1010], [480, 985]), '#553040', {dir: 5, maxR: 12, group: 'neck'});
  r.fill(shape([450, 985], [330, 1035], [175, 1100], [105, 1240], [62, 1480], [40, 1700], [1040, 1700], [1010, 1480], [968, 1240], [905, 1100], [750, 1035], [630, 985], [585, 1040], [540, 1075], [495, 1040]), grad(80, 0, 1000, 0, [0, '#8c2f4a'], [.3, '#b3262f'], [.62, '#a51f26'], [.86, '#c93a28'], [1, '#f0693a']), {...red, dir: {fn: (x, y) => Math.PI / 2 + (x - CX) / 1100}, maxR: 34});
  // planes and folds
  r.fill(shape([330, 1050], [190, 1115], [135, 1240], [235, 1220], [360, 1130]), '#cf4a5c', {...red, dir: 150, maxR: 22}); r.fill(shape([750, 1050], [900, 1115], [962, 1260], [880, 1230], [740, 1120]), '#e8542f', {...red, dir: 30, maxR: 22});
  r.fill(shape([265, 1240], [285, 1240], [300, 1420], [270, 1600], [235, 1600], [250, 1420]), '#6d1626', {...red, dir: 92, maxR: 14}); r.fill(shape([812, 1240], [832, 1240], [850, 1420], [842, 1600], [806, 1600], [806, 1420]), '#6d1626', {...red, dir: 88, maxR: 14});
  r.fill(shape([400, 1180], [420, 1180], [455, 1400], [440, 1600], [410, 1600], [420, 1400]), '#8a1a26', {...red, dir: 85, maxR: 12}); r.fill(shape([660, 1200], [682, 1200], [668, 1400], [690, 1600], [650, 1600], [640, 1400]), '#861824', {...red, dir: 95, maxR: 12});
  // collar, placket, gold thread
  r.fill(poly([508, 1050], [572, 1050], [566, 1560], [514, 1560]), '#7c1623', {dir: 90, maxR: 14}); r.line(curve([508, 1060], [512, 1300], [514, 1540]), '#e6a24a', 6, {dir: 90, maxR: 5}); r.line(curve([572, 1060], [568, 1300], [566, 1540]), '#e6a24a', 6, {dir: 90, maxR: 5});
  r.fill(shape([444, 960], [470, 975], [540, 1060], [610, 975], [636, 960], [642, 1000], [560, 1100], [520, 1100], [438, 1000]), '#8f1a28', {dir: 'edge', maxR: 12}); r.line(curve([446, 972], [480, 1000], [540, 1064], [600, 1000], [634, 972]), '#f0b45a', 6, {maxR: 5});
  for (const y of [1150, 1250, 1350, 1450]) r.fill(oval(540, y, 11, 11), '#f6dc9c', {type: DAB, maxR: 8});
  return r;
}

function head() {
  const r = new Ref(W, H, 1), skin = {group: 'face', aj: .5};
  r.fill(shape([540, 336], [400, 370], [330, 500], [330, 760], [540, 800], [750, 760], [750, 500], [680, 370]), '#1b1016', {dir: 88, maxR: 14});  // hair behind the forehead
  const FACE = [[540, 425], [420, 445], [352, 555], [346, 680], [370, 780], [440, 868], [512, 922], [568, 922], [640, 868], [710, 780], [734, 680], [728, 555], [660, 445]];
  r.fill(shape(...FACE), grad(350, 860, 740, 560, [0, '#c9a0a0'], [.22, '#c08e80'], [.5, '#b57557'], [.8, '#a86549'], [1, '#a05a40']), {...skin, dir: 'edge', fallback: 70, maxR: 15, detail: .7});
  r.fill(shape([455, 500], [540, 480], [625, 500], [610, 560], [540, 572], [470, 560]), '#bf8064', {...skin, dir: 8, maxR: 12});
  r.fill(shape([478, 876], [540, 862], [602, 876], [578, 914], [505, 914]), '#c59284', {...skin, dir: 5, maxR: 9});
  for (const [c, x, y, a, b] of [['#c58d7e', 425, 752, 52, 38], ['#cf9c94', 414, 756, 32, 23], ['#bd7355', 658, 748, 46, 34]]) r.fill(oval(x, y, a, b, -.3), c, {...skin, dir: 20, maxR: 9});
  r.fill(shape([349, 620], [366, 640], [384, 745], [440, 835], [512, 893], [500, 918], [436, 868], [368, 782], [345, 690]), '#c9b2cc', {...skin, dir: 65, maxR: 8});   // laptop light along her jaw
  r.fill(shape([347, 640], [358, 660], [372, 752], [428, 842], [488, 890], [480, 904], [430, 864], [364, 780]), '#dccfeb', {...skin, dir: 65, maxR: 5});
  r.fill(shape([712, 580], [732, 590], [736, 690], [712, 785], [692, 808], [712, 700]), '#f0935a', {...skin, dir: 95, maxR: 7});
  r.fill(shape([398, 612], [450, 594], [500, 622], [492, 660], [420, 668]), '#a56c58', {...skin, dir: 0, maxR: 8}); r.fill(shape([584, 622], [630, 594], [686, 612], [664, 668], [592, 660]), '#965a46', {...skin, dir: 0, maxR: 8});
  // nose: soft bridge, small round tip
  r.fill(shape([530, 630], [545, 630], [551, 715], [540, 735], [524, 725], [530, 690]), '#c9917d', {...skin, dir: 88, maxR: 6}); r.fill(shape([551, 640], [560, 665], [570, 726], [560, 740], [551, 720]), '#99583f', {...skin, dir: 85, maxR: 5});
  r.fill(shape([510, 736], [526, 742], [540, 748], [556, 742], [572, 736], [562, 754], [540, 760], [520, 754]), '#80443a', {...skin, dir: 2, maxR: 4}); r.fill(oval(539, 728, 11, 8), '#e2b3a4', {...skin, type: DAB, maxR: 5});
  // hair: two long loose waves from a centre parting
  const flow = side => ({fn: (x, y) => y < 560 ? Math.atan2(y - 395, x - CX) * .75 + (side < 0 ? Math.PI * .125 : .39) : Math.PI / 2 + side * .3 * Math.sin((y - 700) / 88)});
  const L = [[548, 392], [545, 326], [430, 338], [330, 430], [290, 580], [280, 740], [236, 880], [222, 1000], [258, 1130], [212, 1250], [216, 1370], [262, 1470], [338, 1490], [352, 1390], [398, 1290], [360, 1170], [404, 1060], [388, 950], [350, 860], [340, 740], [358, 620], [420, 520], [500, 455]];
  const mirror = p => p.map(([x, y], i) => [1084 - x + (y > 900 ? 10 * Math.sin(i) : 0), y + (y > 900 ? 14 : 0)]);
  for (const [side, pts] of [[-1, L], [1, mirror(L)]]) {
    const g = {group: 'hair' + side, dir: flow(side), aj: .2, len: 1.5, wid: .8};
    r.fill(shape(...pts), HAIR, {...g, maxR: 16, jit: .1});
    const at = (x, y) => side < 0 ? [x, y] : [1084 - x, y + (y > 900 ? 14 : 0)];
    const lock = (c, w, ...p) => r.line(curve(...p.map(q => at(...q))), c, w, {...g, maxR: 9, detail: .5});
    const wave = (d, y0, y1, amp = 1) => [...Array(9)].map((_, i) => { const u = i / 8, y = mix(y0, y1, u);   // a strand at depth d (0 outside, 1 inside) of the falling hair
      const o = y < 560 ? mix(505, 292, Math.sin(Math.min(1, (y - 335) / 225) * Math.PI / 2)) : mix(292, 232, Math.min(1, (y - 560) / 340)) + 22 * amp * Math.sin((y - 900) / 62) * Math.min(1, Math.max(0, (y - 700) / 200)), w = y < 560 ? 26 : mix(48, 128, Math.min(1, (y - 560) / 420));
      return [o + 14 + d * w, y]; });
    const cool = ['#39405c', '#56648f', '#7f90ba', '#303349', '#46507a'], warm = ['#5e342c', '#96492f', '#df8142', '#4a2a28', '#78402f'], C = side < 0 ? cool : warm;
    [[.05, 350, 900, 0, 9], [.0, 420, 700, 2, 6], [.24, 380, 1080, 1, 7], [.4, 470, 1240, 3, 12], [.62, 520, 1330, 0, 8], [.12, 860, 1300, 1, 8], [.06, 960, 1180, 2, 5], [.34, 1010, 1400, 4, 8], [.8, 700, 1200, 3, 9], [.2, 1220, 1440, 2, 5], [.55, 1100, 1440, 4, 6]].forEach(([d, a, b, k, w]) => lock(C[k], w, ...wave(d, a, b)));
    [[.32, 420, 1200, 9], [.72, 560, 1420, 8], [.95, 640, 1300, 10]].forEach(([d, a, b, w]) => lock('#110a0f', w, ...wave(d, a, b)));
  }
  return r;
}

function desk() {
  const r = new Ref(W, H, 1), wood = {group: 'wood', dir: 3, aj: .25};
  r.fill(rect(0, 1512, W, 408), grad(0, 0, W, 0, [0, '#7f6a86'], [.35, '#8a5a50'], [.7, '#8c4f38'], [1, '#a45a38']), {...wood, maxR: 34}); r.fill(rect(0, 1505, W, 14), '#d08a62', {dir: 0, maxR: 8});
  r.fill(shape([0, 1700], [300, 1690], [470, 1740], [420, 1860], [0, 1900]), '#a7a2c8', {...wood, maxR: 24}); r.fill(shape([30, 1740], [220, 1730], [320, 1770], [180, 1830], [20, 1830]), '#cfd3ee', {...wood, maxR: 18});
  r.fill(shape([520, 1668], [700, 1705], [900, 1660], [980, 1690], [760, 1745], [560, 1730]), '#5b332f', {...wood, maxR: 16});
  // laptop, from behind; its light leaks round the lid
  const lid = [[-40, 1352], [398, 1322], [384, 1662], [-40, 1712]];
  r.fill(poly(...lid), grad(0, 1330, 60, 1700, [0, '#7d86a2'], [1, '#4b506b']), {dir: 82, maxR: 30, group: 'lid'}); r.fill(poly([-40, 1352], [150, 1339], [40, 1705], [-40, 1712]), '#6a7290', {dir: 100, maxR: 26, group: 'lid'});
  r.line(curve([-40, 1348], [180, 1334], [402, 1318]), '#e6f1ff', 11, {dir: -4, maxR: 8}); r.line(curve([402, 1322], [396, 1490], [388, 1660]), '#bcd3fb', 8, {dir: 92, maxR: 6}); r.fill(oval(168, 1512, 23, 23), '#dce6ff', {type: DAB, maxR: 12});
  r.fill(poly([-40, 1712], [386, 1662], [400, 1674], [-40, 1730]), '#3b3650', {dir: -6, maxR: 9});
  // cold tea: full cup, dull skin on top, no steam
  r.fill(oval(668, 1690, 158, 42), '#cdbcae', {dir: 0, maxR: 12, group: 'saucer'}); r.fill(oval(660, 1684, 112, 27), '#9c8986', {dir: 0, maxR: 9, group: 'saucer'}); r.line(x => x.ellipse(668, 1690, 156, 41, 0, .1, 3), '#f2dfc8', 7, {dir: 0, maxR: 6});
  r.line(x => x.ellipse(782, 1578, 42, 46, 0, -1.7, 1.9), '#cbb09c', 22, {maxR: 9}); r.line(x => x.ellipse(782, 1574, 45, 48, 0, -1.5, .8), '#f4d9b8', 7, {maxR: 5});
  const cup = {dir: 88, group: 'cup'};
  r.fill(shape([548, 1510], [552, 1590], [580, 1665], [625, 1692], [700, 1692], [742, 1665], [770, 1590], [776, 1510]), grad(545, 0, 780, 0, [0, '#cfd6ec'], [.3, '#efe3d6'], [.68, '#c7a994'], [1, '#8f6a64']), {...cup, maxR: 18}); r.fill(shape([735, 1530], [764, 1525], [752, 1610], [718, 1672], [702, 1672], [730, 1600]), '#e79a68', {...cup, maxR: 9});
  r.fill(oval(662, 1512, 116, 31), '#f7ecdd', {dir: 0, maxR: 8}); r.fill(oval(662, 1515, 101, 24), '#8a5637', {dir: 0, maxR: 10, group: 'tea'});
  r.fill(shape([590, 1512], [640, 1500], [720, 1504], [738, 1516], [680, 1530], [610, 1527]), '#b58258', {dir: 6, maxR: 8, group: 'tea'}); r.line(curve([600, 1518], [640, 1511], [676, 1520], [724, 1512]), '#d7ab80', 5, {maxR: 4}); r.line(curve([630, 1527], [668, 1522], [700, 1527]), '#6b3f2a', 4, {maxR: 4});
  return r;
}

function phone(lit) {
  const r = new Ref(W, H, 1);
  r.fill(shape([828, 1845], [860, 1690], [872, 1682], [1022, 1692], [1032, 1706], [1010, 1866], [994, 1874], [836, 1860]), '#17131f', {maxR: 10, dir: 'edge'});
  r.fill(poly([878, 1696], [1018, 1705], [996, 1856], [846, 1844]), lit ? grad(0, 1690, 0, 1860, [0, '#6fa5ee'], [1, '#2d56a8']) : grad(0, 1690, 0, 1860, [0, '#30486f'], [1, '#1f2c4d']), {dir: 4, maxR: 13});
  r.fill(oval(944, 1745, 32, 23), lit ? '#eaf3ff' : '#6d85ad', {dir: 0, maxR: 9}); r.fill(oval(943, 1739, 11, 9), '#2b4b86', {type: DAB, maxR: 6}); r.fill(oval(943, 1759, 19, 7), '#2b4b86', {dir: 0, maxR: 6});
  r.fill(oval(893, 1812, 23, 16), lit ? '#ff5246' : '#9c3b3b', {type: DAB, maxR: 14}); r.fill(oval(969, 1818, 23, 16), lit ? '#4fe07f' : '#38815a', {type: DAB, maxR: 14});
  return r;
}

// ---------- her face, laid again each frame from the same strokes
function face(s, p) {
  const c = hex, q = p.smile, open = 1 - .96 * p.blink; let id = 1;
  const along = (f, n, wid, col, o = {}) => { for (let i = 0; i < n; i++) { const a = f(i / n * 2 - 1), b = f((i + 1) / n * 2 - 1), w = typeof wid === 'function' ? wid((i + .5) / n * 2 - 1) : wid; id++; if (w > .6) s.push({x: (a[0] + b[0]) / 2, y: (a[1] + b[1]) / 2, ang: Math.atan2(b[1] - a[1], b[0] - a[0]), len: Math.hypot(b[0] - a[0], b[1] - a[1]) * 1.35 + 2, wid: w, c: c(col), c2: c(o.c2 || col), type: o.type ?? BRUSH, seed: id * 1.7, hgt: o.hgt ?? .9, alpha: o.alpha ?? 1}); } };
  for (const k of [-1, 1]) {
    const X = CX + k * 92, Y = 643, lid = k < 0 ? '#ab7260' : '#9b5f4a', h = open * mix(27, 32, q) * (1 - .22 * p.sink * (1 - q)), low = mix(0, 5, q);   // a forced smile lifts the cheeks, not the eyes
    const top = u => [X + u * 55, Y + 4 - h * (1 - u * u) - 4 * u * k], bot = u => [X + u * 52, Y + 5 + (19 * open - low) * (1 - u * u) - 4 * u * k], mid = u => [(top(u)[0] + bot(u)[0]) / 2, (top(u)[1] + bot(u)[1]) / 2];
    along(mid, 5, u => (bot(u)[1] - top(u)[1]) + 5, k < 0 ? '#eef0f8' : '#e2d0c8', {hgt: .6});
    if (open > .25) {
      const gx = mix(-7, 15, p.gaze), gy = mix(-1, 9, p.gaze);
      s.push({x: X + gx, y: Y + 1 + gy, len: 47, wid: 47, c: c('#3a1d15'), c2: c('#6d3a22'), type: DAB, seed: 40 + k, hgt: .7}); s.push({x: X + gx, y: Y + 1 + gy, len: 25, wid: 25, c: c('#0d0709'), type: DAB, seed: 44 + k, hgt: .7});
      s.push({x: X + gx - 8, y: Y - 7 + gy, len: 14, wid: 13, c: c('#f2f8ff'), type: DAB, seed: 48 + k, hgt: 1.3});
    }
    along(u => [top(u)[0], top(u)[1] - 13], 6, 20, lid, {c2: k < 0 ? '#b98370' : '#a86a52'}); along(u => [bot(u)[0], bot(u)[1] + 11], 6, 17, k < 0 ? '#bf8c7d' : '#ab6b52', {c2: k < 0 ? '#c69686' : '#b0725a'});
    along(u => [top(u)[0] * 1, top(u)[1] - 1], 7, u => 11 - 4 * Math.abs(u), '#1c0f12'); along(u => [X + u * 40, bot(u)[1] + 23 - 5 * u * u], 4, 5, '#8d5747', {alpha: .25 + .4 * p.sink});
    // brow: k*u = -1 at the nose. Pulled up in the middle
    const lift = mix(16, 34, p.worry) + 8 * q, by = 578 - 12 * q;
    along(u => { const n = (1 - k * u) / 2; return [X + u * 58 + k * 4, by - lift * n ** 1.4 + 14 * (1 - n) ** 2]; }, 9, u => 6 + 9 * (1 - k * u) / 2, '#2b181b', {c2: '#3d2422', hgt: 1});
    // cheeks pushed up, and a short crease at each corner, only while she holds the smile
    along(u => { const v = (u + 1) / 2; return [CX + k * (98 + 17 * Math.sin(v * 2.6)), 786 + 40 * v]; }, 3, 5, k < 0 ? '#a5706a' : '#8a4a3a', {alpha: .8 * q}); s.push({x: CX + k * 118, y: 736 - 10 * q, ang: -k * .25, len: 72, wid: 36, c: c(k < 0 ? '#cf9a8e' : '#c27c5e'), c2: c(k < 0 ? '#d6a69c' : '#ca8767'), type: DAB, seed: 90 + k, alpha: .8 * q, hgt: .6});
  }
  // worry lines on the forehead
  for (const i of [0, 1]) along(u => [CX + u * (44 - 10 * i), 522 - 22 * i + 6 * u * u], 4, 3.5, '#9c6550', {alpha: .6 * p.worry * (.35 + .65 * q)});
  // mouth
  const w = mix(56, 100, q), up = mix(-15, 36, q), y0 = mix(832, 838, q) + 3 * p.strain * Math.sin(id), o = 40 * Math.max(0, q - .08) / .92;
  const line = u => [CX + 2 + u * w, y0 - up * (u * u - .3)], half = u => o * Math.sqrt(Math.max(0, 1 - u ** 4)) / 2;
  if (o > 2) {
    along(line, 9, u => half(u) * 2 + 9, '#4a161b'); along(u => [CX + 2 + u * w * .93, line(u * .93)[1] - half(u) * .16], 9, u => half(u) * 1.5, '#f6efe6', {c2: '#dfe4f3', hgt: .7});
    along(u => [CX + 2 + u * w * .9, line(u * .9)[1] + 1], 6, 2.2, '#bcaaa6', {alpha: .8});
    for (const u of [-.5, -.17, .17, .5]) s.push({x: line(u)[0], y: line(u)[1], ang: Math.PI / 2, len: half(u) * 1.35, wid: 2.4, c: c('#c4b4b0'), type: BRUSH, seed: 200 + u, alpha: .75, hgt: .4});
  } else along(line, 8, 5, '#4a161b');
  along(u => [line(u)[0], line(u)[1] - half(u) - 6 + 4 * Math.exp(-u * u * 30)], 9, u => mix(14, 10, q) * (1 - .55 * u * u), '#8c3338', {c2: '#a5464a'});
  along(u => [line(u)[0] * .94 + CX * .06, line(u)[1] + half(u) + 8], 9, u => mix(19, 14, q) * (1 - .6 * u * u), '#b4545a', {c2: '#d08a90'}); along(u => [CX - 8 + u * 22, line(0)[1] + half(0) + 7], 2, 4, '#eec3c8', {alpha: .8});
  s.push({x: CX, y: y0 + mix(38, 48, q), len: 46, wid: 8, c: c('#a06a5c'), type: BRUSH, seed: 300, alpha: .6});
}

export async function setup(canvas) {
  const E = new Impasto(canvas, {W, H, ss: 2}), plate = (ref, R, T, seed) => ({b: E.batch(paintRef(ref, {R, T, seed}).data().slice()), t: E.texture(ref.ctx.canvas)});
  const A = plate(room(), [44, 22, 11, 5.5, 3], 15, 3), B = plate(body(), [34, 17, 9, 4.5, 2.6], 13, 5), C = plate(head(), [17, 9, 5, 2.8, 1.8], 11, 7), D = plate(desk(), [34, 17, 9, 4.5, 2.6], 13, 11), P0 = plate(phone(0), [14, 7, 4, 2.2], 11, 13), P1 = plate(phone(1), [14, 7, 4, 2.2], 11, 13);
  const s = new Strokes(1024);
  return t => {
    const p = perf(t), cam = {x: 540 + 6 * p.push, y: 960 + 24 * p.push, zoom: 1.02 + .05 * p.push}, put = (q, M, o = {}) => { E.under(q.t, W, H, {cam, M, grey: 0, ...o}); E.draw(q.b, {cam, M, grey: 0, run: .5, ...o}); };
    E.begin(); put(A);
    const by = 2.5 * p.breath + 12 * p.sink; put(B, [1, 0, 0, 1, 0, by]);
    const a = mix(-.045, .035, p.sink), px = 540, py = 960, ca = Math.cos(a), sa = Math.sin(a), M = [ca, sa, -sa, ca, px - ca * px + sa * py, py - sa * px - ca * py + by + 14 * p.sink];
    put(C, M); s.clear(); face(s, p); E.drawNow(s.data(), {cam, M, grey: 0, run: 0});
    put(D); const Q = [1, 0, 0, 1, 3 * p.buzz, 1.2 * p.buzz]; put(P0, Q); if (p.pulse > .01) put(P1, Q, {alpha: p.pulse});
    if (p.pulse > .01) { s.clear(); [[770, 1800, 60], [745, 1822, 44], [800, 1880, 90], [905, 1895, 110]].forEach(([x, y, l], i) => s.push({x, y, len: l, wid: 11, ang: .05, c: hex('#8db6f5'), type: KNIFE, seed: 400 + i, alpha: .75 * p.pulse})); E.drawNow(s.data(), {cam, grey: 0, run: .6}); }
    E.finish({light: [-.6, .35, .7], norm: 3, spec: .13, vig: .3, sat: 1.06, contrast: 1.04});
  };
}
