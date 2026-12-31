// Episode 4: just 2 minutes. Each call opens on top of her report; the tea, the window light and the 20% show what it costs.
import {L, B, SHOTS, W, H, mix, ss, talk, blink} from '/everyday-kurukshetra/engine/anime.js';
import {airbrush} from '/style-test/cel-anime-80s/engine/cel.js';
import {room} from '/style-test/cel-anime-80s/main.js';
import {POLITE, FALL, BLUR, inside, soft} from '/style-test/character/head.js';
import {backdrop, LOOKS} from '/style-test/character/main.js';
import {wood, laptop, cup, phone} from '/style-test/character/desk.js';
import {reach, holdCup} from '/style-test/character/hands.js';
import {figure, box, callWindow, report, desktop, deskTop, cupTop, phoneTop} from '/style-test/character/screen.js';

const rooms = {}, view = light => rooms[light] ||= {room: room(light), wood: wood(light)};
const breathe = t => 2.4 * Math.sin(t * 2.1), type = t => 2.6 * Math.sin(t * 17), ring = (t, a) => t < a ? 0 : .7 + .3 * Math.sin((t - a) * 11);
// ---------- faces
const STARTLED = {open: 1.14, worry: .95, look: [.75, 1], sad: .2, screen: 1}, TORN = {open: .92, worry: .95, look: [.7, .6], sad: .35, screen: .8}, POLITE_ = {open: .8, worry: .8, look: [-.5, .5], polite: POLITE[2], screen: .9};
const TIRED = {open: .64, sad: .5, worry: .85, look: [.75, 1], screen: 1}, SAD = {open: .72, worry: .85, look: [.7, 1], sad: .5, screen: .9}, FOCUS = {open: .86, smile: .3, worry: .08, look: [-.5, .8], screen: .5}, CALM = {open: .92, smile: .45, worry: .1, look: [-.6, .2], screen: .35}, HAPPY = {open: .84, smile: .95, worry: 0, look: [-.45, .1], screen: .15};
const PLEAD = {open: .92, worry: .75, smile: .3, look: [-.9, .1], arch: 3}, GLEE = {open: .7, worry: -.3, smile: 1, look: [-.9, .1], arch: 7}, SLY = LOOKS.colleague.e, SMIRK = LOOKS.colleague.e2, SINCERE = {open: .98, worry: .45, smile: .5, look: [-.8, .2]};
const face = (t, f, ...said) => { const k = talk(t, ...said), b = blink(t); return {...f, open: f.open * b, ...(said.length ? {talk: k, ...(k ? {polite: null} : {})} : {})}; };

// ---------- places
function close(back, front, light, e, o = {}) {   // her face, large, in front of the window
  const {s = 2.25, cx = 500, top = 150, blue = 0} = o, V = view(light), g = back.g;
  g.save(); g.filter = `blur(${9 * BLUR.k}px)`; g.drawImage(V.room[0], -235, -170, 1570, 2600); g.restore(); if (light === 'dusk') { back.e.save(); back.e.globalAlpha = .5; back.e.filter = `blur(${12 * BLUR.k}px)`; back.e.drawImage(V.room[1], -235, -170, 1570, 2600); back.e.restore(); }
  figure(front.g, 'blue', e, {cx, top, s, tilt: o.tilt, dy: o.dy});
  if (blue) { const q = front.g; q.save(); q.globalCompositeOperation = 'source-atop'; airbrush(q, 60, 1100, 900, 900, '#5fb4ff', .5 * blue); airbrush(q, 150, 900, 420, 520, '#c8ecff', .4 * blue); q.restore(); airbrush(g, 40, 1250, 560, 700, '#7fc4ff', .45 * blue); }
  return {at: [cx, top + 260 * s / 1.6], zoom: [1, 1.05], post: light === 'dusk' ? {bloom: .6} : {}, ...o.cam};
}
function desk(back, front, light, e, o = {}) {   // the approved desk shot
  const V = view(light), g = front.g, dusk = light === 'dusk'; back.g.drawImage(V.room[0], -20, 0); back.e.drawImage(V.room[1], -20, 0);
  figure(g, 'blue', e, {cx: 535, top: 314, s: 1.7, tilt: o.tilt, dy: o.dy}); g.drawImage(V.wood, 0, 0, W, H); laptop(g, front.e); cup(g, {steam: o.steam || 0, level: o.level ?? 1, t: o.t}); phone(g, front.e, o.lit || 0);
  return {at: [560, 900], zoom: [1.04, 1.09], post: {bloom: dusk ? .7 : .35, scan: .04}, ...o.cam};
}
function portrait(back, front, name, e, o = {}) {   // someone on a call, seen on her screen, with her own small picture in the corner
  backdrop(back.g, LOOKS[name].wall); const g = front.g; figure(g, name, e, {cx: 420, top: o.top ?? 330, s: 1.95, tilt: o.tilt, dy: o.dy});
  const small = (y, draw) => { const P = box(690, y, 300, 400, 34); soft(g, box(698, y + 22, 288, 392, 34), 'rgba(20,8,40,.55)', 20); inside(g, P, draw); g.strokeStyle = '#fff6ea'; g.lineWidth = 7; g.stroke(P); };
  if (o.her) small(300, () => { g.drawImage(view(o.light).room[0], 560, 60, 560, 1000); figure(g, 'blue', o.her, {cx: 838, top: 336, s: .8, dy: o.drop}); });
  if (o.friend) small(725, () => { g.fillStyle = '#f0d9bd'; g.fillRect(690, 725, 300, 400); figure(g, 'colleague', o.friend, {cx: 838, top: 761, s: .8}); });
  if (o.time) { g.font = '50px cg'; g.fillStyle = '#4a2b3a'; g.fillText(o.time, 60, 340); }
  return {at: [420, 700], zoom: [1, 1.03], post: {bloom: .25}};
}
const SPOT = [{x: 450, y: 650, w: 580, h: 540}, {x: 46, y: 700, w: 580, h: 540}, {x: 190, y: 600, w: 700, h: 640}];
const pop = (t, a) => t < a ? 0 : [.55, 1.06, 1][Math.round((t - a) * 10)] ?? 1, shut = (t, b) => t < b ? 1 : [.7, .3, 0][Math.round((t - b) * 10)] ?? 0;
function screen(back, front, light, pct, wins, o = {}) { desktop(back.g, light); const g = front.g; report(g, pct, o); wins.forEach((w, i) => w && callWindow(g, {...SPOT[i], name: 'colleague', ...w})); return {flat: true, at: [540, 760], zoom: [1, 1.025], post: {bloom: .15}}; }

export const shots = {
  hook: (b, f, t) => {   // the call bursts in while she works
    const o = close(b, f, 'morning', STARTLED, {blue: ring(t, -1), tilt: -.02, dy: 3 * Math.sin(t * 20), cam: {zoom: [1, 1.05]}});
    callWindow(f.g, {x: 560, y: 1290, w: 470, h: 500, name: 'colleague', e: face(t, PLEAD, 'stuck'), open: pop(t + .3, 0)}); return o;
  },
  plea: (b, f, t) => portrait(b, f, 'colleague', face(t, PLEAD, 'please'), {light: 'morning', her: {...STARTLED, open: 1.05 * blink(t, 2.9, 1), screen: 0}}),
  ask: (b, f, t) => screen(b, f, 'morning', .2, [{e: face(t, PLEAD, 'ask'), open: pop(t, SHOTS.ask.a)}]),
  doubt: (b, f, t) => t < L.team.a - .1 ? desk(b, f, 'morning', face(t, {...TORN, look: t < L.busy.a + .7 ? [.2, 1] : [.7, .6]}), {steam: 1, t, lit: ring(t, -1), dy: breathe(t), cam: {at: [520, 760], zoom: [1.12, 1.2]}})
    : close(b, f, 'morning', face(t, {...TORN, look: [-.6, .5], worry: 1.05}), {blue: .7, dy: breathe(t), tilt: .015}),
  yes: (b, f, t) => close(b, f, 'morning', t < L.course.b ? {...POLITE_, ...(talk(t, 'course') ? {polite: null, talk: talk(t, 'course')} : {}), smile: .9, worry: .7} : POLITE_, {blue: .7, dy: breathe(t)}),
  life: (b, f, t) => screen(b, f, 'morning', .2, [{e: face(t, GLEE, 'life')}]),
  noon: (b, f, t) => desk(b, f, 'afternoon', face(t, t < B.ring2 ? FOCUS : {...TORN, look: [.8, 1]}), {t, lit: ring(t, B.ring2), dy: t < B.ring2 ? type(t) : 0}),
  more: (b, f, t) => screen(b, f, 'afternoon', .2, [{e: SMIRK}, {e: face(t, SLY, 'more'), open: pop(t, SHOTS.more.a)}]),
  late: (b, f, t) => desk(b, f, 'dusk', face(t, TIRED), {t, level: .92, lit: ring(t, B.ring3), dy: 12 + breathe(t)}),
  last: (b, f, t) => screen(b, f, 'dusk', .2, [{e: SMIRK}, {e: SMIRK}, {e: face(t, SLY, 'last'), open: pop(t, SHOTS.last.a)}]),
  update: (b, f, t) => portrait(b, f, 'manager', {open: .92 * blink(t, 2.9, 1.3), look: [.5, .3], talk: talk(t, 'update') * .8, smile: .4}, {time: '6:30 PM', light: 'dusk', her: {...TIRED, open: .8, worry: .6}, friend: SMIRK, top: 350}),
  meet: (b, f, t) => portrait(b, f, 'colleague', face(t, GLEE, 'fixed'), {time: '6:30 PM', light: 'dusk', her: t < L.fixed.a + .6 ? POLITE_ : {...SAD, sad: 0, polite: FALL[Math.min(5, Math.round((t - L.fixed.a - .6) * 10))]}, drop: 8 * ss(L.fixed.a + .6, L.fixed.b + .3, t)}),
  boss: (b, f, t) => portrait(b, f, 'manager', {open: .86 * blink(t, 2.9, 1), look: [.5, .1], talk: talk(t, 'report') * .8, worry: .6}, {time: '6:30 PM', light: 'dusk', her: {...SAD, open: .95, look: [-.6, .3]}, drop: 8, friend: GLEE, top: 350}),
  fall: (b, f, t) => close(b, f, 'dusk', face(t, t < L.still.a - .3 ? {...SAD, look: [-.6, .6], open: .9} : SAD, 'still'), {dy: mix(0, 26, ss(L.fall.a, L.still.a, t)), tilt: .03 * ss(L.fall.a, L.still.a, t)}),
  verse: (b, f, t) => {
    desktop(b.g, 'night'); const g = f.g; g.save(); g.translate(468, 640); g.scale(.6, .6); g.translate(-540, -330); report(g, .2, {glow: ss(B.clear, B.clear + .6, t)});
    [[0, B.shut3], [1, B.shut2], [2, B.shut1]].forEach(([i, at]) => callWindow(g, {...SPOT[i], name: 'colleague', e: SMIRK, open: shut(t, at)})); g.restore(); return {flat: true, at: [540, 900], zoom: [1, 1.03], post: {bloom: .2}};
  },
  hot: (b, f, t) => desk(b, f, 'morning', face(t, t < B.ring4 ? FOCUS : {...CALM, look: [.8, 1], smile: .1, worry: .3}), {steam: 1, t, lit: ring(t, B.ring4), dy: t < B.ring4 ? type(t) : 0}),
  reach: (b, f, t) => {
    const g = b.g, u = ss(SHOTS.reach.a - .1, SHOTS.reach.a + .5, t); deskTop(g, 'morning'); cupTop(g, 850, 470, 118, t); phoneTop(g, b.e, {time: '10:00', ring: ring(t, -1), face: PLEAD});
    const q = f.g, x = mix(1180, 850, u) + 2.5 * Math.sin(t * 9), y = mix(1330, 1010, u); const at = (dx, dy, fn) => { q.save(); q.translate(x + dx, y + dy); q.rotate(-.86); fn(); q.restore(); };
    g.save(); g.filter = `blur(${22 * BLUR.k}px)`; g.fillStyle = 'rgba(60,20,40,.4)'; g.translate(x + 20, y + 60); g.rotate(-.86); g.fillRect(-90, -120, 180, 1200); g.restore(); at(0, 0, () => { q.scale(1.18, 1.18); reach(q); }); return {at: [470, 760], zoom: [1, 1.04]};
  },
  choose: (b, f, t) => close(b, f, 'morning', face(t, t < L.drop.a + .7 ? {...CALM, smile: .15, worry: .35, look: [.6, .7]} : CALM), {blue: .45, dy: breathe(t)}),
  answer: (b, f, t) => t < L.send.a - .1 ? close(b, f, 'morning', face(t, {...CALM, smile: .4}, 'middle'), {blue: .25, dy: breathe(t)})
    : t < L.four.a - .1 ? screen(b, f, 'morning', .2, [{x: 500, y: 650, w: 500, h: 470, e: {...PLEAD, open: PLEAD.open * blink(t)}}])
    : close(b, f, 'morning', face(t, {...CALM, smile: .7}, 'four'), {s: 2.45, top: 120, blue: .25, dy: breathe(t)}),
  hush: (b, f, t) => portrait(b, f, 'colleague', t < L.oh.a ? {open: [1, 1, 1, 1, .4, 0, .5, 1.05, 1.05, 1.05, 1.05][Math.round((t - SHOTS.hush.a) * 10)] ?? 1.05, look: [-.85, .1], worry: .5, smile: 0} : face(t, {open: .95, look: [t < L.oh.a + .8 ? -.4 : -.9, .4], worry: .5, smile: .15}, 'oh'), {light: 'morning', her: {...CALM, open: .92 * blink(t, 2.9, 1.2), smile: .6}}),
  work: (b, f, t) => desk(b, f, 'morning', face(t, FOCUS), {steam: 1, t, dy: type(t)}),
  sip: (b, f, t) => {
    const u = ss(SHOTS.sip.a - .2, SHOTS.sip.a + .5, t) - .5 * ss(SHOTS.sip.b - .4, SHOTS.sip.b, t), o = close(b, f, 'morning', {open: mix(.75, 0, u > .7 ? 1 : 0), smile: .6, worry: 0, look: [-.4, .9]}, {s: 2.1, top: 170, dy: 3 * Math.sin(t * 3), tilt: -.01}), g = f.g;
    g.save(); g.translate(464, mix(1500, 832, u)); g.scale(1.2, 1.2); g.translate(-668, -1512); holdCup(g, {steam: .4, t}); g.restore(); return {...o, zoom: [1, 1.03]};
  },
  done: (b, f, t) => screen(b, f, t < L.done.a + .8 ? 'morning' : 'afternoon', mix(.2, 1, ss(L.done.a, B.full, t)), [], {glow: ss(B.full, B.full + .2, t), open: shut(t, B.close)}),
  breathe: (b, f, t) => { const u = ss(L.breathe.a + .3, L.breathe.a + 1, t); return close(b, f, 'afternoon', {...HAPPY, open: t < L.breathe.a + .3 ? .8 : t < L.breathe.a + 1 ? 0 : .8, smile: mix(.5, .95, u)}, {dy: mix(-14, 14, u)}); },
  clock: (b, f, t) => { deskTop(b.g, 'afternoon'); cupTop(b.g, 850, 470, 118, t, 0); phoneTop(f.g, f.e, {time: '4:00', ring: ring(t, B.ring5), face: SINCERE}); return {at: [440, 730], zoom: [1, 1.06]}; },
  now: (b, f, t) => portrait(b, f, 'colleague', face(t, SINCERE, 'now'), {light: 'afternoon', her: {...HAPPY, smile: .7}}),
  good: (b, f, t) => close(b, f, 'afternoon', t < L.good.b + .1 ? face(t, {...HAPPY, smile: .8}, 'yes', 'good') : {...HAPPY, open: HAPPY.open * blink(t, 2.9, .9)}, {s: 2.02, top: 442, dy: breathe(t), cam: {zoom: [1.02, 1.08]}}),
};
export const thumb = (b, f) => { const o = close(b, f, 'dusk', {...POLITE_, look: [-.7, .8], worry: 1.1, open: .95, polite: POLITE[3]}, {s: 2.6, top: 160, cx: 520, blue: .5}); phoneTop(f.g, f.e, {x: 880, y: 1200, time: '', ring: 1, tilt: .16, face: SLY}); return o; };
