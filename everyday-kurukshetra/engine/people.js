// The one character model (rule 12). Units are metres, feet at y 0, facing +z.
import {T, L, V, M, add, tube, ss, mix} from './stage.js';

export const LEAD = {cloth: '#a32b28', skin: '#b57a58', hair: '#1c1110', length: .52, wave: 1};
const skinMat = c => M(c, {roughness: .6});
export const blink = t => (t * .37 + .5) % 1 < .03 ? .1 : 1;
// face options between a and b
export const blend = (a, b, k) => Object.fromEntries(['open', 'raise', 'slant', 'curve', 'gx', 'gy', 'flush', 'wid'].map(n => {
  const d = {open: 1, wid: 1}[n] ?? 0; return [n, mix(a[n] ?? d, b[n] ?? d, k)];
}));
// mouth movement while any of the named lines is spoken
export const talk = (t, ...names) => names.some(n => t > L[n].a && t < L[n].b) ? .35 + .65 * Math.abs(Math.sin(t * 13)) : 0;

const BODY = [[0, .40], [.27, .42], [.26, .55], [.19, .92], [.225, 1.17], [.2, 1.33], [.075, 1.42], [.055, 1.5]];  // seated

// returns a group with: H (head), face(options), R / L (arms, see arm()), cloth (the outfit's material)
export function person({cloth, skin, hair, length, wave, swept}) {
  const g = new T.Group(), mc = g.cloth = M(cloth), ms = skinMat(skin);
  const profile = new T.SplineCurve(BODY.map(p => new T.Vector2(...p))).getPoints(40);
  add(g, new T.LatheGeometry(profile, 40), mc).scale.z = .74;
  add(g, new T.CylinderGeometry(.047, .06, .13, 20), ms, 0, 1.46, 0);
  add(g, new T.TorusGeometry(.064, .012, 12, 40), mc, 0, 1.437, 0).rotation.x = Math.PI / 2;
  g.H = new T.Group(); g.H.position.y = 1.475; g.add(g.H);
  g.face = makeFace(g.H, skin);
  if (swept) shortHair(g.H, hair, swept); else makeHair(g.H, hair, length, wave);
  g.R = arm(g, 1, mc, ms); g.L = arm(g, -1, mc, ms);
  return g;
}

function makeFace(H, skin) {
  const ms = skinMat(skin), gloss = (c, o = {}) => M(c, {roughness: .35, ...o});
  const dark = gloss('#1a0f0d'), white = gloss('#f3ece4');
  add(H, new T.SphereGeometry(.128, 36, 28), ms, 0, .12, 0).scale.set(.88, 1.16, .98);
  add(H, new T.SphereGeometry(.0135, 18, 14), ms, 0, .098, .128).scale.set(.85, 1.25, .95);
  const front = (x, y) => .125 * Math.sqrt(Math.max(.02, 1 - (x / .1126) ** 2 - (y / .1485) ** 2));  // z of the face surface
  const eyes = [-1, 1].map(k => {
    const e = new T.Group(); e.position.set(k * .042, .135, front(.042, .015) - .004); e.rotation.y = k * .33; H.add(e);
    add(e, new T.SphereGeometry(.0205, 24, 18), white, 0, 0, 0, false).scale.set(1, .72, .45);
    const pupil = add(e, new T.SphereGeometry(.0118, 20, 16), dark, 0, 0, 0, false); pupil.scale.set(1, 1.05, .5);
    const glint = add(e, new T.SphereGeometry(.0028, 8, 8), new T.MeshBasicMaterial({color: '#fff'}), 0, 0, 0, false);
    add(e, new T.TorusGeometry(.0205, .0021, 8, 22, Math.PI), dark, 0, 0, .004, false).scale.set(1, .72, 1);
    return {e, pupil, glint};
  });
  const brows = [-1, 1].map(k => Object.assign(add(H, new T.CapsuleGeometry(.0036, .032, 6, 12), dark, 0, 0, 0, false), {k}));
  const lips = add(H, new T.BufferGeometry(), gloss('#8a3a36', {roughness: .5}), 0, 0, 0, false);
  // gritted teeth
  const teeth = new T.Group(), line = M('#5a2a20'); teeth.position.set(0, .048, .1165); H.add(teeth);
  add(teeth, new T.SphereGeometry(1, 24, 16), M('#6a1a18'), 0, 0, -.006, false).scale.set(.034, .0165, .012);
  add(teeth, new T.SphereGeometry(1, 24, 16), M('#fff6ea', {roughness: .3, emissive: '#806a5a', emissiveIntensity: .35}), 0, 0, 0, false).scale.set(.029, .0115, .011);
  for (let i = -3; i <= 3; i++) add(teeth, new T.BoxGeometry(.0011, .02, .004), line, i * .0075, 0, .0095 - Math.abs(i) * .0011, false);
  add(teeth, new T.BoxGeometry(.052, .0014, .004), line, 0, 0, .0088, false);

  // open mouth, for speaking
  const mouth = new T.Group(); mouth.position.set(0, .05, .1165); H.add(mouth);
  add(mouth, new T.SphereGeometry(1, 24, 16), gloss('#8a3a36'), 0, 0, 0, false).scale.set(.024, .017, .009);
  add(mouth, new T.SphereGeometry(1, 24, 16), M('#3a0f10'), 0, 0, .003, false).scale.set(.018, .0115, .009);

  // laughing mouth: open, smile-shaped, upper teeth showing
  const joy = new T.Group(), bowl = (r, h, d, m, y, z) => add(joy, new T.SphereGeometry(1, 32, 16, 0, 7, Math.PI / 2, Math.PI / 2), m, 0, y, z, false).scale.set(r, h, d); joy.position.set(0, .066, .1125); H.add(joy);
  bowl(.037, .036, .014, gloss('#8a3a36'), .0025, 0); bowl(.0325, .031, .0145, M('#4a1213'), 0, .0015); bowl(.029, .0085, .0155, M('#fff6ea', {roughness: .3}), -.0005, .002);

  const calm = new T.Color(skin), red = new T.Color('#b8443a');
  // open: eyelids, raise/slant: brows, curve: smile, gx/gy: gaze, flush: anger red, wid: mouth width, say: 0..1 speaking, laugh: 0..1 opens a laughing mouth
  return ({open = 1, raise = 0, slant = 0, curve = .35, gx = 0, gy = 0, flush = 0, wid = 1, grit = false, say = 0, laugh = 0} = {}) => {
    eyes.forEach(o => { o.e.scale.y = Math.max(.08, open); o.pupil.position.set(gx * .007, gy * .006, .0055); o.glint.position.set(gx * .007 + .004, gy * .006 + .005, .0115); });
    brows.forEach(m => { const y = .047 + raise * .016; m.position.set(m.k * .044, .12 + y, front(.044, y) + .002); m.rotation.set(0, m.k * .35, Math.PI / 2 + m.k * slant * .5); });
    const P = [];
    for (let i = 0; i <= 10; i++) { const u = i / 5 - 1, x = u * .026 * wid, y = -.074 + curve * .012 * (u * u - .4); P.push([x, .12 + y, front(x, y) + .0015]); }
    lips.geometry.dispose(); lips.geometry = tube(P, .0036, 24);
    teeth.visible = grit; mouth.visible = say > .15; lips.visible = !grit && !mouth.visible; mouth.scale.y = Math.max(.1, say); joy.visible = laugh > 0; joy.scale.y = Math.max(.1, laugh); if (joy.visible) mouth.visible = lips.visible = false;
    ms.color.copy(calm).lerp(red, flush * .55);
  };
}

// short hair without a parting, brushed up and back towards one side (1 or -1)
function shortHair(H, color, side) {
  const NA = 300, NV = 120, geo = new T.PlaneGeometry(1, 1, NA, NV), p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const a = p.getX(i) * 2 * Math.PI, v = .5 - p.getY(i), f = Math.cos(a), x = Math.sin(a);  // f: 1 at the face, -1 at the back
    const edge = f > .5 ? mix(.108, .2 + .008 * x * side, ss(.5, .74, f)) : f > 0 ? mix(.085, .108, ss(0, .5, f)) : mix(.085, -.005, ss(0, -.7, f));  // where the hair ends
    const low = Math.acos(Math.max(-1, Math.min(1, (edge - .12) / .15))), th = v * low, up = Math.cos(th), r = Math.sin(th);
    const dx = r * x, dz = r * f, lift = Math.sqrt(1 - Math.min(1, v) ** 6), top = ss(.25, .95, up);
    const strand = .0024 * Math.sin(48 * (dx - .5 * side * dz)) * lift;
    const thick = .004 + lift * (.012 + .02 * top + .016 * top * ss(-.2, .7, dz) + .007 * top * dx * side) + strand;
    p.setXYZ(i, dx * (.112 + thick), .12 + up * (.15 + thick), dz * (.119 + thick) - .003);
  }
  geo.computeVertexNormals(); add(H, geo, M(color, {roughness: .6, side: T.DoubleSide})).frustumCulled = false;
}
function makeHair(H, color, length, wave) {
  const cap = add(H, new T.SphereGeometry(.133, 40, 26, 0, 7, 0, 1.42), M(color, {roughness: .7}), 0, .13, -.012);
  cap.scale.set(.94, 1.18, 1); cap.rotation.x = -.98;
  // one sheet around the back and sides
  const NA = 96, NV = 40, geo = new T.BufferGeometry(), pos = new Float32Array((NA + 1) * (NV + 1) * 3), index = [];
  for (let i = 0; i < NV; i++) for (let j = 0; j < NA; j++) { const a = i * (NA + 1) + j; index.push(a, a + NA + 1, a + 1, a + 1, a + NA + 1, a + NA + 2); }
  geo.setAttribute('position', new T.BufferAttribute(pos, 3)); geo.setIndex(index);
  const mat = M(color, {roughness: .62, side: T.DoubleSide});
  add(H, geo, mat).frustumCulled = false;
  // front locks: four tapered tubes on each side of the face
  if (length > 0) for (const k of [-1, 1]) for (let q = 0; q < 4; q++) {  // length 0 or less: short hair
    const l = length * (.78 + .07 * q), a = q * .013;
    const curve = new T.CatmullRomCurve3([V(k * (.1 - a * .3), .2 - a, .052 - a), V(k * (.119 + a * .2), .1, .05 - a), V(k * (.122 + a * .5), -.02, .045 - a * .6),
      V(k * (.125 - a * .5 + .008 * wave), -.13, .158 - a * .3), V(k * (.118 - a - .01 * wave), -.13 - l * .35, .203 - a * .2), V(k * (.112 - a * .8 + .012 * wave), -.13 - l * .7, .2 - a * .2)]);
    const lock = new T.TubeGeometry(curve, 40, .0125, 8), p = lock.attributes.position;
    for (let i = 0; i <= 40; i++) {
      const c = curve.getPointAt(i / 40), w = .35 + .75 * Math.sin(Math.PI * Math.min(1, .12 + i / 40 * .86));
      for (let n = i * 9; n < i * 9 + 9; n++) p.setXYZ(n, mix(c.x, p.getX(n), w), mix(c.y, p.getY(n), w), mix(c.z, p.getZ(n), w));
    }
    lock.computeVertexNormals(); add(H, lock, mat);
  }
  for (let i = 0; i <= NV; i++) {
    const v = i / NV, y = .288 - v ** 1.15 * (.288 + length * .9), fall = Math.max(0, .02 - y);
    const half = y > .17 ? mix(2.5, 3.14, ss(.17, .262, y)) : y > .06 ? mix(2.02, 2.5, ss(.06, .17, y)) : mix(1.35, 2.02, ss(-.3, .06, y));
    const e = y > .12 ? Math.sqrt(Math.max(.0005, 1 - ((y - .12) / .1685) ** 2)) : 1, taper = 1 - .35 * ss(.75, 1, v);
    for (let j = 0; j <= NA; j++) {
      const a = (j / NA * 2 - 1) * half, strand = (.0042 * Math.sin(j * 2.35) + .003 * Math.sin(j * 5.1 + y * 9)) * Math.min(1, e * 1.3);
      const r = (.137 * e + strand) * (1 + fall * .35) * (fall > 0 ? taper : 1), n = (i * (NA + 1) + j) * 3;
      pos[n] = Math.sin(a) * r * .97 + wave * .012 * Math.sin(y * 38 + j * .35) * Math.min(1, fall * 6);
      pos[n + 1] = y + .02 * ss(.85, 1, v) * Math.sin(j * 1.9);
      pos[n + 2] = -Math.cos(a) * r * 1.08 - Math.min(.115, fall * .95) - .004;
    }
  }
  geo.computeVertexNormals();
}

// Four fingers and a thumb. +y points to the fingertips, +z is the back of the hand; k = 1 for +x side.
function hand(mat, k) {
  const g = new T.Group();
  add(g, new T.SphereGeometry(1, 24, 18), mat, 0, .038, 0).scale.set(.034, .046, .017);
  for (let i = 0; i < 4; i++) {
    const x = (i - 1.5) * .0165, l = [.05, .06, .056, .042][k > 0 ? i : 3 - i];
    add(g, tube([[x * .9, .06, 0], [x * 1.1, .078 + l * .4, .001], [x * 1.12, .076 + l, -.012]], .0088), mat);
    add(g, new T.SphereGeometry(.0088, 12, 10), mat, x * 1.12, .076 + l, -.012);
  }
  add(g, tube([[-k * .02, .018, -.004], [-k * .042, .042, -.012], [-k * .046, .072, -.02]], .0105), mat);
  add(g, new T.SphereGeometry(.0105, 12, 10), mat, -k * .046, .072, -.02);
  return g;
}

// Two-bone arm. Call it with the wrist position; aim = direction of the fingers, back = way the back of the hand faces.
function arm(g, k, cloth, skin) {
  const upper = add(g, new T.CylinderGeometry(.043, .055, 1, 24), cloth), fore = add(g, new T.CylinderGeometry(.027, .038, 1, 24), skin);
  const shoulder = add(g, new T.SphereGeometry(.0555, 24, 18), cloth), elbow = add(g, new T.SphereGeometry(.0432, 24, 18), cloth);
  const wrist = add(g, new T.SphereGeometry(.0275, 20, 16), skin), h = hand(skin, k); g.add(h);
  const bone = (m, a, b) => { m.position.copy(a).lerp(b, .5); m.scale.y = a.distanceTo(b); m.quaternion.setFromUnitVectors(V(0, 1, 0), b.clone().sub(a).normalize()); };
  const move = (x, y, z, {out = .12, aim, back = V(k, 0, .3)} = {}) => {
    const A = V(k * .188, 1.3, 0), W = V(x, y, z), reach = .554, d = W.clone().sub(A);
    if (d.length() > reach) { d.setLength(reach); W.copy(A).add(d); }
    const n = d.clone().normalize(), pole = V(k * out * 4, -1, -.35); pole.addScaledVector(n, -pole.dot(n)).normalize();
    const E = A.clone().lerp(W, .5).addScaledVector(pole, Math.sqrt(Math.max(0, .0784 - d.lengthSq() / 4)));
    shoulder.position.copy(A); elbow.position.copy(E); wrist.position.copy(W); bone(upper, A, E); bone(fore, E, W);
    const Y = (aim || W.clone().sub(E)).clone().normalize(), Z = back.clone().addScaledVector(Y, -back.dot(Y)).normalize();
    h.position.copy(W); h.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(Y.clone().cross(Z), Y, Z));
  };
  move.hand = h;
  return move;
}

// ---------- things to wear, added to a person
export function saree(p, color, border) {  // drape from the right hip over the left shoulder and down the back
  const inner = [[-.2, .98, .09], [-.08, 1.13, .165], [.02, 1.28, .16], [.085, 1.41, .06], [.1, 1.4, -.06], [.1, 1.1, -.175], [.09, .5, -.23]], outer = [[-.21, .6, .17], [.04, .8, .225], [.17, 1.04, .175], [.225, 1.34, .075], [.225, 1.34, -.075], [.21, 1.1, -.15], [.24, .5, -.21]];
  const A = new T.CatmullRomCurve3(inner.map(q => V(...q))), Z = new T.CatmullRomCurve3(outer.map(q => V(...q)));
  const strip = (v0, v1, lift, mat) => {
    const geo = new T.PlaneGeometry(1, 1, 70, 24), q = geo.attributes.position;
    for (let i = 0; i < q.count; i++) {
      const v = mix(v0, v1, q.getY(i) + .5), at = A.getPoint(q.getX(i) + .5).lerp(Z.getPoint(q.getX(i) + .5), v), out = V(at.x * .4, .15, at.z).normalize();
      at.addScaledVector(out, .006 + lift + .005 * Math.sin(v * 30)); q.setXYZ(i, at.x, at.y, at.z);
    }
    geo.computeVertexNormals(); mat.side = T.DoubleSide; add(p, geo, mat);
  };
  strip(0, 1, 0, M(color)); strip(0, .07, .003, M(border)); strip(.93, 1, .003, M(border));
}
export function plaits(p, hair, ribbon) {
  const m = M(hair, {roughness: .7});
  for (const k of [-1, 1]) {
    for (let i = 0; i < 9; i++) { const u = i / 8, b = add(p.H, new T.SphereGeometry(1, 16, 12), m, k * (.118 + .03 * Math.sin(u * 2.4)), .06 - .27 * u, .03 + .075 * ss(.2, .7, u)); b.scale.set(.026 - .008 * u, .024, .025 - .008 * u); b.rotation.z = (i % 2 ? 1 : -1) * .35; }
    for (const s of [-1, 1]) add(p.H, new T.SphereGeometry(1, 14, 10), M(ribbon), k * .138 + s * .017, -.222, .118).scale.set(.018, .012, .009);
  }
}
export function ponytail(p, hair, band, petal) {  // high ponytail falling to one side, and a hairband with flowers
  const m = M(hair, {roughness: .62}), tail = new T.CatmullRomCurve3([V(-.05, .27, -.06), V(-.11, .325, -.07), V(-.17, .29, -.05), V(-.195, .19, -.03), V(-.182, .09, -.015), V(-.2, .03, -.01)]);
  const geo = new T.TubeGeometry(tail, 60, .042, 30), q = geo.attributes.position;
  for (let i = 0; i <= 60; i++) {
    const c = tail.getPointAt(i / 60), u = i / 60, w = (.35 + .75 * Math.sin(Math.PI * Math.min(1, .1 + u * .75))) * (1 - ss(.72, 1, u) * .97);
    for (let j = 0; j <= 30; j++) { const n = i * 31 + j, r = w * (1 + .07 * Math.sin(j / 30 * 2 * Math.PI * 9)); q.setXYZ(n, mix(c.x, q.getX(n), r), mix(c.y, q.getY(n), r), mix(c.z, q.getZ(n), r)); }
  }
  geo.computeVertexNormals(); add(p.H, geo, m); add(p.H, new T.SphereGeometry(.024, 18, 14), M(band), -.08, .306, -.066);
  const arc = [...Array(25)].map((_, i) => { const a = Math.PI * (i / 24 * 1.04 - .02); return [.134 * Math.cos(a), .115 + .184 * Math.sin(a), .035 * Math.sin(a) - .002]; });
  add(p.H, tube(arc, .0085, 60), M(band));
  for (const [i, r] of [[5, .017], [8, .023], [11, .017]]) {
    const g = new T.Group(); g.position.set(...arc[i]).add(V(arc[i][0] * .06, .004, .012)); g.lookAt(V(arc[i][0] * 2, .3, 1)); p.H.add(g);
    for (let k = 0; k < 5; k++) { const a = k * Math.PI * .4 + .3; add(g, new T.SphereGeometry(r * .62, 14, 10), M(petal), r * .8 * Math.cos(a), r * .8 * Math.sin(a), 0).scale.z = .45; }
    add(g, new T.SphereGeometry(r * .45, 14, 10), M('#ffcf3a'), 0, 0, r * .3);
  }
}
export function watch(p) {  // on her own left wrist, which is on the right of the picture
  const h = p.R.hand;
  add(h, new T.CylinderGeometry(.0305, .0305, .02, 28), M('#3a2a22'), 0, -.012, 0); add(h, new T.CylinderGeometry(.021, .021, .008, 28), M('#e0b860', {metalness: .6, roughness: .3}), 0, -.012, .031).rotation.x = Math.PI / 2;
  add(h, new T.CylinderGeometry(.017, .017, .009, 28), M('#fbf6ea', {roughness: .3}), 0, -.012, .0325).rotation.x = Math.PI / 2;
}
export function kurta(p, color) {  // front opening with buttons
  const at = [[1.425, .068], [1.39, .1], [1.34, .137], [1.28, .158], [1.2, .168], [1.12, .162]];
  add(p, tube(at.map(([y, z]) => [0, y, z - .004]), .0115, 40), M(color)).scale.x = 1.5;
  for (const [y, z] of at.slice(1, 5)) add(p, new T.SphereGeometry(.006, 12, 10), M('#f0d9a8', {roughness: .3}), 0, y, z + .008);
}
export function moustache(p, color) { for (const k of [-1, 1]) add(p.H, new T.CapsuleGeometry(.0068, .022, 6, 12), M(color), k * .015, .066, .1215).rotation.z = Math.PI / 2 - k * .3; }
export function child(p) { p.scale.setScalar(.7); p.H.scale.setScalar(1.34); }

// Close-up fist around an upright bar of radius r, with its forearm; k = 1 for the hand on the right. grip(0..1) closes it.
export function fist(skin, r, k) {
  const g = new T.Group(), m = skinMat(skin), nail = M('#e0b09a', {roughness: .35}), fingers = new T.Group(); g.add(fingers);
  const wrap = (y, r, from, to, drop) => [...Array(9)].map((_, i) => { const a = mix(from, to, i / 8); return [k * r * Math.cos(a), y - drop * i / 8, r * Math.sin(a)]; });
  add(g, new T.SphereGeometry(1, 28, 20), m, k * (r + .014), -.004, -.006).scale.set(.026, .047, .028);
  [.029, .0095, -.01, -.0285].forEach((y, i) => {
    const w = [.0098, .0102, .0098, .0086][i], end = [2.5, 2.65, 2.6, 2.4][i], p = wrap(y, r + .008, -.2, end, .003), tip = p[8];
    add(fingers, tube(p, w, 30), m); add(fingers, new T.SphereGeometry(w, 16, 12), m, ...tip); add(fingers, new T.SphereGeometry(w * 1.1, 16, 12), m, ...p[2]);
  });
  const p = wrap(.05, r + .014, -.1, 1.75, .012); add(fingers, tube(p, .0112, 30), m); add(fingers, new T.SphereGeometry(.0112, 16, 12), m, ...p[8]);
  add(fingers, new T.SphereGeometry(1, 14, 10), nail, p[8][0], p[8][1], p[8][2] + .0085).scale.set(.0085, .007, .0035);
  const from = V(k * (r + .02), -.008, -.008), to = V(k * (r + .3), -.09, -.05), arm = add(g, new T.CylinderGeometry(.036, .024, from.distanceTo(to), 28), m);
  arm.position.copy(from).lerp(to, .5); arm.quaternion.setFromUnitVectors(V(0, 1, 0), to.clone().sub(from).normalize());
  g.grip = q => { fingers.scale.set(mix(1.9, 1, q), 1, mix(1.5, 1, q)); };
  return g;
}

// Two-handed texting grip: palms at the sides, fingers behind, thumbs on the screen.
// Phone axes: +z screen, +y top. send: 0 = thumb over the keys, 1 = above Send; press: 0..1 pushes it down.
export function rig(y, phone, skin) {
  const g = new T.Group(), m = skinMat(skin), nail = M('#e0b09a', {roughness: .35}), W = .0625;
  y.add(g); g.add(phone); phone.scale.setScalar(.74);
  const thumbs = [-1, 1].map(k => {
    const palm = add(g, new T.SphereGeometry(1, 24, 18), m, k * (W + .013), -.062, -.012); palm.scale.set(.019, .041, .021); palm.rotation.z = k * .12;
    add(g, new T.SphereGeometry(1, 20, 16), m, k * (W + .017), -.094, -.008).scale.set(.021, .026, .021);
    for (let i = 0; i < 4; i++) {
      const yy = -.022 - .0205 * i, l = [.012, .006, .009, .018][i];
      add(g, tube([[k * (W + .014), yy - .004, -.008], [k * (W + .011), yy, -.024], [k * (W - .014), yy + .002, -.0305], [k * l, yy + .004, -.029]], .0092), m);
      add(g, new T.SphereGeometry(.0092, 12, 10), m, k * l, yy + .004, -.029); add(g, new T.SphereGeometry(.0098, 12, 10), m, k * (W + .012), yy - .002, -.012);
    }
    const t = new T.Group(); t.position.set(k * (W + .014), -.078, .004); g.add(t);
    add(t, tube([[0, 0, 0], [-k * .004, .02, .012], [-k * .018, .038, .014], [-k * .036, .046, .0105]], .0108), m);
    add(t, new T.SphereGeometry(.0108, 14, 12), m, -k * .036, .046, .0105);
    add(t, new T.SphereGeometry(1, 12, 10), nail, -k * .035, .047, .0185).scale.set(.0075, .006, .0035);
    return t;
  });
  const hold = (t, {typing = 0, send = 0, press = 0} = {}) => {
    g.position.set(.002 * Math.sin(t * 1.3), 1.25 + .003 * Math.sin(t * 1.7), .335);
    g.rotation.set(-.74, Math.PI, .012 * Math.sin(t * .9), 'YXZ'); g.updateMatrix();
    thumbs.forEach((q, i) => {
      const k = i ? 1 : -1, tap = typing * Math.max(0, Math.sin(t * 21 + i * Math.PI)), s = i ? send : 0;
      q.rotation.set(-.05 - .22 * tap - mix(0, .22, s) * (1 - press), 0, k * mix(.55 + .2 * typing * Math.sin(t * 6.1 + i * 2), 0, s));
      const w = V(k * (W + .024), -.122, -.012).applyMatrix4(g.matrix); (i ? y.L : y.R)(w.x, w.y, w.z, {out: .16});
    });
    y.R.hand.visible = y.L.hand.visible = false;  // the grip has its own fingers
  };
  hold.group = g;
  return hold;
}
