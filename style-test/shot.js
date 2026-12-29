// The one performance all three versions act out. perf(t) says what her face, head and phone are doing at second t.
export const DUR = 3, SMILE_AT = .5, GONE_AT = 2.8;
const clamp = x => Math.max(0, Math.min(1, x));
export const ss = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
export const mix = (a, b, k) => a + (b - a) * k;
const RINGS = [[0, 1.05], [1.95, 3.1]];                 // seconds the phone rings
const BLINKS = [1.36, 2.42];
export function perf(t) {
  const ring = Math.max(...RINGS.map(([a, b]) => ss(a - .02, a + .06, t) * (1 - ss(b - .08, b, t))));
  const blink = Math.max(...BLINKS.map(b => 1 - clamp(Math.abs(t - b) / .1)));
  const strain = ss(.55, 1.05, t) * (1 - ss(1.1, 1.3, t));   // the smile trembles before it goes
  return {
    ring, blink, strain,
    smile: 1 - ss(1.1, 1.75, t) + .05 * strain * Math.sin(t * 46),
    worry: 1 - .25 * ss(1.3, 2, t),                     // brows: strained up, then only sad
    sink: ss(1.25, 2.2, t),                             // head and shoulders let go
    gaze: ss(1.75, 2.05, t),                            // 0: at the laptop camera, 1: down at the phone
    push: ss(-.6, 3.6, t),                              // slow camera push
    breath: Math.sin(t * 2.1),
    buzz: ring * Math.sin(t * 150),
    pulse: ring * (.75 + .25 * Math.sin(t * 9)),
  };
}
