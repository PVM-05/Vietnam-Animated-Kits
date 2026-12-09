// Blender EEVEE Story Plan — s03_pudding_guy ("The Pudding Guy", 42.34s, 1270 frames @ 30fps, 9:16 Vertical Short)
export const FPS = 30, TOTAL = 1270, XF = 6;

export const SHOTS = [
  { id: 'hook_carts',         a: 0,   b: 167,  set: 'supermarket' },
  { id: 'mock_cashier',       a: 168, b: 283,  set: 'supermarket' },
  { id: 'loophole_math',      a: 284, b: 535,  set: 'livingroom'  },
  { id: 'problem_deadline',   a: 536, b: 754,  set: 'livingroom'  },
  { id: 'twist_foodbank',     a: 755, b: 925,  set: 'foodbank'    },
  { id: 'analogy_and_finale', a: 926, b: 1269, set: 'sky_finale'  },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];

const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const smooth = (t) => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); };
const lerp = (a, b, t) => a + (b - a) * t;
const lerp3 = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
const ramp = (f, a, b) => clamp((f - a) / Math.max(1, b - a));

// Distinct cast (zero twins: every character differs in >= 2 silhouettes/accessories/colors)
const CAST = {
  david:     { outfit: 'tee',   top: '#2b8a88', hat: 'hair',    hatCol: '#4a3222', glasses: 'round' },
  cashier:   { outfit: 'apron', top: '#d63b2f', hat: 'cap',     hatCol: '#243b6b' },
  shopper_a: { outfit: 'dress', top: '#e5a93c', hairStyle: 'bun' },
  shopper_b: { outfit: 'suit',  top: '#4e5d78', tie: '#e85d44', hat: 'fedora', hatCol: '#6b543e', moustache: true },
  vol_a:     { outfit: 'tee',   top: '#e85d44', hat: 'cap',     hatCol: '#f2b705' },
  vol_b:     { outfit: 'apron', top: '#348aa7', hairStyle: 'bun', glasses: 'round' },
  vol_c:     { outfit: 'tee',   top: '#52a35b', hat: 'flatcap', hatCol: '#6e5239', beard: '#5a4434' },
};

// Continuous camera flight: new composition swoop every ~1.6-1.9s, strictly inside walls & ceilings!
// SET_X: supermarket=0, livingroom=60, foodbank=120, sky_finale=-60
const CAMS = {
  hook_carts: [
    { f: 0,   pos: [-2.4, 1.85, 3.6],   look: [-1.2, 1.55, -1.0], fov: 44, roll: -2.2 },
    { f: 56,  pos: [1.8, 2.15, 4.8],    look: [-0.2, 1.65, -1.2], fov: 48, roll: 2.0 },
    { f: 112, pos: [-2.2, 2.3, 5.4],    look: [0.4, 1.7, -1.4],   fov: 50, roll: -1.8 },
    { f: 167, pos: [2.2, 2.0, 4.2],     look: [0.8, 1.65, -1.2],  fov: 46, roll: 1.6 },
  ],
  mock_cashier: [
    { f: 168, pos: [2.6, 1.95, 2.8],    look: [1.4, 1.65, -1.4],  fov: 42, roll: 2.2 },
    { f: 226, pos: [-1.4, 2.05, 3.2],   look: [0.6, 1.65, -1.2],  fov: 44, roll: -2.0 },
    { f: 283, pos: [2.0, 2.2, 4.0],     look: [0.4, 1.65, -1.2],  fov: 46, roll: 1.8 },
  ],
  loophole_math: [
    { f: 284, pos: [57.8, 1.95, 3.6],   look: [60.0, 1.65, -1.4], fov: 46, roll: -2.0 },
    { f: 346, pos: [62.4, 2.15, 3.2],   look: [60.2, 1.65, -1.6], fov: 42, roll: 2.2 },
    { f: 410, pos: [57.6, 2.35, 3.8],   look: [60.0, 1.75, -1.8], fov: 48, roll: -2.0 },
    { f: 472, pos: [62.2, 2.05, 2.8],   look: [60.2, 1.65, -1.6], fov: 42, roll: 2.0 },
    { f: 535, pos: [58.4, 2.25, 3.5],   look: [60.0, 1.75, -1.6], fov: 46, roll: -1.6 },
  ],
  problem_deadline: [
    { f: 536, pos: [62.4, 2.1, 3.4],    look: [60.4, 1.8, -1.6],  fov: 44, roll: 2.2 },
    { f: 608, pos: [58.2, 1.95, 2.6],   look: [60.8, 1.85, -2.2], fov: 40, roll: -2.4 },
    { f: 682, pos: [62.0, 2.3, 3.6],    look: [60.0, 1.75, -1.6], fov: 46, roll: 2.0 },
    { f: 754, pos: [58.8, 2.0, 2.8],    look: [60.2, 1.75, -1.6], fov: 42, roll: -1.8 },
  ],
  twist_foodbank: [
    { f: 755, pos: [117.2, 2.35, 6.2],  look: [120.0, 1.85, -2.0], fov: 48, roll: -2.0 },
    { f: 812, pos: [123.2, 2.2, 5.4],   look: [120.0, 1.85, -1.8], fov: 46, roll: 2.2 },
    { f: 868, pos: [117.6, 2.5, 6.6],   look: [120.2, 1.9, -2.2],  fov: 50, roll: -2.0 },
    { f: 925, pos: [122.4, 2.3, 5.8],   look: [120.0, 1.9, -2.0],  fov: 46, roll: 1.6 },
  ],
  analogy_and_finale: [
    { f: 926,  pos: [-62.8, 2.6, 5.8],  look: [-60.0, 2.7, -2.6], fov: 48, roll: -2.0 },
    { f: 995,  pos: [-56.8, 3.2, 6.8],  look: [-60.0, 3.0, -3.0], fov: 50, roll: 2.2 },
    { f: 1065, pos: [-63.2, 3.5, 7.6],  look: [-60.0, 3.2, -3.2], fov: 52, roll: -2.0 },
    { f: 1135, pos: [-57.2, 3.0, 6.4],  look: [-60.0, 2.9, -2.8], fov: 48, roll: 2.0 },
    { f: 1202, pos: [-62.2, 3.6, 7.8],  look: [-60.0, 3.3, -3.2], fov: 52, roll: -1.8 },
    { f: 1269, pos: [-59.4, 4.0, 8.6],  look: [-60.0, 3.5, -3.5], fov: 54, roll: 1.0 },
  ],
};

export function camAt(f, sid) {
  const S = sid ? SHOTS.find((x) => x.id === sid) : shotAt(f);
  const ks = CAMS[S.id];
  let a = ks[0], b = ks[ks.length - 1];
  for (let i = 0; i < ks.length - 1; i++) {
    if (f >= ks[i].f && f <= ks[i + 1].f) { a = ks[i]; b = ks[i + 1]; break; }
  }
  const t = smooth(ramp(f, a.f, b.f));
  const pos = lerp3(a.pos, b.pos, t);
  const look = lerp3(a.look, b.look, t);
  const driftX = Math.sin(f * 0.11) * 0.08;
  const driftY = Math.cos(f * 0.15) * 0.05;
  // Impact shake on shock/reveal beats
  let shake = 0;
  if (f >= 45 && f <= 62) shake = (1 - (f - 45) / 17) * 0.14;
  if (f >= 536 && f <= 556) shake = (1 - (f - 536) / 20) * 0.16;
  if (f >= 926 && f <= 944) shake = (1 - (f - 926) / 18) * 0.15;
  const sx = shake ? Math.sin(f * 2.9) * shake : 0;
  const sy = shake ? Math.cos(f * 3.5) * shake * 0.8 : 0;
  return {
    pos: [pos[0] + driftX + sx, pos[1] + driftY + sy, pos[2]],
    look: [look[0] + sx * 0.4, look[1] + sy * 0.4, look[2]],
    fov: lerp(a.fov, b.fov, t),
    roll: lerp(a.roll || 0, b.roll || 0, t) + Math.sin(f * 0.08) * 0.55,
  };
}

export function dofAt(f, sid) {
  const S = sid ? SHOTS.find((x) => x.id === sid) : shotAt(f);
  // Real Blender DOF on ~1/3 of shots (closeups f/2.2, wides f/4.5)
  if (S.id === 'mock_cashier' || S.id === 'problem_deadline') return { focus: 4.4, cinf: 6.5 };
  return { focus: 7.4, cinf: 3.8 };
}

function makeActor(id, outfitObj, x, y, z, s, opts = {}) {
  const qTilt = Math.round((opts.headTilt || 0) / 2) * 2;
  const key = JSON.stringify([
    id, opts.expr, opts.L, opts.R, opts.propL || '', opts.propR || '',
    Math.round((opts.walk ?? -1) * 8), opts.blink ? 1 : 0, qTilt,
    opts.flip ? 1 : 0, Math.round((opts.look || 0) * 2),
  ]);
  return {
    x, y, z, s, key,
    draw: ({ g }) => {
      g.save();
      g.translate(300, 945);
      g.scale(opts.flip ? -1.16 : 1.16, 1.16);
      window._T.rick(g, outfitObj, { ...opts, headTilt: qTilt });
      g.restore();
    },
  };
}

export function actorsAt(f, T, sid) {
  window._T = T;
  const S = sid ? SHOTS.find((x) => x.id === sid) : shotAt(f);
  const blink = (f % 92) >= 88;
  const talk = ((f >> 2) % 2) === 0;
  const sway = Math.sin(f * 0.14) * 4;
  const list = [];

  if (S.id === 'hook_carts' || S.id === 'mock_cashier') {
    const isMock = S.id === 'mock_cashier';
    const cartP = Math.min(1.0, f / 90.0);
    // David pushing his overflowing pudding cart proudly
    list.push(makeActor('david', CAST.david, -2.9 + cartP * 1.4, 0, -0.75, 1.04, {
      expr: isMock ? 'smirk' : 'grin',
      walk: f < 90 ? (f * 0.08) % 1 : -1,
      L: 'point', R: isMock ? 'thumb' : 'hold',
      headTilt: sway, look: 0.4, blink,
    }));
    // Cashier behind checkout counter: shocked -> laughing!
    list.push(makeActor('cashier', CAST.cashier, 2.25, 0, -2.35, 1.04, {
      expr: isMock ? 'laugh' : 'shock',
      L: isMock ? 'hip' : 'up', R: isMock ? 'point' : 'mouth',
      flip: true, headTilt: -sway, look: -0.5, blink, talk: isMock && talk,
    }));
    // Shopper A & B reacting in disbelief (crowd >= 4 characters on screen!)
    list.push(makeActor('shopper_a', CAST.shopper_a, -0.1, 0, -2.9, 1.0, {
      expr: isMock ? 'laugh' : 'shock',
      L: 'mouth', R: 'point', headTilt: 5 - sway, look: 0.3, blink,
    }));
    list.push(makeActor('shopper_b', CAST.shopper_b, 1.25, 0, -3.1, 1.04, {
      expr: isMock ? 'smirk' : 'shock',
      L: 'up', R: 'hip', flip: true, headTilt: -5 + sway, look: -0.4, blink,
    }));
  } else if (S.id === 'loophole_math' || S.id === 'problem_deadline') {
    const cx = 60, isDead = S.id === 'problem_deadline';
    // David in his pudding-buried living room: excited eureka -> sweating at deadline!
    list.push(makeActor('david', CAST.david, cx + 0.1, 0, -0.5, 1.08, {
      expr: isDead ? 'nervous' : (f > 390 ? 'beam' : 'grin'),
      L: isDead ? 'up' : 'point',
      R: isDead ? 'mouth' : 'thumb',
      headTilt: isDead ? Math.sin(f * 0.42) * 7 : sway, look: isDead ? 0.4 : 0, blink,
    }));
  } else if (S.id === 'twist_foodbank') {
    const cx = 120;
    // David handing over pudding boxes happily
    list.push(makeActor('david', CAST.david, cx - 0.1, 0, -0.4, 1.05, {
      expr: 'beam', L: 'wave', R: 'thumb', headTilt: sway, look: 0, blink,
    }));
    // 3 lively Salvation Army volunteers peeling barcodes!
    list.push(makeActor('vol_a', CAST.vol_a, cx - 2.3, 0, -1.2, 1.02, {
      expr: 'laugh', L: 'up', R: 'wave', headTilt: -sway, look: 0.5, blink,
    }));
    list.push(makeActor('vol_b', CAST.vol_b, cx + 2.2, 0, -1.1, 1.0, {
      expr: 'beam', L: 'wave', R: 'up', flip: true, headTilt: sway, look: -0.5, blink,
    }));
    list.push(makeActor('vol_c', CAST.vol_c, cx + 0.4, 0, -2.9, 1.04, {
      expr: 'grin', L: 'thumb', R: 'wave', headTilt: -sway, look: 0, blink,
    }));
  } else {
    // Sky Finale: David celebrating atop the giant pudding mountain with volunteers cheering!
    const cx = -60;
    list.push(makeActor('david', CAST.david, cx, 1.98, -2.5, 1.08, {
      expr: 'beam', L: 'wave', R: 'thumb', headTilt: Math.sin(f * 0.22) * 6, look: 0, blink,
    }));
    list.push(makeActor('vol_a', CAST.vol_a, cx - 2.4, 1.0, -1.6, 0.96, {
      expr: 'laugh', L: 'up', R: 'wave', headTilt: -sway, look: 0.4, blink,
    }));
    list.push(makeActor('vol_b', CAST.vol_b, cx + 2.4, 1.0, -1.6, 0.96, {
      expr: 'beam', L: 'wave', R: 'thumb', flip: true, headTilt: sway, look: -0.4, blink,
    }));
  }
  return list;
}
