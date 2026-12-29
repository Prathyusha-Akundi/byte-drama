// Page for episodes in the indian_anime style. A shot draws two layers (behind, in front) ten times a second; the camera moves over them smoothly.
import {canvas} from '/style-test/cel-anime-80s/engine/cel.js';
import {makePost} from '/style-test/cel-anime-80s/engine/post.js';
import {sway, BLUR} from '/style-test/character/head.js';
import {POST} from '/style-test/character/main.js';
export const EP = new URLSearchParams(location.search).get('ep'), W = 1080, H = 1920;
const d = await (await fetch(`${EP}/t.json`)).json();
export const L = Object.fromEntries(Object.entries(d.lines)), B = d.beats, SHOTS = Object.fromEntries(d.shots.map(s => [s.name, s]));
export const mix = (a, b, k) => a + (b - a) * k, ss = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
export const talk = (t, ...names) => names.some(n => t >= L[n].a - .02 && t < L[n].b - .06) ? [.3, .75, .45, .95, .2, .6][Math.round(t * 10) % 6] : 0;   // mouth shapes, one per drawing
export const blink = (t, every = 2.9, seed = 0) => { const k = Math.round(((t + seed) % every) * 10); return [.45, 0, .5][k - 14] ?? 1; };

const layer = R => { const [c, g] = canvas(W * R, H * R), [k, e] = canvas(W * R, H * R); g.scale(R, R); e.scale(R, R); return {c, g, k, e}; };
const wipe = l => { for (const q of [l.g, l.e]) { q.save(); q.setTransform(1, 0, 0, 1, 0, 0); q.clearRect(0, 0, l.c.width, l.c.height); q.restore(); } };
function studio(cv, R) {   // R: size against 1080x1920
  cv.width = W * R; cv.height = H * R; const post = makePost(cv), back = layer(R), front = layer(R), out = layer(R), [sc, sg] = canvas(W * R, H * R);
  const paint = (shot, t) => { wipe(back); wipe(front); BLUR.k = R; const o = shot(back, front, t) || {}; sg.globalCompositeOperation = 'source-over'; sg.clearRect(0, 0, W * R, H * R); sg.drawImage(front.c, 0, 0); sg.globalCompositeOperation = 'source-in'; sg.fillStyle = '#000'; sg.fillRect(0, 0, W * R, H * R); return o; };
  const show = (o, u, n) => {   // u: 0-1 through the shot
    const [z0, z1] = o.zoom || [1, 1.05], [x, y] = o.at || [540, 700], z = mix(z0, z1, u); wipe(out); out.e.fillStyle = '#000'; out.e.fillRect(0, 0, W, H);
    const put = (q, c, k) => { q.save(); q.translate(x, y); q.scale(k, k); q.translate(-x, -y); q.drawImage(c, 0, 0, W, H); q.restore(); }, far = 1 + (z - 1) * (o.flat ? 1 : .5);
    put(out.g, back.c, far); put(out.g, front.c, z); put(out.e, back.k, far); put(out.e, sc, z); out.e.globalCompositeOperation = 'lighter'; put(out.e, front.k, z); out.e.globalCompositeOperation = 'source-over';
    post.render(out.c, out.k, n, null, {...POST, bloom: .3, corner: .05, ...o.post}); return cv.toDataURL('image/png');
  };
  return {paint, show};
}
export async function start({shots, thumb}) {
  await Promise.all(['60px cg', '60px anton'].map(f => document.fonts.load(f, 'A0%')));
  const S = studio(document.getElementById('c'), 1); let key, o;
  window.ownGlow = true;
  window.draw = t => {
    const s = d.shots.find(q => t < q.b) || d.shots.at(-1), n = Math.floor(t * 10 + 1e-6);
    if (!shots[s.name]) throw new Error(`scene.js has no shot '${s.name}'`);
    if (key !== s.name + n) { sway.ph = n * .34; sway.a = 3; o = S.paint(shots[s.name], Math.max(s.a, n / 10)); key = s.name + n; }
    return S.show(o, (t - s.a) / (s.b - s.a), Math.round(t * 30));
  };
  window.thumb = () => { const T = studio(document.createElement('canvas'), 2); return T.show(T.paint(thumb, 0), 0, 0); };
  window.ready = true;
}
