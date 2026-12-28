// Episode 3: the red dress, asked for twice. Everyone lives in one scene; each shot places who it needs.
import {T, L, B, M, V, ss, mix, ru, add, cam, look, halo, portrait, canvasTexture} from '/engine/stage.js';
import {LEAD, person, fist, blend, blink, talk} from '/engine/people.js';
import {dress, paperCup, dressingRoom, partyRoom} from '/engine/props.js';

const RED = '#c0282a', TEAL = '#1b7f81', GREY = '#77747c', PLAIN = '#a8927c';
const GUEST = {cloth: PLAIN, skin: '#c98f68', hair: '#4a2a1c', length: .1, wave: .4};

const S = new T.Scene(), c = cam();
const air = new T.HemisphereLight('#fff', '#8a6a5a', 1.3), key = portrait(S), wash = new T.PointLight('#fff', 0, 5, 1.2), warm = air.color.clone(), keyWarm = key.color.clone(); S.add(air, wash);
const others = new T.PointLight('#ffe2c4', 1.6, 3.5, 1.2); S.add(others);  // keeps the faces beside her bright
const HOME = dressingRoom([['#7d7488', -.95], [TEAL, -.72], ['#9a8a70', -.5], ['#6f7f78', .28], ['#8a6f6f', .5]]), PARTY = partyRoom(); S.add(HOME, PARTY);

const her = person(LEAD), guest = person(GUEST); S.add(her, guest);
for (const k of [-1, 1]) add(guest.H, new T.SphereGeometry(.017, 18, 14), M(TEAL, {roughness: .3, emissive: '#0a4a4c'}), k * .128, .045, .05);
const redDress = dress(M(RED)), tealDress = dress(M(TEAL)), cup = paperCup(); S.add(redDress, tealDress, cup); redDress.hanger.visible = tealDress.hanger.visible = false;

// the friend is the first of the crowd
const crowd = new T.Group(); S.add(crowd);
const people = [['#a08a58', '#a8714e', '#2a1a14', .34, 1], ['#6f6a80', '#8f5f44', '#15100f', .1, 0], ['#7f8a72', '#c08a66', '#3a241a', .42, 0], ['#8a7068', '#9a6848', '#1a1210', .1, .5], ['#6a7c86', '#b98060', '#241612', .25, 1]]
  .map(([cloth, skin, hair, length, wave]) => { const p = person({cloth, skin, hair, length, wave}); crowd.add(p); return p; });
const friend = people[0];
const RING = [[-.33, -.42, .06], [.34, -.4, .02], [-.1, -.72, .16], [.2, -.8, .2], [-.42, -.85, .2]];  // around her shoulders: x, z, extra height

// the worry bubble: a small crowd in front of a blue disc, inside a glassy rim
const disc = (stops, order) => { const m = new T.Sprite(new T.SpriteMaterial({transparent: true, depthWrite: false, map: canvasTexture(512, 512, x => {
  const g = x.createRadialGradient(256, 256, 0, 256, 256, 254); stops.forEach(s => g.addColorStop(...s)); x.fillStyle = g; x.fillRect(0, 0, 512, 512);
})})); m.renderOrder = order; S.add(m); return m; };
const inside = disc([[0, '#2f55a8'], [.93, '#16285e'], [.97, 'rgba(22,40,94,0)']], 0), rim = disc([[0, 'rgba(160,200,255,0)'], [.8, 'rgba(160,200,255,.06)'], [.94, 'rgba(200,225,255,.75)'], [1, 'rgba(200,225,255,0)']], 5);
const drops = [...Array(26)].map((_, i) => Object.assign(halo(S, '#6aa4ff', .08, 0, 0, 0, 0), {dir: V(Math.cos(i * .2417), Math.sin(i * .2417), ru(-.2, .4)).multiplyScalar(ru(.8, 1.4))}));
const petals = [...Array(44)].map((_, i) => Object.assign(add(S, new T.SphereGeometry(.021, 12, 8), M(i % 3 ? '#f08a24' : '#ffd05a')), {at: V(ru(-.5, .5), ru(0, 1), ru(-.3, .45))}));

const PANIC = {open: 1.25, raise: 1.1, slant: -1.1, grit: true};  // a smile that is all teeth, and worried eyes
const WORRY = {open: 1.05, raise: .7, slant: -1, curve: -.7};
const GLOW = {open: .8, raise: .5, curve: 1.8, wid: 1.4};
const HOPE = {open: 1.1, raise: 1, slant: -.3, curve: 1.1, wid: 1.15};
const FALLEN = {open: .72, raise: .5, slant: -1.1, curve: -1.1, gy: -.4};
const CALM = {open: .95, raise: .3, slant: -.1, curve: .5};
const SURE = {open: 1, raise: .35, slant: 0, curve: 1, wid: 1.15};
const FROWN = {open: .75, raise: -.5, slant: 1.2, curve: -1.3};
const BRIGHT = {open: 1, raise: .7, curve: 1.5, wid: 1.3};

// t = null: a frozen face
const face = (p, t, f, ...lines) => p.face({...f, open: (f.open ?? 1) * (t === null ? 1 : blink(t + p.id * .37)), say: t === null ? 0 : talk(t, ...lines)});
const place = (p, x, z, turn = 0, y = 0) => { p.visible = true; p.position.set(x, y, z); p.rotation.y = turn; p.H.rotation.set(0, 0, 0); };
const down = p => { p.R(.24, .82, .1, {aim: V(0, -1, .15)}); p.L(-.24, .82, .1, {aim: V(0, -1, .15)}); };
// arms thrown open (k = 1), or hands together in front (k = 0)
const open = (p, k) => { for (const [arm, s] of [[p.R, 1], [p.L, -1]]) arm(s * mix(.05, .3, k), mix(1.2, 1.74, k), mix(.27, .12, k), {out: mix(.12, .6, k), aim: V(s * mix(-.4, .4, k), 1, .1), back: V(s * (1 - k), .1, mix(.3, -1, k))}); };
function holdCup() { her.R(.1, 1.12, .27, {aim: V(-.75, .35, .5), back: V(.4, .1, 1)}); cup.visible = true; cup.position.set(.045, 1.175, .26).applyAxisAngle(V(0, 1, 0), her.rotation.y).add(her.position); }
function hug(d, lift = 0) {  // a dress in both of the guest's hands, held up against her
  d.visible = true; d.position.set(guest.position.x, 1.31 + lift + guest.position.y, guest.position.z + .23); d.rotation.y = guest.rotation.y;
  guest.R(.14, 1.22 + lift, .27, {aim: V(-.6, .7, .2), back: V(0, .2, 1)}); guest.L(-.14, 1.22 + lift, .27, {aim: V(.6, .7, .2), back: V(0, .2, 1)});
}

// Clears the stage and sets the light. tint: a colour washed over everything, k how strongly.
function stage(room, tint = '#fff', k = 0) {
  HOME.visible = room === HOME; PARTY.visible = room === PARTY; HOME.rail[1].visible = true;
  crowd.position.set(0, 0, 0); crowd.scale.setScalar(1);
  [guest, redDress, tealDress, cup, inside, rim, ...people, ...drops, ...petals].forEach(o => { o.visible = false; });
  const col = new T.Color(tint); HOME.wall.color.set('#c98f78').lerp(col, .8 * k); air.color.copy(warm).lerp(col, k); key.color.copy(keyWarm).lerp(col, .65 * k); air.intensity = room === PARTY ? 1.15 : 1.35; wash.color.copy(col); wash.intensity = 5 * k; wash.position.set(0, 2.1, -.7);
  others.position.set(.4, 1.75, .6); others.intensity = 2; S.background = new T.Color('#1a1220');
  place(her, 0, 0); down(her); her.cloth.color.set(GREY); guest.cloth.color.set(PLAIN);
}
function gather(t, mood, amount = 1) {  // the imagined party: frowning, or clapping
  people.forEach((p, i) => {
    const [x, z, h] = RING[i]; place(p, x * mix(1.7, 1, amount), z, -x * .7, h); p.H.rotation.z = .05 * Math.sin(t * 2 + i);
    if (mood === 'love') { const q = .035 + .06 * Math.abs(Math.sin(t * 11 + i)); p.position.y += .02 * Math.abs(Math.sin(t * 7 + i)); face(p, t, GLOW); p.R(q, 1.34, .27, {aim: V(-.15, 1, .1), back: V(1, 0, .3)}); p.L(-q, 1.34, .27, {aim: V(.15, 1, .1), back: V(-1, 0, .3)}); }
    else { face(p, t, {...FROWN, gx: -Math.sign(x) * .4, gy: -.3}); p.H.rotation.y = .1 * Math.sin(t * 1.5 + i); down(p); }
  });
}
function worry(t, x, y, z, k) {  // the same crowd, small, in a bubble; k grows it. Aim the camera first
  gather(t, 'no'); const s = .235 * k; crowd.scale.setScalar(s); crowd.position.set(x, y - 1.18 * s, z);
  [inside, rim].forEach((m, i) => { m.visible = true; const f = i ? .92 : 1.16; m.scale.setScalar(.44 * k * f); m.position.set(x, y, z).sub(c.position).multiplyScalar(f).add(c.position); });
}

// ---------- close-ups of hands
const G = new T.Scene(), gc = cam(30); G.background = new T.Color('#3a2430'); G.add(new T.HemisphereLight('#ffe9d4', '#6a4a50', 1.2)); portrait(G, 0);
add(G, new T.PlaneGeometry(3, 3), new T.MeshBasicMaterial({map: canvasTexture(256, 256, x => {
  x.fillStyle = '#6a4238'; x.fillRect(0, 0, 256, 256); x.filter = 'blur(16px)';
  [['#a8704a', 150, 40, 50], ['#8a5a60', 60, 110, 40], ['#c08858', 210, 150, 34], ['#4a5a68', 110, 200, 40]].forEach(([q, a, b, r]) => { x.fillStyle = q; x.beginPath(); x.arc(a, b, r, 0, 7); x.fill(); });
})}), 0, 0, -1, false);
const mine = fist(LEAD.skin, .02, -1), theirs = fist(GUEST.skin, .02, 1), squeeze = fist(LEAD.skin, .033, 1), crushed = paperCup(); G.add(mine, theirs, squeeze, crushed);
const NU = 60, NV = 40, cloth = add(G, new T.PlaneGeometry(1, 1, NU, NV), M(RED, {side: T.DoubleSide}));
// The dress between two hands. x0 / x1: where each end is; taut 0..1; free 0..1: her end has slipped out
function pull(x0, x1, taut, free) {
  const p = cloth.geometry.attributes.position;
  for (let i = 0; i < p.count; i++) {
    const u = (i % (NU + 1)) / NU, v = Math.floor(i / (NU + 1)) / NV, w = Math.sin(Math.PI * mix(u, .5 + u / 2, free)) ** .8, fold = Math.sin(v * 38 + Math.sin(u * 4) * 1.2) * mix(.022, .014, taut) * (.6 + .4 * Math.sin(v * 11 + 1));
    p.setXYZ(i, mix(x0, x1, u), .026 - v * .05 + w * (.012 * (1 - v) - mix(.2, .11, taut) * v) - (1 - taut) * .02 * w, fold * (.3 + w));
  }
  p.needsUpdate = true; cloth.geometry.computeVertexNormals();
}
function hands(t, {taut = 1, grip = 1, slip = 0, near = 0}) {
  squeeze.visible = crushed.visible = false; mine.visible = theirs.visible = cloth.visible = true;
  const shake = .0012 * Math.sin(t * 40) * taut * (1 - slip), away = .3 * slip;
  mine.position.set(-.06 + shake, 0, 0); mine.rotation.z = -.05 * taut; mine.grip(grip); theirs.position.set(.115 + .02 * taut + away, .005, 0);
  pull(-.06 + shake + away * 1.05, .115 + .02 * taut + away, taut, slip); look(gc, .01, .03, mix(.86, .6, near), mix(.01, -.03, near), -.02, 0);
}

// the friend walks in between them with open arms, then turns to one of them
function arrive(t, walk, turn, line) {
  others.position.set(.1, 1.8, .25); others.intensity = 3;
  place(friend, .04, mix(-1.9, -.7, walk), turn, .05 + .015 * Math.abs(Math.sin(t * 9)) * (1 - walk)); open(friend, 1 - ss(.35, .7, Math.abs(turn))); face(friend, t, {...BRIGHT, gx: Math.sign(turn) * .3}, line);
}

function asked(t, k, line) {  // the guest holds up the red dress and asks
  stage(HOME); place(guest, .2, -.42, -.15, .04); hug(redDress, .015 * Math.abs(Math.sin(t * 6))); guest.H.rotation.z = .1 * Math.sin(t * 3); face(guest, t, BRIGHT, line);
  face(her, t, {...PANIC, gx: .5 * ss(.3, .7, k)}); her.position.x = -.16; her.H.rotation.set(0, .06, -.04);
  look(c, -.02, 1.57, mix(1.62, 1.5, k), .02, 1.47, 0);
}

export const shots = {
  ask: () => ({s: S, c, f(t, k) { asked(t, k, 'ask'); }}),
  no: () => ({s: S, c, f(t, k) {
    stage(HOME, '#2f62ff', 1); gather(t, 'no', ss(0, .25, k)); face(her, t, {...WORRY, gx: .7 * Math.sin(t * 5)}); her.H.rotation.set(.07, .1 * Math.sin(t * 2.5), 0);
    look(c, 0, 1.68, mix(1.95, 1.65, k), 0, 1.5, 0);
  }}),
  cold: () => ({s: S, c, f(t, k) {  // the guest turns away and walks off
    const turn = ss(.05, .35, k), go = ss(.25, 1, k);
    stage(HOME, '#2f62ff', 1); her.position.x = -.13; face(her, t, {...WORRY, gx: .9, curve: -.9}); her.H.rotation.set(.03, .32 * turn, -.05);
    place(guest, mix(.2, .62, go), mix(-.35, -.6, go), 2.3 * turn, .012 * Math.abs(Math.sin(t * 9)) * go); down(guest); face(guest, t, FROWN);
    look(c, 0, 1.6, mix(1.9, 1.75, k), 0, 1.5, 0);
  }}),
  yes: () => ({s: S, c, f(t, k) {  // the guest adores her
    const near = ss(L.like.a - .3, L.like.a + .3, t);
    stage(HOME, '#ffb52e', 1); her.position.x = -.15; face(her, t, {...blend(HOPE, GLOW, near), gx: .6}); her.H.rotation.set(-.05, .2, .06 * Math.sin(t * 5) * near);
    place(guest, mix(.3, .2, near), mix(-.5, -.22, near), -.35, .03 * Math.abs(Math.sin(t * 7)) * near); guest.R(-.02, 1.2, .25, {aim: V(-.3, 1, .1), back: V(.2, 0, 1)}); guest.L(-.1, 1.2, .25, {aim: V(.3, 1, .1), back: V(-.2, 0, 1)}); guest.H.rotation.z = .12 * near; face(guest, t, {...GLOW, gx: -.6});
    look(c, .02, 1.58, mix(1.75, 1.6, k), .03, 1.5, 0);
  }}),
  praise: () => ({s: S, c, f(t) {  // then everyone does, and flowers fall
    const all = t >= L.heart.a - .04, q = t - L.heart.a;
    stage(HOME, '#ffb52e', 1); gather(t, 'love'); face(her, t, all ? {...GLOW, open: .55, curve: 2.1} : GLOW); her.H.rotation.set(all ? -.16 : -.06, .1 * Math.sin(t * 3.4), .08 * Math.sin(t * 2.6));
    if (all) petals.forEach((p, i) => { p.visible = true; p.position.set(p.at.x + .04 * Math.sin(t * 3 + i), 2.25 - (p.at.y + q * .42) % 1.15, p.at.z); p.scale.set(1, .35, .8); p.rotation.set(t * 3 + i, i, t * 2); });
    all ? look(c, 0, 1.42, mix(1.7, 2, ss(0, 2.2, q)), 0, 1.54, 0) : look(c, 0, 1.52, 1.45, 0, 1.53, 0);
  }}),
  give: () => ({s: S, c, f(t) {
    const close = t >= B.hold; this.s = close ? G : S; this.c = close ? gc : c;
    if (close) { hands(t, {taut: ss(B.hold, B.hold + .4, t), grip: 1 - ss(B.slip - .08, B.slip + .05, t), slip: ss(B.slip, B.slip + .28, t)}); return; }
    const said = t > L.give.a + .8; stage(HOME); place(guest, .2, -.42, -.15, .04); hug(redDress); face(guest, t, BRIGHT); face(her, t, {...PANIC, grit: said, gx: .3}, ...(said ? [] : ['give'])); her.position.x = -.16; her.H.rotation.set(.04 * Math.sin(t * 9), .15, .05);
    look(c, -.06, 1.56, 1.4, -.03, 1.48, 0);
  }}),
  party: () => ({s: S, c, f(t, k) {
    const walk = ss(L.praise.a - .8, L.praise.b - .6, t), hope = ss(L.praise.a - .3, L.praise.a + .2, t), past = ss(.62, .95, walk), lean = ss(L.praise.b - .3, L.thanks.a + .3, t);
    stage(PARTY); guest.cloth.color.set(RED); place(guest, .4, -.4, -.45, .02); face(guest, t, {...BRIGHT, gx: -.5}, 'thanks'); down(guest); guest.R(.12, 1.22, .24, {aim: V(-.6, .7, .2), back: V(0, .2, 1)});
    arrive(t, walk, mix(-.15, .75, past), 'praise');
    place(her, -.3 + .09 * lean, .05, .3); her.H.rotation.set(-.03, mix(.25, .4, past), -.13 * lean); face(her, t, {...blend(CALM, {...HOPE, gx: .7}, hope), curve: mix(.5, 1.4, hope)}); holdCup(); her.L(-.3, 1.2, .3, {aim: V(-.5, .4, .8), back: V(-.4, .2, -1)});
    t < L.thanks.a - .05 ? look(c, .03, 1.62, mix(2.45, 2.3, k), .04, 1.5, -.1) : look(c, -.12, 1.6, mix(1.75, 1.65, k), -.1, 1.52, -.1);
  }}),
  crush: () => ({s: S, c, f(t, k) {
    const close = t >= B.crumple; this.s = close ? G : S; this.c = close ? gc : c;
    if (close) {
      const q = ss(B.crumple + .02, B.crumple + .24, t); mine.visible = theirs.visible = cloth.visible = false; squeeze.visible = crushed.visible = true;
      crushed.position.set(0, .04, 0); crushed.crumple(q); squeeze.position.set(0, -.005, 0); squeeze.scale.set(1 - .16 * q, 1, 1 - .1 * q); look(gc, 0, .03, .46, .012, .005, 0); return;
    }
    stage(PARTY); guest.cloth.color.set(RED); place(guest, .33, -.7, -.7, .02); face(guest, t, BRIGHT); down(guest);
    her.position.x = -.03; holdCup(); her.H.rotation.set(.12 * ss(0, .4, k), .12, -.05); face(her, t, blend(HOPE, FALLEN, ss(0, .16, k))); look(c, 0, 1.58, 1.38, 0, 1.5, 0);
  }}),
  verse: () => ({s: S, c, f(t, k) {  // the gold daydream again: the people who loved her leave one by one
    const gone = B.leave.map(x => ss(x, x + .4, t)), left = 1 - gone.reduce((a, b) => a + b) / gone.length, look2 = Math.sin(t * 2.6) * (1 - ss(.8, 1, k));
    stage(HOME, '#ffb52e', left); air.intensity = .8 + .55 * left; gather(t, 'love'); crowd.position.y = -.08; people.forEach((p, i) => { p.visible = gone[i] < 1; });
    const i = gone.findIndex(g => g > 0 && g < 1); this.fade = i < 0 ? null : [people[i], 1 - gone[i]];
    face(her, t, {...blend(FALLEN, GLOW, ss(.45, .95, left)), gx: look2}); her.H.rotation.set(.1 * (1 - left), .3 * look2, 0);
    look(c, 0, 1.56, mix(2.05, 2.3, k), 0, 1.53, 0);
  }}),
  rewind: () => ({back: L.ask.a + 1.3}),
  again: () => ({s: S, c, f(t, k) { asked(t, .55 + .45 * k, 'again'); }}),
  fear: () => ({s: S, c, f(t, k) {
    const grow = ss(0, .35, k); look(c, 0, 1.58, mix(1.9, 1.8, k), 0, 1.54, 0); stage(HOME, '#4a6cff', .35 * grow); her.position.x = -.17; worry(t, .13, 1.83, -.05, mix(.05, 1, grow)); face(her, t, {...WORRY, gx: .8, gy: .5}); her.H.rotation.set(-.03, .22, -.04);
  }}),
  fake: () => ({s: S, c, f(t, k) {  // the big yes-smile, until she admits it isn't real
    const drop = ss(L.mean.a - .1, L.mean.a + .35, t);
    stage(HOME, '#ffb52e', .5 * (1 - drop)); face(her, t, drop < .3 ? {...PANIC, gx: .4} : blend(PANIC, {...FALLEN, gy: 0}, drop)); her.H.rotation.set(.1 * drop, .08, -.05 * (1 - drop));
    look(c, 0, 1.59, mix(1.3, 1.12, k), 0, 1.56, 0);
  }}),
  mirror: () => ({s: S, c, f(t, k) {  // what she had pictured: herself in the red dress. Then it drains away
    const lost = ss(L.happy.a - .1, L.happy.a + .5, t);
    stage(HOME, '#ffd9a0', .3 * (1 - lost)); her.cloth.color.set(RED).lerp(new T.Color(GREY), lost); her.rotation.y = .3 * Math.sin(t * 2.6) * (1 - lost); face(her, t, blend({...BRIGHT, gy: -.4}, FALLEN, lost)); her.H.rotation.set(.12, 0, .05 * (1 - lost));
    look(c, 0, 1.5, mix(2.1, 1.85, k), 0, 1.42, 0);
  }}),
  enough: () => ({s: G, c: gc, f(t, k) {  // the dress is pulled from her, until her fingers close
    const q = ss(.45, .8, k); hands(t, {taut: mix(.35, 1, ss(0, .4, k)), grip: mix(.35, 1, q), near: ss(.3, 1, k)});
  }}),
  breath: () => ({s: S, c, f(t, k) {  // the turn: her eyes lift
    stage(HOME, '#4a6cff', .2); const q = ss(.2, .8, k); her.position.y = .008 * q; her.H.rotation.set(mix(.12, -.02, q), .04, 0); face(her, null, blend({...WORRY, gy: -1, open: .6}, {...CALM, curve: .05}, q)); look(c, 0, 1.6, 1.02, 0, 1.585, 0);
  }}),
  stand: () => ({s: S, c, f(t, k) {  // her "No." bursts the crowd
    const q = (t - B.pop) / .4, free = ss(0, 1.2, q);
    look(c, 0, 1.58, mix(1.8, 1.65, k), 0, 1.54, 0); stage(HOME, '#4a6cff', .15 * (1 - free)); her.position.x = -.14 + .12 * free; face(her, t, blend({...CALM, curve: 0, raise: -.15, slant: .35, gx: .6, gy: .4}, SURE, free)); her.H.rotation.set(-.04, .15 * (1 - free), 0);
    if (q < 0) worry(t, .15, 1.84, -.08, 1);
    else if (q < 1) drops.forEach(d => { d.visible = true; d.position.set(.15, 1.84 - .12 * q * q, .05).addScaledVector(d.dir, .16 + .22 * ss(0, 1, q)); d.material.opacity = .9 * (1 - q); });
  }}),
  mind: () => ({s: S, c, f(t, k) {  // she tells the guest, chin up, one hand on her own dress
    stage(HOME); place(guest, .24, -.42, -.35, .04); hug(redDress, -.02); face(guest, t, {open: 1.1, raise: .8, curve: .5, gx: -.5});
    her.position.set(-.13, .03, .05); her.rotation.y = .22; her.H.rotation.set(-.07, .12, .03 * Math.sin(t * 2)); face(her, t, {...SURE, gx: .45}, 'mind'); her.R(-.02, 1.2, .25, {aim: V(.9, .5, .1), back: V(0, .1, 1)});
    look(c, -.02, 1.55, mix(1.62, 1.45, k), .01, 1.49, 0);
  }}),
  okay: () => ({s: S, c, f(t, k) {
    const take = ss(B.pick - .1, B.pick + .35, t), shrug = Math.exp(-(((t - L.okay.a - .55) / .3) ** 2));
    look(c, 0, 1.6, mix(1.85, 1.7, k), 0, 1.5, -.1); stage(HOME); her.visible = false; place(guest, .12, -.2, mix(-.1, .15, take), .025 * shrug); guest.H.rotation.z = .16 * shrug; face(guest, t, blend({open: 1.1, raise: 1, curve: .9}, BRIGHT, ss(.4, .7, k)), 'okay');
    for (const [arm, s] of [[guest.R, 1], [guest.L, -1]]) arm(s * mix(.24, .4, shrug), mix(.85, 1.2, shrug), .2, {aim: V(s * .7, .4, .5), back: V(0, -1, .2)});
    if (take > 0) { HOME.rail[1].visible = false; hug(tealDress, .36 * take - .3); }
  }}),
  end: () => ({s: S, c, f(t, k) {  // mirrors the first party
    const walk = ss(L.arrive.a - .4, L.arrive.a + .9, t), step = ss(B.aside, B.aside + .35, t), sure = ss(L.praised.a + .3, L.praised.a + .8, t), both = ss(L.thankyou.b, L.thankyou.b + .6, t), offer = step * (1 - sure);
    stage(PARTY); her.cloth.color.set(LEAD.cloth); guest.cloth.color.set(TEAL);
    place(guest, .4, -.4, -.45, .02); face(guest, t, {...GLOW, gx: -.5}); down(guest); guest.H.rotation.set(0, -.2 * both, .08 * both);
    arrive(t, walk, mix(.1, -.75, ss(L.praised.a - .3, L.praised.a + .3, t)), 'praised');
    place(her, -.23 - .09 * offer, .05, .3); her.H.rotation.set(-.03, mix(mix(-.2, .35, step), .1, sure) + .25 * both, .06 * sure);
    her.R(mix(.24, .3, offer), mix(.82, 1.12, offer), mix(.1, .3, offer), {aim: V(.7 * offer, offer - 1, .4), back: V(0, -.3, -1)});  // "after you"
    face(her, t, blend(blend(GLOW, {...BRIGHT, gx: .5}, step), {...GLOW, open: 1 - .15 * both, raise: 1, gx: .5}, sure), 'thankyou');
    if (t < L.thankyou.a - .1) { look(c, .03, 1.62, mix(2.45, 2.25, k), .04, 1.5, -.1); return; }
    friend.visible = false; others.position.set(.3, 1.8, .7); others.intensity = 1; her.position.x = -.15; guest.position.set(.19, .02, -.25); look(c, 0, 1.6, mix(1.9, 1.7, k), .01, 1.52, -.1);  // the two of them
  }}),
};

export function thumb() { shots.ask().f(.5, .5); look(c, 0, 1.62, 1.6, 0, 1.6, 0); return {s: S, c}; }
