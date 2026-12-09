// Motion helpers: smooth, continuous, "animated" movement for cameras and cards.
// Import in story.js:  import { M } from './motion.js';
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const lerp3 = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
export const ramp = (f, a, b) => clamp((f - a) / (b - a));
export const M = {
  smooth: (t) => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); },           // smootherstep (glides)
  easeOut: (t) => 1 - Math.pow(1 - clamp(t), 3),                                          // fast start, soft land (reference "burst" moves)
  easeIn: (t) => Math.pow(clamp(t), 3),
  back: (t, s = 1.7) => { t = clamp(t) - 1; return t * t * ((s + 1) * t + s) + 1; },        // overshoot then settle (pops, arrivals)
  anticip: (t, s = 0.12) => { t = clamp(t); return t < 0.25 ? -s * Math.sin(t / 0.25 * Math.PI) : M.back((t - 0.25) / 0.75); }, // wind-up then go
  spring: (t, freq = 3, damp = 5) => { t = Math.max(0, t); return 1 - Math.exp(-damp * t) * Math.cos(freq * 2 * Math.PI * t); },  // settle wobble (t in s)
};
/** Centripetal Catmull-Rom through 3D points; u in [0,1] over the whole path (constant-ish speed). */
export const spline = (pts, u) => {
  const n = pts.length - 1, x = clamp(u) * n, i = Math.min(n - 1, Math.floor(x)), t = x - i;
  const p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(n, i + 2)];
  return p1.map((_, k) => 0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t * t + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t * t * t));
};
/** Camera from keys {f,pos,look,fov,roll,ease?}. 3+ keys inside one glide use a spline (no corners).
 *  Every hold creeps (push-in) so nothing ever freezes; add kicks for impacts. */
export const camFromKeys = (K, f, { creep = 0.0012, kicks = [] } = {}) => {
  let c;
  if (f <= K[0].f) c = { ...K[0] };
  else if (f >= K[K.length - 1].f) c = { ...K[K.length - 1] };
  else {
    const i = K.findIndex((k, j) => f >= k.f && f <= K[j + 1].f), a = K[i], b = K[i + 1];
    const ease = M[b.ease || 'smooth'], t = ease((f - a.f) / (b.f - a.f));
    if (b.path) { // optional via-points for curved moves: b.path = [[x,y,z], ...]
      const pts = [a.pos, ...b.path, b.pos]; c = { pos: spline(pts, t), look: lerp3(a.look, b.look, t), fov: lerp(a.fov, b.fov, t), roll: lerp(a.roll || 0, b.roll || 0, t) };
    } else c = { pos: lerp3(a.pos, b.pos, t), look: lerp3(a.look, b.look, t), fov: lerp(a.fov, b.fov, t), roll: lerp(a.roll || 0, b.roll || 0, t) };
  }
  c.fov *= 1 - creep * Math.max(0, f - K[0].f) * 0.15; // gentle push-in during holds
  for (const k of kicks) { const d = f - k.f; if (d >= 0 && d < 7) { const s = (d % 2 ? -1 : 1) * k.a * (1 - d / 7); c.look = [c.look[0], c.look[1] + s * 3, c.look[2] + s * 2]; c.roll = (c.roll || 0) + s * 20; } }
  return c;
};
/** Idle life for a card: breathing bob + small sway, deterministic per seed. Use on EVERY on-screen character. */
export const idle = (f, seed = 1) => ({
  bob: 0.006 * Math.sin((f + seed * 11) * 0.11),
  tilt: 1.2 * Math.sin((f + seed * 7) * 0.05),
  headTilt: 1.5 * Math.sin((f + seed * 5) * 0.037 + 1),
});
/** Blink: 4-frame lid every 0.5-2.3 s. */
export const blinkAt = (f, seed) => { const per = 38 + (seed * 17) % 31, ph = (f + seed * 13) % per; return ph < 2 ? 0.5 : ph < 4 ? 1 : 0; };
/** Walk: phase for step cycles + planted travel. speed m/s, stride m. */
export const walk = (f, f0, speed = 1.1, stride = 0.8) => { const t = Math.max(0, f - f0) / 30; return { dist: t * speed, phase: (t * speed / (2 * stride)) % 1 }; };
/** Round values used in card keys so canvas redraws happen only when the pose visibly changes. */
export const q = (x, n = 2) => Math.round(x * 10 ** n) / 10 ** n;

/** 4-beat Squash & Stretch + Overshoot for character cards on shock/impact/appear (returns { sx, sy }). */
export const popScale = (f, f0, dur = 8, amp = 0.14) => {
  const d = f - f0;
  if (d < 0 || d > dur) return { sx: 1, sy: 1 };
  const u = d / dur;
  // u in [0..0.35]: squash (wide/short); u in [0.35..0.75]: overshoot stretch (tall/thin); u in [0.75..1]: settle
  let k = 0;
  if (u < 0.35) k = Math.sin((u / 0.35) * Math.PI) * amp;
  else if (u < 0.78) k = -Math.sin(((u - 0.35) / 0.43) * Math.PI) * amp * 0.55;
  else k = Math.sin(((u - 0.78) / 0.22) * Math.PI) * amp * 0.18;
  return { sx: q(1 + k, 3), sy: q(1 - k, 3) };
};

/** Character jump arc with anticipation squash + mid-air stretch + landing squash (returns { dy, sx, sy }). */
export const jumpArc = (f, f0, dur = 12, h = 0.35) => {
  const d = f - f0;
  if (d < 0 || d > dur) return { dy: 0, sx: 1, sy: 1 };
  const u = d / dur;
  const dy = Math.sin(u * Math.PI) * h;
  const stretch = Math.sin(u * Math.PI) * 0.12 - (u < 0.18 || u > 0.82 ? 0.10 : 0);
  return { dy: q(dy, 3), sx: q(1 - stretch, 3), sy: q(1 + stretch, 3) };
};

/** Audio-driven lip-sync level (0=closed, 1=half, 2=wide) from code/tools/voice_lipsync.py JSON. */
export const lipAt = (env, f) => {
  if (!env || !env.levels || f < 0 || f >= env.levels.length) return 0;
  return env.levels[f];
};

/** Ricks Clips signature camera rhythm: sharp easeOut burst (~11f = 0.36s) into new composition, then gentle drift + roll. */
export const camBurstDrift = (K, f, { burst = 11, driftAmp = 0.08, kicks = [] } = {}) => {
  let c;
  if (f <= K[0].f) c = { ...K[0] };
  else if (f >= K[K.length - 1].f) c = { ...K[K.length - 1] };
  else {
    const i = K.findIndex((k, j) => f >= k.f && f <= K[j + 1].f), a = K[i], b = K[i + 1];
    const span = Math.max(1, b.f - a.f);
    const df = f - a.f;
    // First `burst` frames snap 82% of the way with punchy easeOut; remaining frames glide the final 18% smoothly!
    const bLen = Math.min(burst, span * 0.5);
    const t = df <= bLen ? 0.82 * M.easeOut(df / bLen) : 0.82 + 0.18 * ((df - bLen) / Math.max(1, span - bLen));
    c = { pos: lerp3(a.pos, b.pos, t), look: lerp3(a.look, b.look, t), fov: lerp(a.fov, b.fov, t), roll: lerp(a.roll || 0, b.roll || 0, t) };
  }
  const dx = Math.sin(f * 0.11) * driftAmp, dy = Math.cos(f * 0.15) * driftAmp * 0.65;
  c.pos = [c.pos[0] + dx, c.pos[1] + dy, c.pos[2]];
  c.roll = (c.roll || 0) + Math.sin(f * 0.08) * 0.55;
  for (const k of kicks) {
    const d = f - k.f;
    if (d >= 0 && d < 8) {
      const s = (d % 2 ? -1 : 1) * k.a * (1 - d / 8);
      c.pos = [c.pos[0] + s, c.pos[1] + s * 0.8, c.pos[2]];
      c.roll += s * 14;
    }
  }
  return c;
};

/** Staggered crowd reaction: reactor `index` pops `index * step` frames after `f0` (3-5f chain reaction!). */
export const staggerPop = (f, f0, index = 0, step = 4, dur = 8, amp = 0.14) => {
  const start = f0 + index * step;
  return { ...popScale(f, start, dur, amp), reacted: f >= start };
};

/** Body acceleration lean + follow-through overshoot in degrees (for rushes, stops, shocks). */
export const leanMotion = (f, f0, dur = 10, maxDeg = 14) => {
  const d = f - f0;
  if (d < 0 || d > dur) return 0;
  const u = d / dur;
  if (u < 0.45) return q(Math.sin((u / 0.45) * Math.PI) * maxDeg, 2);
  return q(-Math.sin(((u - 0.45) / 0.55) * Math.PI) * maxDeg * 0.35, 2);
};

/** Forensic Ricks Clips camera grammar (motion.md — 32,337 frames measured):
 *  - Symmetric smootherstep glides (~23f moves: 10f attack, 10f release — NEVER 3-frame snaps!)
 *  - ZERO hand-held sine float!
 *  - Deliberate slow push-in (0.14%/frame median) during quiet holds
 *  - 15 Hz sign-flipping impact kicks (6-8 frames, roll +-0.3 deg) */
export const camRicksGlide = (K, f, { pushRate = 0.0014, kicks = [] } = {}) => {
  let c;
  if (f <= K[0].f) c = { ...K[0] };
  else if (f >= K[K.length - 1].f) c = { ...K[K.length - 1] };
  else {
    const i = K.findIndex((k, j) => f >= k.f && f <= K[j + 1].f), a = K[i], b = K[i + 1];
    const t = M.smooth(ramp(f, a.f, b.f));  // symmetric ease-in-out (~10f in / 10f out)
    c = { pos: lerp3(a.pos, b.pos, t), look: lerp3(a.look, b.look, t), fov: lerp(a.fov, b.fov, t), roll: lerp(a.roll || 0, b.roll || 0, t) };
  }
  // Quiet push-in (~0.14%/frame) without any hand-held sine wobble
  const quietFrames = Math.max(0, f - K[0].f);
  c.fov *= Math.max(0.78, 1 - pushRate * quietFrames * 0.25);
  for (const k of kicks) {
    const d = f - k.f;
    if (d >= 0 && d < 7) {
      const s = (d % 2 ? -1 : 1) * k.a * (1 - d / 7);  // 15 Hz sign flip every frame!
      c.pos = [c.pos[0] + s, c.pos[1] + s * 0.6, c.pos[2]];
      c.roll = (c.roll || 0) + s * 12;
    }
  }
  return c;
};

/** Forensic Ricks Clips bouncy planted walk (motion.md: 9-12f/step, 5% vertical body bob, 1-6 deg lean in phase, on ones!). */
export const walkRicks = (f, f0, stepFrames = 10) => {
  const t = Math.max(0, f - f0);
  const phase = (t % (stepFrames * 2)) / (stepFrames * 2);
  const stepSin = Math.abs(Math.sin(phase * Math.PI * 2));
  return {
    walk: phase,
    dy: q(stepSin * 0.09, 3),            // ~5% of 1.8m body height, lowest at foot contact
    lean: q(1 + (1 - stepSin) * 5.0, 2), // 1 deg at passing -> 6 deg forward at contact
  };
};

/** Forensic 4-frame shaped blink (motion.md: half->shut->shut->half every 0.5-2.3s + automatic blink on expression swap). */
export const blinkShaped = (f, seed = 1, exprSwapFrame = -99) => {
  const ds = f - exprSwapFrame;
  if (ds >= 0 && ds < 4) return ds === 1 || ds === 2 ? 1 : 0.5;
  return blinkAt(f, seed);
};

/** Foreground physical wipe helper: returns swipe progress (-1..1) across a cut frame so a foreground prop can sweep the lens. */
export const wipeProgress = (f, cutFrame, halfDur = 4) => {
  const d = f - cutFrame;
  if (Math.abs(d) > halfDur) return null;
  return q(d / halfDur, 3); // -1 = entering left, 0 = covers lens (cut point), +1 = exiting right
};
