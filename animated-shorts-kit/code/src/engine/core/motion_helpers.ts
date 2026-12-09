// Smooth continuous animation & camera flight helpers (ported from ricksclips-style/engine/web/motion.js).
// Gives every PVM shot organic easing, subtle handheld breathing drift, micro push-in creep, impact kicks, and character idle life.

export const clamp = (x: number, a = 0, b = 1): number => Math.max(a, Math.min(b, x));
export const lerp = (a: number, b: number, t: number): number => a + (b - a) * t;
export const ramp = (f: number, a: number, b: number): number => clamp((f - a) / Math.max(b - a, 1e-6));

/** Expressive animation easing curves (30fps tuned). */
export const M = {
  /** Smootherstep glide (no mechanical start/stop). */
  smooth: (t: number): number => {
    const x = clamp(t);
    return x * x * x * (x * (x * 6 - 15) + 10);
  },
  /** Fast burst start, soft settle. */
  easeOut: (t: number): number => 1 - Math.pow(1 - clamp(t), 3),
  easeIn: (t: number): number => Math.pow(clamp(t), 3),
  /** Overshoot 5–10% then settle (pops, arrivals, reveals). */
  back: (t: number, s = 1.7): number => {
    const x = clamp(t) - 1;
    return x * x * ((s + 1) * x + s) + 1;
  },
  /** Wind-up counter-move before launch (anticipation). */
  anticip: (t: number, s = 0.12): number => {
    const x = clamp(t);
    return x < 0.25 ? -s * Math.sin((x / 0.25) * Math.PI) : M.back((x - 0.25) / 0.75);
  },
  /** Physical damped spring wobble (`t` in seconds). */
  spring: (t: number, freq = 3, damp = 5): number => {
    const x = Math.max(0, t);
    return 1 - Math.exp(-damp * x) * Math.cos(freq * 2 * Math.PI * x);
  },
};

export interface ImpactKick {
  f: number;
  amp?: number; // 0.02..0.15
}

/**
 * Subtle organic handheld breathing & micro push-in drift so camera holds never look frozen.
 * Safe amplitude (<= 1.6 cm sway, <= 0.55 deg roll, <= 2% FOV creep) preserves all framing gates.
 */
export function cameraLivingOffset(
  f: number,
  shotStartF = 0,
  kicks: ImpactKick[] = [],
): {dx: number; dy: number; rollRad: number; fovScale: number} {
  const t = f / 30;
  const localF = Math.max(0, f - shotStartF);
  let dx = Math.sin(t * 1.15) * 0.015 + Math.cos(t * 2.3) * 0.005;
  let dy = Math.sin(t * 0.85 + 1.2) * 0.011;
  let rollRad = Math.sin(t * 0.65 + 0.4) * 0.0085; // ~0.48 deg gentle cinematic roll
  const fovScale = Math.max(0.965, 1 - localF * 0.00022); // subtle continuous push-in creep

  for (const k of kicks) {
    const d = f - k.f;
    if (d >= 0 && d < 8) {
      const amp = k.amp ?? 0.06;
      const s = (d % 2 === 0 ? 1 : -1) * amp * (1 - d / 8);
      dy += s * 0.9;
      dx += s * 0.6;
      rollRad += s * 0.35;
    }
  }
  return {dx, dy, rollRad, fovScale};
}

/** Deterministic breathing bob + gentle head sway for idle on-screen characters. */
export function idleLife(f: number, seed = 1): {bobY: number; bodyTiltRad: number; headTiltRad: number} {
  return {
    bobY: 0.008 * Math.sin((f + seed * 11) * 0.11),
    bodyTiltRad: 0.022 * Math.sin((f + seed * 7) * 0.05),
    headTiltRad: 0.028 * Math.sin((f + seed * 5) * 0.037 + 1),
  };
}

/** Natural blink pulse (4 frames every 1.2–2.3s, deterministic per seed). */
export function blinkAt(f: number, seed = 1): number {
  const period = 38 + ((seed * 17) % 31);
  const ph = (f + seed * 13) % period;
  return ph < 2 ? 0.5 : ph < 4 ? 1 : 0;
}
