// The shot as a pop-up book: flat paper cards on a real desk, with a real cup of tea. Her smile is only taped on.
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {cv, paperFill, finishCut, crescent, smoothClosed, smoothOpen, sh, INK} from './engine/paper.js';
import {cutMesh, blobShadow} from './engine/cutmesh.js';
import {makeBook, texOf, PG} from './engine/book.js';
import {makePost} from './engine/post.js';
import {back, spring, clamp, mulberry} from './engine/lib.js';
import {perf, mix, ss} from '../shot.js';

const W = 1080, H = 1920, U = .00021, PX = 1.6, BS = 1.28;       // U: metres per drawing unit, PX: texture pixels per unit
const CX = 540, FLOOR = 1505;                                    // drawing units: her middle, and where the cards meet the page
// Draws a card in the same 1080x1920 units as the other versions. Box = the part of the drawing on the card.
function card(x0, y0, x1, y1, draw, {border = 15, px = PX} = {}) {
  const c = cv((x1 - x0) * px, (y1 - y0) * px), x = c.getContext('2d'); x.scale(px, px); x.translate(-x0, -y0); draw(x);
  return {c: border ? finishCut(c, border * px) : finishCut(c, 0), w: (x1 - x0) * U, h: (y1 - y0) * U, ax: (CX - x0) / (x1 - x0), ay: (FLOOR - y0) / (y1 - y0), x0, y0, px};
}
const path = (x, p) => { x.beginPath(); smoothClosed(x, p); }, line = (x, w, col, ...p) => { x.beginPath(); smoothOpen(x, p); x.lineWidth = w; x.strokeStyle = col; x.lineCap = x.lineJoin = 'round'; x.stroke(); };
const box = (x, a, b, w, h, fill, lw = 6) => { x.beginPath(); x.rect(a, b, w, h); sh(x, fill, lw); }, dot = (x, a, b, r, fill, lw = 0, r2 = r) => { x.beginPath(); x.ellipse(a, b, r, r2, 0, 0, 7); sh(x, fill, lw); };
const solid = (x, p, base, shade, dx, dy, lw = 8) => { crescent(x, () => path(x, p), shade, dx, dy, base); path(x, p); sh(x, null, lw); };

// ---------- art
const flip = p => p.map(([x, y]) => [2 * CX - x, y]);
const sky = () => { const w = 2048, h = 1396, c = cv(w, h), x = c.getContext('2d'); paperFill(x, w, h, '#fff', 3);
  const bands = ['#4a3f86', '#6d4c92', '#9a5a94', '#cd6b86', '#ee8468', '#ffab68', '#ffd08a'];   // torn strips of dusk, one behind the other
  bands.forEach((col, i) => { const R = mulberry(i + 4), y = i * 150 - 40, p = [[-60, y]]; for (let k = 0; k <= 26; k++) p.push([k * 82, y + 30 * R()]);
    for (const [dy, f] of [[0, '#fff3df'], [9, col]]) { x.save(); if (!dy) { x.shadowColor = 'rgba(40,15,40,.45)'; x.shadowBlur = 16; x.shadowOffsetY = -5; } x.beginPath(); p.forEach(([a, b]) => x.lineTo(a, b + dy)); x.lineTo(w + 60, h); x.lineTo(-60, h); x.closePath(); x.fillStyle = f; x.fill(); x.restore(); } });
  x.save(); x.globalAlpha = .5; x.globalCompositeOperation = 'multiply'; const g = cv(w, h); paperFill(g.getContext('2d'), w, h, '#fff', 8, .12); x.drawImage(g, 0, 0); x.restore(); return c; };
const deskPage = () => { const w = 2048, h = 1396, c = cv(w, h), x = c.getContext('2d'); paperFill(x, w, h, '#b9744a', 5); x.fillStyle = '#4a3358'; x.fillRect(0, 0, w, 560);
  const R = mulberry(3); for (let i = 0; i < 5; i++) { x.fillStyle = INK; x.fillRect(0, 560 + i * 175, w, 6); for (let k = 0; k < 9; k++) { const a = R() * w, b = 600 + i * 175 + R() * 110; line(x, 4, 'rgba(90,48,34,.55)', [a, b], [a + 90, b - 7], [a + 210, b + 4]); } } return c; };
const city = () => card(-300, 560, 1380, 1530, x => { [[-280, 900, 170], [-120, 780, 190], [60, 960, 130], [180, 850, 150], [330, 1000, 150], [470, 900, 130], [600, 980, 140], [730, 820, 170], [890, 930, 130], [1010, 760, 170], [1170, 900, 190]].forEach(([a, b, w], i) => { box(x, a, b, w, 1600 - b, i % 2 ? '#5b4a86' : '#4b3d74', 7);
  for (let r = 0; r < 6; r++) for (let k = 0; k < 3; k++) if ((r * 3 + k * 5 + i) % 4) box(x, a + 22 + k * (w - 40) / 3, b + 34 + r * 72, 22, 32, (r + k + i) % 3 ? '#ffd676' : '#8b78b4', 3); }); });
const windowFrame = () => card(-420, -40, 1500, 1530, x => { const c = '#8d5a6b', d = '#6d4258';
  x.beginPath(); x.rect(-405, -25, 1890, 1540); for (const [a, b, w, h] of [[-20, 40, 700, 300], [740, 40, 400, 300], [-20, 400, 700, 740], [740, 400, 400, 740]]) x.roundRect(a, b, w, h, 8); x.fillStyle = c; x.fill('evenodd'); x.lineWidth = 8; x.strokeStyle = INK; x.stroke();
  x.save(); x.globalCompositeOperation = 'source-atop'; x.fillStyle = d; for (let i = 0; i < 26; i++) x.fillRect(-405 + i * 76, 1205, 32, 400); x.fillStyle = '#b97a78'; x.fillRect(-405, 1165, 1890, 32); x.restore(); x.lineWidth = 7; x.strokeRect(-405, 1165, 1890, 32); });
const curtain = side => card(-60, -80, 330, 1530, x => { const k = q => side < 0 ? q : 270 - q, m = p => p.map(([a, b]) => [k(a), b]);   // tied back at the window's edge
  solid(x, m([[-30, -50], [250, -50], [262, 60], [236, 420], [150, 760], [96, 930], [150, 1120], [178, 1330], [186, 1540], [-30, 1540]]), '#8a5fa0', '#68457f', side * 18, 4, 7);
  for (let i = 0; i < 3; i++) { line(x, 5, '#553567', ...m([[40 + i * 68, -20], [36 + i * 58, 420], [26 + i * 26, 860]])); line(x, 5, '#553567', ...m([[24 + i * 28, 980], [32 + i * 42, 1200], [34 + i * 48, 1500]])); }
  path(x, m([[-30, 900], [60, 922], [122, 906], [124, 944], [60, 962], [-30, 944]])); sh(x, '#ffc95c', 6); }, {px: 1.2});

const HAIR = '#33211f', HAIR2 = '#1f1314', STRAND = '#6b463a';
const hairBack = () => card(170, 270, 910, 1530, x => solid(x, [[540, 300], [380, 325], [285, 460], [258, 680], [232, 900], [205, 1110], [240, 1330], [310, 1430], [540, 1440], [770, 1430], [840, 1330], [875, 1110], [848, 900], [822, 680], [795, 460], [700, 325]], HAIR2, '#150c0e', -14, -10));
const bodyCard = () => card(20, 840, 1060, 1530, x => {
  const neck = [[476, 850], [604, 850], [612, 990], [640, 1060], [540, 1120], [440, 1060], [468, 990]]; solid(x, neck, '#c08058', '#94573e', 0, 42);
  const k = [[455, 1000], [350, 1040], [205, 1090], [130, 1190], [85, 1380], [62, 1640], [1018, 1640], [995, 1380], [950, 1190], [875, 1090], [730, 1040], [625, 1000], [590, 1050], [540, 1085], [490, 1050]]; solid(x, k, '#d8352f', '#a82230', -34, -16);
  line(x, 7, '#8c1a28', [262, 1240], [282, 1380], [268, 1520]); line(x, 7, '#8c1a28', [818, 1240], [798, 1380], [812, 1520]); line(x, 5, '#8c1a28', [390, 1190], [420, 1330], [410, 1500]); line(x, 5, '#8c1a28', [690, 1190], [662, 1330], [672, 1500]);
  x.beginPath(); x.moveTo(500, 1080); x.lineTo(580, 1080); x.lineTo(574, 1600); x.lineTo(506, 1600); x.closePath(); sh(x, '#b3232d', 6); for (const a of [516, 564]) line(x, 5, '#ffc95c', [a, 1100], [a, 1340], [a, 1590]);
  path(x, [[446, 968], [478, 990], [540, 1066], [602, 990], [634, 968], [646, 1014], [566, 1108], [514, 1108], [434, 1014]]); sh(x, '#b3232d', 7); line(x, 6, '#ffc95c', [456, 992], [494, 1026], [540, 1082], [586, 1026], [624, 992]);
  for (const b of [1160, 1255, 1350, 1445]) dot(x, 540, b, 13, '#ffe3a0', 4);
});
const FACE = [[540, 418], [425, 440], [356, 550], [346, 690], [372, 800], [444, 890], [510, 934], [570, 934], [636, 890], [708, 800], [734, 690], [724, 550], [655, 440]];
const LOCK = [[546, 392], [540, 318], [420, 338], [325, 440], [288, 590], [274, 750], [238, 890], [226, 1010], [258, 1130], [216, 1250], [222, 1360], [276, 1440], [330, 1400], [326, 1290], [372, 1180], [344, 1070], [376, 960], [350, 860], [336, 740], [356, 620], [418, 522], [498, 462]];
const headCard = () => card(150, 270, 930, 1500, x => {
  solid(x, FACE, '#c98a60', '#a9684a', 20, -12); for (const [a, r] of [[425, 46], [655, 46]]) { x.globalAlpha = .55; dot(x, a, 772, r, '#e07a5e', 0, 30); x.globalAlpha = 1; }
  path(x, [[540, 322], [470, 340], [420, 470], [540, 432], [660, 470], [610, 340]]); sh(x, HAIR, 0);
  for (const [p, d] of [[LOCK, 16], [flip(LOCK), 16]]) solid(x, p, HAIR, HAIR2, d, 8, 7);
  const S = [[[500, 352], [400, 410], [330, 540], [304, 700], [272, 880], [258, 1010]], [[520, 384], [430, 452], [364, 560], [326, 700], [312, 860], [300, 960]], [[268, 1060], [294, 1150], [256, 1260], [262, 1370]], [[320, 1060], [330, 1160], [290, 1280], [296, 1380]]];
  for (const s of S) { line(x, 7, STRAND, ...s); line(x, 7, STRAND, ...flip(s)); }
});
// the smile: a strip of paper with a big grin, held on by two bits of tape
const smileCard = () => card(380, 760, 700, 910, x => {
  const lips = [[416, 800], [480, 822], [540, 828], [600, 822], [664, 800], [640, 856], [585, 886], [540, 892], [495, 886], [440, 856]]; path(x, lips); sh(x, '#c23b46', 7); x.beginPath(); smoothClosed(x, [[436, 818], [490, 836], [540, 841], [590, 836], [644, 818], [622, 850], [580, 868], [540, 872], [500, 868], [458, 850]]); sh(x, '#fffdf6', 5);
  for (const a of [478, 509, 540, 571, 602]) line(x, 3.5, '#b9a99c', [a, 836], [a, 852], [a, 866]);
  for (const [a, b, q] of [[416, 796, -.5], [664, 796, .5]]) { x.save(); x.translate(a, b); x.rotate(q); x.beginPath(); x.rect(-31, -13, 62, 26); sh(x, '#f3e08c', 4); x.fillStyle = 'rgba(255,255,255,.45)'; x.fillRect(-26, -9, 52, 7); x.restore(); }
}, {border: 9, px: 3});
const lidCard = () => card(0, 0, 470, 330, x => { x.beginPath(); x.roundRect(20, 20, 430, 290, 24); crescent(x, () => { x.beginPath(); x.roundRect(20, 20, 430, 290, 24); }, '#7683a6', -14, -12, '#9dabcb'); x.beginPath(); x.roundRect(20, 20, 430, 290, 24); sh(x, null, 8); dot(x, 235, 165, 26, '#f4f7ff', 5); }, {border: 12});
const phoneCard = lit => card(0, 0, 230, 400, x => { x.beginPath(); x.roundRect(18, 18, 194, 364, 30); sh(x, '#2d2430', 8); x.beginPath(); x.roundRect(34, 38, 162, 324, 16); sh(x, lit ? '#66a7f2' : '#4c6c9c', 4); dot(x, 115, 130, 46, '#eaf4ff', 5); dot(x, 115, 119, 17, '#35568a'); x.beginPath(); x.ellipse(115, 164, 31, 20, 0, Math.PI, 0); x.fillStyle = '#35568a'; x.fill(); dot(x, 74, 302, 27, '#ec4a41', 5); dot(x, 156, 302, 27, '#45cf72', 5); }, {border: 10, px: 2.4});
const arcCard = (r, w) => card(-r - 30, -r - 30, r + 30, 30, x => { x.beginPath(); x.arc(0, 0, r, -Math.PI * .78, -Math.PI * .22); x.lineCap = 'round'; x.lineWidth = w + 12; x.strokeStyle = INK; x.stroke(); x.lineWidth = w; x.strokeStyle = '#ffd24d'; x.stroke(); }, {border: 7, px: 2.4});

// eyes, brows and the small true mouth, drawn onto the head card
function face(x, p) {
  const open = 1 - .95 * p.blink, q = p.smile;
  for (const k of [-1, 1]) {
    const X = CX + k * 92, Y = 652, hh = 41 * open * (1 - .2 * p.sink), ww = 47;
    if (open < .2) line(x, 9, INK, [X - ww, Y - 2], [X, Y + 12], [X + ww, Y - 2]);
    else {
      x.save(); x.beginPath(); x.ellipse(X, Y, ww, hh, 0, 0, 7); x.fillStyle = '#fffdf6'; x.fill(); x.clip();
      const gx = X + mix(-9, 13, p.gaze), gy = Y + mix(-2, 15, p.gaze); dot(x, gx, gy, 27, '#5a2f1f', 4); dot(x, gx, gy, 14, '#1d0f0d'); dot(x, gx - 9, gy - 11, 8, '#fff'); x.fillStyle = '#b97a55'; const lid = mix(.34, .1, q); x.fillRect(X - 60, Y - hh - 4, 120, hh * 2 * lid + 4); x.restore();
      x.beginPath(); x.ellipse(X, Y, ww, hh, 0, 0, 7); sh(x, null, 5); const yl = Y - hh + hh * 2 * lid, half = ww * Math.sqrt(Math.max(.1, 1 - ((yl - Y) / hh) ** 2)); line(x, 10, INK, [X - half - 3, yl + 1], [X, yl - 3], [X + half + 3, yl + 1]); line(x, 6, INK, [X + k * (half - 4), yl + 2], [X + k * (half + 9), yl - 2], [X + k * (half + 15), yl - 11]);
    }
    const up = mix(18, 34, p.worry), by = 574 - 12 * q; line(x, 14, INK, [X - k * 44, by - up], [X - k * 4, by - up * .45], [X + k * 48, by + 12]);
    if (q < .5) line(x, 4, '#a9684a', [X - 26, Y + 58], [X, Y + 63 + 3 * p.sink], [X + 26, Y + 58]);
  }
  line(x, 7, '#8e5136', [534, 706], [520, 748], [546, 756], [562, 748]);
  const wob = 2 * Math.sin(p.breath * 2) * p.sink; line(x, 9, '#7a2b30', [496, 850 + wob], [540, mix(836, 829, p.sink)], [584, 850 - wob]); line(x, 5, '#a0603f', [522, 880], [540, 884], [558, 880]);
}

export async function setup(canvas) {
  const R = new THREE.WebGLRenderer({canvas, antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance'});
  R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.toneMapping = THREE.NeutralToneMapping; R.toneMappingExposure = 1.06;
  const S = new THREE.Scene(), cam = new THREE.PerspectiveCamera(27, W / H, .02, 12), post = makePost(R, S, cam, W, H);
  const pm = new THREE.PMREMGenerator(R); S.environment = pm.fromScene(new RoomEnvironment(), .04).texture; S.environmentIntensity = .15; S.background = new THREE.Color('#1c1424');

  // the real room: walnut desk, dark wall, a few warm lights far out of focus
  const tl = new THREE.TextureLoader(), wood = async n => { const t = await tl.loadAsync(`/core/assets/polyhaven/walnut_${n}.jpg`); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2.2, 1.4); t.anisotropy = 12; return t; };
  const [d, n, r] = await Promise.all(['diff', 'nor', 'rough'].map(wood)); d.colorSpace = THREE.SRGBColorSpace;
  const desk = new THREE.Mesh(new THREE.BoxGeometry(3, .04, 2.2), new THREE.MeshStandardMaterial({map: d, normalMap: n, roughnessMap: r, color: '#c9a88a'})); desk.position.set(0, -.02, .2); desk.receiveShadow = true; S.add(desk);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(6, 4), new THREE.MeshBasicMaterial({color: '#33243c'})); wall.position.set(0, 1, -1.8); S.add(wall);
  [[-.33, .92, '#ffb05e', .07], [.2, 1.02, '#ff8a5a', .055], [.42, .84, '#ffd08a', .08], [-.12, 1.1, '#c06aa0', .06]].forEach(([x, y, c, s]) => { const m = new THREE.Mesh(new THREE.CircleGeometry(s, 40), new THREE.MeshBasicMaterial({color: c})); m.position.set(x, y, -1.75); S.add(m); });

  // the book, already open
  const plain = col => { const c = cv(8, 8), x = c.getContext('2d'); x.fillStyle = col; x.fillRect(0, 0, 8, 8); return c; }, book = makeBook({c: plain('#1f5566'), m: plain('rgb(0,235,0)')});
  book.root.scale.setScalar(BS); book.setOpen(Math.PI / 2); book.groundMat.map = texOf(deskPage()); book.backMat.map = texOf(sky()); S.add(book.root);
  const page = new THREE.Group(); page.position.y = PG * BS + .0005; S.add(page);
  const stand = (item, x, z, lean = 0) => { const g = new THREE.Group(); g.add(cutMesh(item)); g.position.set(x, 0, z); g.rotation.x = lean; page.add(g); return g; };
  stand(city(), 0, .03); stand(windowFrame(), 0, .075); const cl = stand(curtain(-1), -.008, .1), cr = stand(curtain(1), .178, .1);
  const hb = stand(hairBack(), 0, .158), body = stand(bodyCard(), 0, .166);
  // head: hinged at the neck, its art redrawn when the face changes
  const neckY = (FLOOR - 960) * U, head = new THREE.Group(); head.position.set(0, neckY, .176); page.add(head);
  const base = headCard(), live = cv(base.c.width, base.c.height), lx = live.getContext('2d'), hm = cutMesh({...base, c: live}); hm.position.y = -neckY; head.add(hm); let last = '';
  // smile: turns round its right-hand tape, then falls
  const sm = smileCard(), PIV = [664, 796], hang = new THREE.Group(), smile = cutMesh(sm); smile.position.set(-(PIV[0] - CX) * U, -(FLOOR - PIV[1]) * U, 0); hang.add(smile); page.add(hang);

  const lid = lidCard(), laptop = new THREE.Group(); laptop.position.set(-.08, .001, .28); laptop.rotation.y = .34; laptop.scale.setScalar(1.12); page.add(laptop);
  const lm = cutMesh({...lid, ax: .5, ay: 1}); lm.rotation.x = .2; laptop.add(lm); const deck = cutMesh({...lid, ax: .5, ay: 1}); deck.rotation.x = -Math.PI / 2; deck.position.y = .0012; laptop.add(deck);
  const phone = new THREE.Group(); phone.position.set(.07, .001, .3); page.add(phone); const dim = cutMesh({...phoneCard(0), ax: .5, ay: 1}), lit = cutMesh({...phoneCard(1), ax: .5, ay: 1}); lit.position.z = .0004; const tilt = new THREE.Group(); tilt.rotation.x = -.5; tilt.add(dim, lit); phone.add(tilt); phone.scale.setScalar(.74);
  lit.userData.front.material.emissive = new THREE.Color('#fff'); lit.userData.front.material.emissiveMap = lit.userData.tex;
  const arcs = [[52, 13], [88, 14], [124, 15]].map(([q, w], i) => { const it = arcCard(q, w), m = cutMesh({...it, ax: .5, ay: (q + 30) / (q + 60)}); m.position.set(0, .079, .001 + i * .0008); tilt.add(m); return m; });

  // the one real thing in the picture: her tea, gone cold
  const tea = (await new GLTFLoader().loadAsync('/core/assets/polyhaven/tea_set_01/tea_set_01.gltf')).scene, cup = new THREE.Group(); tea.updateMatrixWorld(true);
  for (const name of ['tea_set_01_cup_small_01', 'tea_set_01_saucer_circular_04']) { const o = tea.getObjectByName(name), b = new THREE.Box3().setFromObject(o), c = b.getCenter(new THREE.Vector3()), g = new THREE.Group(); o.traverse(q => { if (q.isMesh) q.castShadow = q.receiveShadow = true; }); g.attach(o); o.position.sub(new THREE.Vector3(c.x, b.min.y, c.z)); if (name.includes('cup')) { g.position.y = .006; cup.userData.size = b.getSize(new THREE.Vector3()); } cup.add(g); }
  const cs = cup.userData.size; window.CUP = [cs.x, cs.y, cs.z]; const k = .056 / Math.max(cs.x, cs.z); cup.scale.setScalar(k); cup.position.set(.004, 0, .318); cup.rotation.y = 1.15; page.add(cup);
  const film = cv(256, 256), fx = film.getContext('2d'); fx.fillStyle = '#9a6238'; fx.fillRect(0, 0, 256, 256); for (const [a, b, w, h, c] of [[118, 120, 98, 82, '#b98556'], [100, 110, 62, 44, '#c99a6b'], [165, 160, 40, 26, '#c4925f']]) dot(fx, a, b, w, c, 0, h); for (let i = 0; i < 5; i++) line(fx, 3, '#8a5430', [40 + i * 12, 80 + i * 26], [120, 70 + i * 30], [205 - i * 8, 90 + i * 24]); fx.beginPath(); fx.arc(128, 128, 122, 0, 7); fx.lineWidth = 9; fx.strokeStyle = '#6f4226'; fx.stroke();
  const tm = new THREE.Mesh(new THREE.CircleGeometry(1, 48), new THREE.MeshStandardMaterial({map: texOf(film), roughness: .55})); tm.rotation.x = -Math.PI / 2; const inner = Math.min(cs.x, cs.z) / 2; tm.scale.setScalar(inner * .86); tm.position.y = .006 + cs.y * .84; tm.receiveShadow = true; cup.add(tm);

  // light: dusk lamp from the right, cool laptop light on her, a little blue fill
  const key = new THREE.SpotLight('#ffc794', 3.5, 4, .5, .6, 2); key.position.set(.62, .62, .72); key.target.position.set(0, .12, .12); key.castShadow = true; key.shadow.mapSize.set(4096, 4096); key.shadow.bias = -.0001; key.shadow.normalBias = .0004; key.shadow.radius = 5; key.shadow.camera.near = .2; key.shadow.camera.far = 3; S.add(key, key.target);
  const cool = new THREE.PointLight('#7fb0ff', .085, .9, 2); cool.position.set(-.13, .15, .3); S.add(cool); const blue = new THREE.DirectionalLight('#8f8cff', .5); blue.position.set(-1, .8, 1); S.add(blue);
  const pglow = new THREE.PointLight('#6fb0ff', 0, .3, 2); pglow.position.set(.075, .07, .4); S.add(pglow);

  return t => {
    const p = perf(t), code = [p.blink, p.gaze, p.sink, p.worry, p.smile].map(v => Math.round(v * 30)).join();
    if (code !== last) { last = code; lx.setTransform(1, 0, 0, 1, 0, 0); lx.clearRect(0, 0, live.width, live.height); lx.drawImage(base.c, 0, 0); lx.scale(base.px, base.px); lx.translate(-base.x0, -base.y0); face(lx, p); hm.userData.tex.needsUpdate = true; }
    const lean = mix(.045, -.04, p.sink); head.rotation.z = lean; head.position.y = neckY - .0032 * p.sink + .0003 * p.breath; body.position.y = hb.position.y = -.0018 * p.sink; body.rotation.x = hb.rotation.x = .004 * p.breath + .02 * p.sink; head.rotation.x = .012 * p.sink; cl.rotation.z = .004 * Math.sin(t * 1.4); cr.rotation.z = -.004 * Math.sin(t * 1.4 + 1);
    // the left tape lets go, the smile swings, then drops onto the desk
    const a = lean, dx = (PIV[0] - CX) * U, dy = (960 - PIV[1]) * U, on = [Math.cos(a) * dx - Math.sin(a) * dy, head.position.y + Math.sin(a) * dx + Math.cos(a) * dy];
    const swing = t > 1.1 ? 1.35 * spring(t - 1.1, 11, .28) : 0, fall = clamp((t - 1.56) / .36), g = fall * fall, land = [.046, .021], rest = t > 1.92 ? 1 - Math.exp(-(t - 1.92) * 9) * Math.abs(Math.cos((t - 1.92) * 16)) : 0;
    hang.position.set(mix(on[0], land[0], fall), mix(on[1], land[1], g) + (t > 1.92 ? .008 * (1 - rest) : 0), mix(.1795, .222, fall)); hang.rotation.set(mix(0, -.62, g), .25 * Math.sin(fall * Math.PI) - .05 * p.strain * Math.sin(t * 40), a + mix(swing, .12, g) + .035 * p.strain * Math.sin(t * 46), 'YXZ');
    phone.rotation.set(0, -.2, .045 * p.buzz); lit.userData.front.material.emissiveIntensity = .55 * p.pulse; lit.visible = p.pulse > .05; pglow.intensity = .012 * p.pulse;
    arcs.forEach((m, i) => { const s = p.ring * back(clamp(((t * 2.2 - i * .16) % 1 + 1) % 1 * 3.2), 2.2) * (1 - ss(.82, 1, ((t * 2.2 - i * .16) % 1 + 1) % 1)); m.visible = s > .03; m.scale.setScalar(Math.max(.001, s)); });
    cam.position.set(mix(.012, .006, p.push), .285, mix(1.03, .99, p.push)); cam.lookAt(0, .152, .15);
    post.dof.focus = cam.position.distanceTo(new THREE.Vector3(0, .19, .18)); post.dof.aper = 17; post.dof.maxCoc = 22; post.bloom.strength = .12; post.vig.uniforms.amt.value = .4;
    S.updateMatrixWorld(true); post.composer.render();
  };
}
