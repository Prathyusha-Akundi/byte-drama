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
export function person({cloth, skin, hair, length, wave}) {
  const g = new T.Group(), mc = g.cloth = M(cloth), ms = skinMat(skin);
  const profile = new T.SplineCurve(BODY.map(p => new T.Vector2(...p))).getPoints(40);
  add(g, new T.LatheGeometry(profile, 40), mc).scale.z = .74;
  add(g, new T.CylinderGeometry(.047, .06, .13, 20), ms, 0, 1.46, 0);
  add(g, new T.TorusGeometry(.064, .012, 12, 40), mc, 0, 1.437, 0).rotation.x = Math.PI / 2;
  g.H = new T.Group(); g.H.position.y = 1.475; g.add(g.H);
  g.face = makeFace(g.H, skin);
  makeHair(g.H, hair, length, wave);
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

  const calm = new T.Color(skin), red = new T.Color('#b8443a');
  // open: eyelids, raise/slant: brows, curve: smile, gx/gy: gaze, flush: anger red, wid: mouth width, say: 0..1 speaking
  return ({open = 1, raise = 0, slant = 0, curve = .35, gx = 0, gy = 0, flush = 0, wid = 1, grit = false, say = 0} = {}) => {
    eyes.forEach(o => { o.e.scale.y = Math.max(.08, open); o.pupil.position.set(gx * .007, gy * .006, .0055); o.glint.position.set(gx * .007 + .004, gy * .006 + .005, .0115); });
    brows.forEach(m => { const y = .047 + raise * .016; m.position.set(m.k * .044, .12 + y, front(.044, y) + .002); m.rotation.set(0, m.k * .35, Math.PI / 2 + m.k * slant * .5); });
    const P = [];
    for (let i = 0; i <= 10; i++) { const u = i / 5 - 1, x = u * .026 * wid, y = -.074 + curve * .012 * (u * u - .4); P.push([x, .12 + y, front(x, y) + .0015]); }
    lips.geometry.dispose(); lips.geometry = tube(P, .0036, 24);
    teeth.visible = grit; mouth.visible = say > .15; lips.visible = !grit && !mouth.visible; mouth.scale.y = Math.max(.1, say);
    ms.color.copy(calm).lerp(red, flush * .55);
  };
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
  for (const k of [-1, 1]) for (let q = 0; q < 4; q++) {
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
