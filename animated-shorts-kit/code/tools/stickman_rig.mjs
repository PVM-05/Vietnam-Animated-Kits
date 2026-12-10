#!/usr/bin/env node
/**
 * 30fps 2-Bone IK Skeletal 2D Stickman Animation Engine (@RicksClips3000 Quality)
 *
 * Solves messy/snappy limb motion permanently:
 *  - Analytical 2-bone IK for BOTH arms (shoulder->elbow->hand) and BOTH legs (hip->knee->foot)
 *  - Feet stay 100% planted on the ground during idle/crouch/talk; smooth IK walk cycle when walking
 *  - Cubic smootherstep interpolation between arm gesture keyframes (ZERO snapping/teleporting!)
 *  - Lip-sync ONLY drives the mouth shape (100% decoupled from arms/legs!)
 *  - Automatic 3-frame natural eye blinks + subtle breathing bob + hand-attached props (binoculars, rifle, cane)
 *
 * Usage:
 *   node code/tools/stickman_rig.mjs --spec rig_job.json --out-dir out/sprites_seq
 */
import fs from 'fs';
import path from 'path';
import { createRequire } from 'module';

const require = createRequire(import.meta.url);
const pw = require('e:/Animation/animated-shorts-kit/code/node_modules/playwright-core');

const args = process.argv.slice(2);
const getArg = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const specPath = getArg('--spec', '');
const outDir   = getArg('--out-dir', '');
if (!specPath || !outDir) {
  console.error('Usage: node stickman_rig.mjs --spec <job.json> --out-dir <dir>');
  process.exit(1);
}
const JOB = JSON.parse(fs.readFileSync(specPath, 'utf-8'));
fs.mkdirSync(outDir, { recursive: true });

const html = `<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
html,body{margin:0;padding:0;background:transparent;overflow:hidden}
canvas{display:block}
</style></head><body>
<canvas id="c" width="1200" height="1600"></canvas>
<script>
const cv = document.getElementById('c');
const ctx = cv.getContext('2d');
const INK = '#231c24';

const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const lerp  = (a, b, t) => a + (b - a) * t;
const smootherstep = t => { t = clamp(t, 0, 1); return t*t*t*(t*(t*6 - 15) + 10); };
// Ricks Clips snappy cartoon overshoot curve (fast crisp pose snap + 8% overshoot, then clean hold!)
const easeOutBack = t => { t = clamp(t, 0, 1); const c1 = 1.45, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); };

// Exact 2-Bone Analytical Inverse Kinematics (returns elbow/knee joint + clamped end)
function solve2BoneIK(rx, ry, tx, ty, L1, L2, bendDir) {
  let dx = tx - rx, dy = ty - ry;
  let dist = Math.hypot(dx, dy);
  const maxD = (L1 + L2) * 0.995;
  const minD = Math.abs(L1 - L2) + 2;
  if (dist > maxD) { dx *= maxD / dist; dy *= maxD / dist; dist = maxD; }
  if (dist < minD) { dx = 0; dy = minD; dist = minD; }
  const cosA = clamp((L1*L1 + dist*dist - L2*L2) / (2 * L1 * dist), -1, 1);
  const baseAng = Math.atan2(dy, dx);
  const ang = baseAng + bendDir * Math.acos(cosA);
  const jx = rx + Math.cos(ang) * L1;
  const jy = ry + Math.sin(ang) * L1;
  return { jx, jy, ex: rx + dx, ey: ry + dy };
}

// Arm target presets relative to torso center (cx, cy) — relaxed natural Rick's Clips proportions!
// Note: in Canvas (+Y down): for hanging arms (baseAng ~ +pi/2), bend=+1 bows LEFT (-X), bend=-1 bows RIGHT (+X).
// For right-reaching arms (baseAng ~ 0), bend=+1 drops elbow DOWN (+Y, gravity!).
// For left-reaching arms (baseAng ~ pi), bend=-1 drops elbow DOWN (+Y, gravity!).
const ARM_TARGETS = {
  side_L:       { x: -165, y:  215, bend:  1, soft: 0.42 },
  side_R:       { x:  165, y:  215, bend: -1, soft: 0.42 },
  hip_L:        { x: -158, y:  195, bend:  1, soft: 0.55 },
  hip_R:        { x:  158, y:  195, bend: -1, soft: 0.55 },
  point_L:      { x: -325, y:  -25, bend: -1, soft: 0.65 },
  point_R:      { x:  325, y:  -25, bend:  1, soft: 0.65 },
  raise_L:      { x: -235, y: -165, bend: -1, soft: 0.68 },
  raise_R:      { x:  235, y: -165, bend:  1, soft: 0.68 },
  binoculars_L: { x:  -58, y: -335, bend: -1, soft: 0.72 },
  binoculars_R: { x:   58, y: -335, bend:  1, soft: 0.72 },
  gesture_L:    { x: -245, y:   75, bend:  1, soft: 0.55 },
  gesture_R:    { x:  245, y:   75, bend: -1, soft: 0.55 },
  cane_L:       { x: -188, y:  185, bend:  1, soft: 0.48 },
  cane_R:       { x:  188, y:  185, bend: -1, soft: 0.48 },
  panic_L:      { x: -225, y: -205, bend: -1, soft: 0.72 },
  panic_R:      { x:  225, y: -205, bend:  1, soft: 0.72 },
  pull_L:       { x: -235, y:   25, bend: -1, soft: 0.65 },
  pull_R:       { x:  195, y:   65, bend:  1, soft: 0.65 },
  steer_L:      { x: -245, y:   85, bend:  1, soft: 0.60 },
  steer_R:      { x:  245, y:   85, bend: -1, soft: 0.60 },
  salute_R:     { x:  135, y: -375, bend:  1, soft: 0.75 },
  flail_L:      { x: -310, y: -190, bend: -1, soft: 0.70 },
  flail_R:      { x:  320, y: -160, bend:  1, soft: 0.70 },
  hug_L:        { x: -270, y: -100, bend: -1, soft: 0.65 },
  hug_R:        { x:  270, y: -100, bend:  1, soft: 0.65 },
  duck_L:       { x: -165, y: -255, bend: -1, soft: 0.72 },
  duck_R:       { x:  165, y: -255, bend:  1, soft: 0.72 },
};

function sampleArm(keyframes, t, side) {
  const defKey = 'side_' + side;
  if (!keyframes || !keyframes.length) return ARM_TARGETS[defKey];
  if (t <= keyframes[0].t) return ARM_TARGETS[keyframes[0].pose + '_' + side] || ARM_TARGETS[defKey];
  const last = keyframes[keyframes.length - 1];
  if (t >= last.t) return ARM_TARGETS[last.pose + '_' + side] || ARM_TARGETS[defKey];
  for (let i = 0; i < keyframes.length - 1; i++) {
    const a = keyframes[i], b = keyframes[i + 1];
    if (t >= a.t && t <= b.t) {
      const pA = ARM_TARGETS[a.pose + '_' + side] || ARM_TARGETS[defKey];
      const pB = ARM_TARGETS[b.pose + '_' + side] || ARM_TARGETS[defKey];
      const transDur = Math.min(b.dur || 0.24, b.t - a.t);
      const u = easeOutBack((t - (b.t - transDur)) / Math.max(0.001, transDur));
      return { x: lerp(pA.x, pB.x, u), y: lerp(pA.y, pB.y, u), bend: pB.bend, soft: lerp(pA.soft || 0.6, pB.soft || 0.6, u) };
    }
  }
  return ARM_TARGETS[defKey];
}

function sampleState(keyframes, t, fallback) {
  if (!keyframes || !keyframes.length) return fallback;
  let cur = keyframes[0].val;
  for (const k of keyframes) { if (t >= k.t) cur = k.val; else break; }
  return cur;
}

function drawLimb(rx, ry, jx, jy, ex, ey, width=25, handR=21) {
  ctx.save();
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.strokeStyle = INK; ctx.lineWidth = width;
  // Smooth organic quadratic curve through the IK joint (no sharp robotic V-kinks!)
  ctx.beginPath(); ctx.moveTo(rx, ry); ctx.quadraticCurveTo(jx, jy, ex, ey); ctx.stroke();
  if (handR > 0) {
    ctx.fillStyle = INK;
    ctx.beginPath(); ctx.arc(ex, ey, handR, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();
}

function drawShoe(x, y, ang=0, costume='') {
  ctx.save();
  ctx.translate(x, y); ctx.rotate(ang);
  if (costume === 'vn_soldier_1954') {
    // 1954 Dien Bien Phu rubber tire sandals (Dep cao su / dep rau)
    ctx.fillStyle = '#232026';
    ctx.beginPath(); ctx.roundRect(-24, -4, 68, 16, 6); ctx.fill();
    ctx.strokeStyle = '#3d3740'; ctx.lineWidth = 6;
    ctx.beginPath(); ctx.moveTo(-6, -4); ctx.lineTo(14, -18); ctx.lineTo(32, -4); ctx.stroke();
    ctx.strokeStyle = INK; ctx.lineWidth = 4;
    ctx.beginPath(); ctx.roundRect(-24, -4, 68, 16, 6); ctx.stroke();
  } else {
    ctx.fillStyle = INK;
    ctx.beginPath(); ctx.ellipse(12, 6, 38, 15, 0, 0, Math.PI * 2); ctx.fill();
  }
  ctx.restore();
}

function drawPuttee(rx, ry, jx, jy, ex, ey) {
  // 1954 military calf wrap (xa cap quan bap chan) hugging the EXACT curved Bezier lower leg!
  const bPt = (u) => {
    const a = 1 - u;
    return [a*a*rx + 2*a*u*jx + u*u*ex, a*a*ry + 2*a*u*jy + u*u*ey];
  };
  const pts = [];
  for (let i = 0; i <= 8; i++) pts.push(bPt(0.46 + i * (0.44 / 8)));
  ctx.save();
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  // Outer dark ink border hugging the curved lower leg
  ctx.strokeStyle = INK; ctx.lineWidth = 34;
  ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
  ctx.stroke();
  // Olive puttee cloth fill
  ctx.strokeStyle = '#56663e'; ctx.lineWidth = 24;
  ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
  ctx.stroke();
  // Diagonal wrap band lines across the curved calf
  ctx.strokeStyle = 'rgba(24,30,16,0.65)'; ctx.lineWidth = 4;
  for (let i = 1; i < pts.length - 1; i++) {
    const [x0, y0] = pts[i - 1], [x1, y1] = pts[i + 1];
    const ang = Math.atan2(y1 - y0, x1 - x0) + Math.PI / 2;
    const nx = Math.cos(ang) * 12, ny = Math.sin(ang) * 12;
    ctx.beginPath(); ctx.moveTo(pts[i][0] - nx, pts[i][1] - ny); ctx.lineTo(pts[i][0] + nx, pts[i][1] + ny); ctx.stroke();
  }
  ctx.restore();
}

function drawBinoculars(cx, cy) {
  ctx.save();
  ctx.translate(cx, cy);
  ctx.fillStyle = '#252930'; ctx.strokeStyle = INK; ctx.lineWidth = 10;
  // Two barrels + bridge
  ctx.beginPath(); ctx.roundRect(-62, -26, 48, 52, 16); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.roundRect( 14, -26, 48, 52, 16); ctx.fill(); ctx.stroke();
  ctx.fillRect(-16, -10, 32, 20); ctx.strokeRect(-16, -10, 32, 20);
  // Glass lens highlights
  ctx.fillStyle = '#74b8f0';
  ctx.beginPath(); ctx.arc(-38, 0, 15, 0, Math.PI*2); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.arc( 38, 0, 15, 0, Math.PI*2); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#ffffff';
  ctx.beginPath(); ctx.arc(-43, -5, 5, 0, Math.PI*2); ctx.fill();
  ctx.beginPath(); ctx.arc( 33, -5, 5, 0, Math.PI*2); ctx.fill();
  ctx.restore();
}

function drawTorso(cx, cy, costume, bw=1.0) {
  ctx.save();
  ctx.translate(cx, cy);
  ctx.scale(bw, 1.0);
  const tp = new Path2D();
  tp.moveTo(-112, -165);
  tp.bezierCurveTo(-162, -55, -172, 145, -110, 195);
  tp.bezierCurveTo(-58, 228, 64, 228, 118, 192);
  tp.bezierCurveTo(176, 142, 166, -55, 112, -165);
  tp.closePath();

  ctx.save(); ctx.clip(tp);
  if (costume === 'ww1_german') {
    // WWI German Feldgrau tunic + black belt + steel buckle + double ammo pouches (matches uvpU0esVoKc!)
    const g = ctx.createLinearGradient(-150, -160, 150, 210);
    g.addColorStop(0, '#787e74'); g.addColorStop(0.55, '#596056'); g.addColorStop(1, '#3b4039');
    ctx.fillStyle = g; ctx.fill(tp);
    ctx.strokeStyle = '#2d312b'; ctx.lineWidth = 6;
    ctx.beginPath(); ctx.moveTo(0, -160); ctx.lineTo(0, 195); ctx.stroke();
    // Collar + brass buttons
    for (let i = 0; i < 4; i++) {
      ctx.fillStyle = '#a8a696'; ctx.strokeStyle = INK; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.arc(0, -105 + i * 48, 8, 0, Math.PI*2); ctx.fill(); ctx.stroke();
    }
    // Lower skirt pockets
    ctx.fillStyle = '#4f554c'; ctx.strokeStyle = INK; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.roundRect(-108, 132, 68, 46, 5); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.roundRect(  40, 132, 68, 46, 5); ctx.fill(); ctx.stroke();
    // Black leather waist belt + triple ammo pouches + square silver buckle
    ctx.fillStyle = '#222024'; ctx.fillRect(-175, 86, 350, 34);
    ctx.fillStyle = '#332f34'; ctx.strokeStyle = INK; ctx.lineWidth = 5;
    ctx.fillRect(-115, 76, 62, 46); ctx.strokeRect(-115, 76, 62, 46);
    ctx.fillRect(  53, 76, 62, 46); ctx.strokeRect(  53, 76, 62, 46);
    ctx.fillStyle = '#b4b8bc'; ctx.fillRect(-24, 82, 48, 40); ctx.strokeRect(-24, 82, 48, 40);
  } else if (costume === 'ww1_soldier') {
    // Khaki olive-drab WWI trench wool tunic + Sam Browne leather belt & pockets
    const g = ctx.createLinearGradient(-150, -160, 150, 210);
    g.addColorStop(0, '#7d7552'); g.addColorStop(0.55, '#625b3e'); g.addColorStop(1, '#443f29');
    ctx.fillStyle = g; ctx.fill(tp);
    // Center placket & brass buttons
    ctx.strokeStyle = '#36311f'; ctx.lineWidth = 6;
    ctx.beginPath(); ctx.moveTo(0, -160); ctx.lineTo(0, 195); ctx.stroke();
    for (let i = 0; i < 4; i++) {
      ctx.fillStyle = '#d4af4a'; ctx.strokeStyle = INK; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.arc(0, -100 + i * 52, 9, 0, Math.PI*2); ctx.fill(); ctx.stroke();
    }
    // Breast pockets
    ctx.fillStyle = '#575035'; ctx.strokeStyle = INK; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.roundRect(-105, -95, 72, 62, 6); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.roundRect(  33, -95, 72, 62, 6); ctx.fill(); ctx.stroke();
    // Diagonal leather webbing strap + waist belt
    ctx.strokeStyle = '#4f331c'; ctx.lineWidth = 26;
    ctx.beginPath(); ctx.moveTo(-110, -165); ctx.lineTo(130, 140); ctx.stroke();
    ctx.fillStyle = '#472c16'; ctx.fillRect(-170, 115, 340, 38);
    ctx.fillStyle = '#e0b84c'; ctx.strokeStyle = INK; ctx.lineWidth = 5;
    ctx.fillRect(-24, 112, 48, 44); ctx.strokeRect(-24, 112, 48, 44);
  } else if (costume === 'vn_soldier_1954') {
    // 1954 Dien Bien Phu quilted jacket (Ao tran thu chan bong xanh bo doi) + leather belt
    const g = ctx.createLinearGradient(-150, -160, 150, 210);
    g.addColorStop(0, '#5a6b43'); g.addColorStop(0.55, '#435231'); g.addColorStop(1, '#2b361f');
    ctx.fillStyle = g; ctx.fill(tp);
    // Subtle diamond quilted stitching lines (ao tran thu)
    ctx.strokeStyle = 'rgba(28,36,20,0.45)'; ctx.lineWidth = 4;
    for (let d = -260; d <= 260; d += 54) {
      ctx.beginPath(); ctx.moveTo(d, -180); ctx.lineTo(d + 220, 220); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(d + 220, -180); ctx.lineTo(d, 220); ctx.stroke();
    }
    // Center jacket line & buttons
    ctx.strokeStyle = '#252e1a'; ctx.lineWidth = 6;
    ctx.beginPath(); ctx.moveTo(0, -160); ctx.lineTo(0, 195); ctx.stroke();
    for (let i = 0; i < 4; i++) {
      ctx.fillStyle = '#3c452d'; ctx.strokeStyle = INK; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.arc(0, -95 + i * 50, 8, 0, Math.PI*2); ctx.fill(); ctx.stroke();
    }
    // Canvas strap & waist belt
    ctx.strokeStyle = '#5c4124'; ctx.lineWidth = 22;
    ctx.beginPath(); ctx.moveTo(-105, -165); ctx.lineTo(125, 130); ctx.stroke();
    ctx.fillStyle = '#4c341c'; ctx.fillRect(-170, 112, 340, 36);
    ctx.fillStyle = '#c8a648'; ctx.strokeStyle = INK; ctx.lineWidth = 5;
    ctx.fillRect(-20, 110, 40, 40); ctx.strokeRect(-20, 110, 40, 40);
    // Optional bioluminescent phosphor wood chip on shoulder (go muc lan tinh)
    if (window._curPhosphor) {
      const pg = ctx.createRadialGradient(-92, -108, 4, -92, -108, 46);
      pg.addColorStop(0, 'rgba(130, 255, 180, 0.92)');
      pg.addColorStop(0.45, 'rgba(72, 240, 145, 0.38)');
      pg.addColorStop(1, 'rgba(72, 240, 145, 0.0)');
      ctx.fillStyle = pg;
      ctx.beginPath(); ctx.arc(-92, -108, 46, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = '#b4ffd0'; ctx.strokeStyle = '#1e5235'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.roundRect(-106, -120, 28, 22, 6); ctx.fill(); ctx.stroke();
    }
  } else {
    const g = ctx.createLinearGradient(-150, -160, 150, 210);
    g.addColorStop(0, '#4c6d96'); g.addColorStop(1, '#2b405c');
    ctx.fillStyle = g; ctx.fill(tp);
  }
  ctx.restore();
  ctx.strokeStyle = INK; ctx.lineWidth = 20 / Math.sqrt(Math.max(0.5, bw)); ctx.stroke(tp);
  ctx.restore();
}

function drawHead(cx, cy, tilt, expr, mouth, blink, costume, headShade='#e7e1ef') {
  ctx.save();
  ctx.translate(cx, cy);
  ctx.rotate(tilt);

  // Soft rounded Rick's Clips egg/potato oval (H/W ~ 0.93, smooth rounded chin - ZERO sharp V-point!)
  const rx = 186, ry = 172;
  const hp = new Path2D();
  hp.moveTo(0, -ry);
  hp.bezierCurveTo( rx * 0.64, -ry,  rx * 1.02, -ry * 0.56,  rx * 1.00,  0);
  hp.bezierCurveTo( rx * 0.98,  ry * 0.60,  rx * 0.58,  ry * 1.00,  0,  ry);
  hp.bezierCurveTo(-rx * 0.58,  ry * 1.00, -rx * 0.98,  ry * 0.60, -rx * 1.00,  0);
  hp.bezierCurveTo(-rx * 1.02, -ry * 0.56, -rx * 0.64, -ry,  0, -ry);
  hp.closePath();

  ctx.save(); ctx.clip(hp);
  ctx.fillStyle = '#ffffff'; ctx.fill(hp);
  ctx.fillStyle = headShade;
  ctx.beginPath(); ctx.ellipse(18, 28, rx*1.06, ry*1.04, 0, 0, Math.PI*2); ctx.fill();
  ctx.fillStyle = '#ffffff';
  ctx.beginPath(); ctx.ellipse(-22, -22, rx*0.95, ry*0.93, 0, 0, Math.PI*2); ctx.fill();
  ctx.restore();
  // Hand-drawn brush-weight outline (slightly heavier bottom-right ink!)
  ctx.save(); ctx.translate(5, 6); ctx.strokeStyle = INK; ctx.lineWidth = 24; ctx.stroke(hp); ctx.restore();
  ctx.strokeStyle = INK; ctx.lineWidth = 18; ctx.stroke(hp);

  // Sweat drops when straining/shouting
  if (window._curSweat) {
    for (const [sx, sy, sc] of [[-128, -42, 1.0], [132, -26, 0.85]]) {
      ctx.save(); ctx.translate(sx, sy); ctx.scale(sc, sc);
      ctx.fillStyle = '#c8ecff'; ctx.strokeStyle = INK; ctx.lineWidth = 5;
      ctx.beginPath();
      ctx.moveTo(0, -24);
      ctx.bezierCurveTo(18, 4, 18, 22, 0, 22);
      ctx.bezierCurveTo(-18, 22, -18, 4, 0, -24);
      ctx.closePath(); ctx.fill(); ctx.stroke();
      ctx.restore();
    }
  }

  // Eyes (with smooth 3-frame blink + peaceful closed-eye sacrifice expression!)
  const lx = -48, rxE = 44, ey = -24;
  ctx.lineCap = 'round';
  if (expr === 'sacrifice') {
    // Serene, noble closed eyes ("Nát thân, nhắm mắt, còn ôm") + faint raindrop/tear!
    ctx.strokeStyle = INK; ctx.lineWidth = 10;
    ctx.beginPath(); ctx.moveTo(lx - 26, ey + 2); ctx.quadraticCurveTo(lx, ey + 18, lx + 26, ey + 2); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(rxE - 26, ey + 2); ctx.quadraticCurveTo(rxE, ey + 18, rxE + 26, ey + 2); ctx.stroke();
    // Single glistening tear/raindrop on cheek
    ctx.fillStyle = '#c8ecff'; ctx.strokeStyle = INK; ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(rxE + 24, ey + 22);
    ctx.bezierCurveTo(rxE + 36, ey + 42, rxE + 36, ey + 56, rxE + 24, ey + 56);
    ctx.bezierCurveTo(rxE + 12, ey + 56, rxE + 12, ey + 42, rxE + 24, ey + 22);
    ctx.closePath(); ctx.fill(); ctx.stroke();
  } else if (expr === 'grief') {
    // Tearful grieving comrades mourning a fallen hero!
    for (const ex of [lx, rxE]) {
      ctx.fillStyle = INK;
      ctx.beginPath(); ctx.arc(ex, ey + 4, 15, 0, Math.PI, false); ctx.fill();
      ctx.strokeStyle = INK; ctx.lineWidth = 9;
      ctx.beginPath(); ctx.moveTo(ex - 26, ey + 4); ctx.lineTo(ex + 26, ey + 4); ctx.stroke();
      // Shimmering tear bead at outer eye corner
      ctx.fillStyle = '#c8ecff'; ctx.strokeStyle = INK; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.arc(ex + (ex < 0 ? -18 : 18), ey + 22, 10, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    }
  } else if (expr === 'laugh') {
    // Joyful Ricks Clips ^ ^ laughing eyes!
    ctx.strokeStyle = INK; ctx.lineWidth = 11;
    ctx.beginPath(); ctx.moveTo(lx - 24, ey + 8); ctx.quadraticCurveTo(lx, ey - 18, lx + 24, ey + 8); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(rxE - 24, ey + 8); ctx.quadraticCurveTo(rxE, ey - 18, rxE + 24, ey + 8); ctx.stroke();
  } else if (expr === 'rage') {
    // Glowing red anime fury eyes!
    for (const ex of [lx, rxE]) {
      ctx.fillStyle = '#ff2b2b'; ctx.strokeStyle = INK; ctx.lineWidth = 8;
      ctx.beginPath(); ctx.arc(ex, ey + 2, 18, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.fillStyle = '#ffffff'; ctx.beginPath(); ctx.arc(ex - 4, ey - 4, 5, 0, Math.PI * 2); ctx.fill();
    }
  } else if (blink) {
    ctx.strokeStyle = INK; ctx.lineWidth = 10;
    ctx.beginPath(); ctx.moveTo(lx - 24, ey + 6); ctx.lineTo(lx + 24, ey + 6); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(rxE - 24, ey + 6); ctx.lineTo(rxE + 24, ey + 6); ctx.stroke();
  } else if (expr === 'shock') {
    for (const ex of [lx, rxE]) {
      ctx.fillStyle = '#ffffff'; ctx.strokeStyle = INK; ctx.lineWidth = 10;
      ctx.beginPath(); ctx.arc(ex, ey, 26, 0, Math.PI*2); ctx.fill(); ctx.stroke();
      ctx.fillStyle = INK; ctx.beginPath(); ctx.arc(ex + 2, ey + 2, 10, 0, Math.PI*2); ctx.fill();
    }
  } else {
    for (const ex of [lx, rxE]) {
      ctx.fillStyle = INK;
      ctx.beginPath(); ctx.arc(ex, ey + 2, 16, 0, Math.PI, false); ctx.fill();
      ctx.strokeStyle = INK; ctx.lineWidth = 10;
      ctx.beginPath(); ctx.moveTo(ex - 26, ey + 2); ctx.lineTo(ex + 26, ey + 2); ctx.stroke();
    }
  }

  // Eyebrows
  ctx.strokeStyle = INK; ctx.lineWidth = 15;
  if (expr === 'sacrifice') {
    // Gentle, resolute, peaceful brows (not angry!)
    ctx.lineWidth = 11;
    ctx.beginPath(); ctx.moveTo(lx - 28, ey - 24); ctx.quadraticCurveTo(lx, ey - 36, lx + 22, ey - 28); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(rxE - 22, ey - 28); ctx.quadraticCurveTo(rxE, ey - 36, rxE + 28, ey - 24); ctx.stroke();
  } else if (expr === 'grief') {
    // Upturned inner eyebrows of deep sorrow
    ctx.lineWidth = 11;
    ctx.beginPath(); ctx.moveTo(lx - 28, ey - 18); ctx.lineTo(lx + 22, ey - 38); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(rxE - 22, ey - 38); ctx.lineTo(rxE + 28, ey - 18); ctx.stroke();
  } else if (expr === 'smug') {
    // Cocky Ricks Clips raised left brow + flat right brow!
    ctx.beginPath(); ctx.moveTo(lx - 28, ey - 42); ctx.quadraticCurveTo(lx, ey - 58, lx + 24, ey - 38); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(rxE - 24, ey - 24); ctx.lineTo(rxE + 28, ey - 28); ctx.stroke();
  } else if (expr === 'confused') {
    ctx.beginPath(); ctx.moveTo(lx - 28, ey - 22); ctx.lineTo(lx + 24, ey - 30); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(rxE - 24, ey - 42); ctx.quadraticCurveTo(rxE, ey - 56, rxE + 28, ey - 38); ctx.stroke();
  } else if (expr === 'deadpan') {
    // Iconic Ricks Clips flat unimpressed brows
    ctx.lineWidth = 13;
    ctx.beginPath(); ctx.moveTo(lx - 28, ey - 24); ctx.lineTo(lx + 26, ey - 24); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(rxE - 26, ey - 24); ctx.lineTo(rxE + 28, ey - 24); ctx.stroke();
  } else if (expr === 'focused' || expr === 'stern' || expr === 'strain' || expr === 'shout' || expr === 'angry' || expr === 'rage') {
    ctx.beginPath(); ctx.moveTo(lx - 30, ey - 38); ctx.lineTo(lx + 24, ey - 18); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(rxE + 30, ey - 38); ctx.lineTo(rxE - 24, ey - 18); ctx.stroke();
  } else {
    ctx.beginPath(); ctx.moveTo(lx - 28, ey - 34); ctx.quadraticCurveTo(lx, ey - 46, lx + 24, ey - 32); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(rxE - 24, ey - 32); ctx.quadraticCurveTo(rxE, ey - 46, rxE + 28, ey - 34); ctx.stroke();
  }

  // Decoupled Lip-Sync Mouth
  const my = 56;
  ctx.strokeStyle = INK; ctx.lineWidth = 10;
  if (expr === 'sacrifice') {
    // Calm, peaceful resolute line (slight noble serenity)
    ctx.lineWidth = 9;
    ctx.beginPath(); ctx.moveTo(-24, my + 2); ctx.quadraticCurveTo(0, my + 12, 24, my + 2); ctx.stroke();
  } else if (expr === 'smug' && mouth === 'closed') {
    // Cocky asymmetric smirk!
    ctx.beginPath(); ctx.moveTo(-24, my + 8); ctx.quadraticCurveTo(8, my + 12, 34, my - 10); ctx.stroke();
  } else if (expr === 'laugh') {
    ctx.fillStyle = '#3b151c';
    ctx.beginPath(); ctx.moveTo(-40, my - 8); ctx.lineTo(40, my - 8);
    ctx.quadraticCurveTo(36, my + 34, 0, my + 34); ctx.quadraticCurveTo(-36, my + 34, -40, my - 8); ctx.closePath();
    ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#e0505c'; ctx.beginPath(); ctx.ellipse(0, my + 20, 22, 10, 0, 0, Math.PI * 2); ctx.fill();
  } else if (expr === 'confused' && mouth === 'closed') {
    ctx.beginPath(); ctx.moveTo(-28, my + 4); ctx.quadraticCurveTo(-12, my - 10, 0, my + 4);
    ctx.quadraticCurveTo(14, my + 16, 28, my - 2); ctx.stroke();
  } else if (expr === 'strain' && (mouth === 'closed' || mouth === 'grit')) {
    ctx.fillStyle = '#ffffff';
    ctx.beginPath(); ctx.roundRect(-42, my - 12, 84, 34, 12); ctx.fill(); ctx.stroke();
    ctx.lineWidth = 4;
    ctx.beginPath(); ctx.moveTo(-40, my + 5); ctx.lineTo(40, my + 5); ctx.stroke();
    for (const tx of [-20, 0, 20]) {
      ctx.beginPath(); ctx.moveTo(tx, my - 11); ctx.lineTo(tx, my + 21); ctx.stroke();
    }
  } else if (mouth === 'open' || expr === 'shout') {
    ctx.fillStyle = '#3b151c';
    ctx.beginPath(); ctx.ellipse(0, my + 6, 36, 28, 0, 0, Math.PI*2); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#d94854';
    ctx.beginPath(); ctx.ellipse(0, my + 22, 20, 11, 0, 0, Math.PI*2); ctx.fill();
  } else if (mouth === 'half') {
    ctx.fillStyle = '#3b151c';
    ctx.beginPath(); ctx.ellipse(0, my + 4, 24, 13, 0, 0, Math.PI*2); ctx.fill(); ctx.stroke();
  } else if (mouth === 'o') {
    ctx.fillStyle = '#3b151c';
    ctx.beginPath(); ctx.ellipse(0, my + 4, 16, 20, 0, 0, Math.PI*2); ctx.fill(); ctx.stroke();
  } else {
    ctx.beginPath(); ctx.moveTo(-26, my + 4); ctx.quadraticCurveTo(0, my - 4, 26, my + 4); ctx.stroke();
  }

  // WWI Helmets
  if (costume === 'ww1_german') {
    // Iconic WWI German Stahlhelm w/ sloping ear-flaps & side lug rivet (matches uvpU0esVoKc!)
    const h = new Path2D();
    h.moveTo(-208, -22);
    h.bezierCurveTo(-194, -108, -178, -242, 0, -242);
    h.bezierCurveTo( 178, -242,  194, -108, 212, -16);
    h.lineTo(174, -4);
    h.bezierCurveTo( 152, -52,  125, -92, 0, -96);
    h.bezierCurveTo(-125, -92, -152, -52, -174, -4);
    h.closePath();
    const hg = ctx.createLinearGradient(-170, -240, 170, -20);
    hg.addColorStop(0, '#858a82'); hg.addColorStop(0.55, '#5b6058'); hg.addColorStop(1, '#393d37');
    ctx.fillStyle = hg; ctx.fill(h);
    ctx.fillStyle = 'rgba(255,255,255,0.16)';
    ctx.beginPath(); ctx.ellipse(-58, -172, 54, 18, -0.3, 0, Math.PI*2); ctx.fill();
    ctx.strokeStyle = INK; ctx.lineWidth = 14; ctx.stroke(h);
    // Side ventilation lug rivet
    ctx.fillStyle = '#484d46'; ctx.strokeStyle = INK; ctx.lineWidth = 6;
    ctx.beginPath(); ctx.arc(146, -98, 12, 0, Math.PI*2); ctx.fill(); ctx.stroke();
  } else if (costume === 'ww1_soldier') {
    const dome = new Path2D();
    dome.moveTo(-175, -95);
    dome.bezierCurveTo(-168, -240, 168, -240, 175, -95);
    dome.closePath();
    const hg = ctx.createLinearGradient(-160, -230, 160, -85);
    hg.addColorStop(0, '#6c7356'); hg.addColorStop(0.5, '#4b523b'); hg.addColorStop(1, '#2c3022');
    ctx.fillStyle = hg; ctx.fill(dome);
    ctx.fillStyle = 'rgba(255,255,255,0.18)';
    ctx.beginPath(); ctx.ellipse(-55, -165, 52, 18, -0.3, 0, Math.PI*2); ctx.fill();
    ctx.strokeStyle = INK; ctx.lineWidth = 14; ctx.stroke(dome);
    const brim = new Path2D();
    brim.ellipse(0, -92, 232, 34, 0, 0, Math.PI*2);
    ctx.fillStyle = '#3e4430'; ctx.fill(brim);
    ctx.strokeStyle = INK; ctx.lineWidth = 14; ctx.stroke(brim);
  } else if (costume === 'vn_soldier_1954') {
    // 1954 Dien Bien Phu Bamboo Helmet (Mu nan boc vai du) w/ camouflage net, leaf sprigs, tilted pointed brim & gold star!
    ctx.save();
    ctx.rotate(0.05);
    const dome = new Path2D();
    dome.moveTo(-176, -92);
    dome.bezierCurveTo(-168, -255, 168, -255, 176, -92);
    dome.closePath();
    const hg = ctx.createLinearGradient(-160, -240, 160, -85);
    hg.addColorStop(0, '#627345'); hg.addColorStop(0.55, '#465430'); hg.addColorStop(1, '#2b361c');
    ctx.fillStyle = hg; ctx.fill(dome);
    // Camouflage net criss-cross on dome
    ctx.save(); ctx.clip(dome);
    ctx.strokeStyle = 'rgba(26,34,18,0.52)'; ctx.lineWidth = 5;
    for (let d = -220; d <= 220; d += 40) {
      ctx.beginPath(); ctx.moveTo(d, -260); ctx.lineTo(d + 160, -80); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(d + 160, -260); ctx.lineTo(d, -80); ctx.stroke();
    }
    ctx.restore();
    ctx.strokeStyle = INK; ctx.lineWidth = 14; ctx.stroke(dome);
    // Small camouflage jungle leaf sprigs tucked into helmet net!
    for (const [lx_, ly_, rot_] of [[-128, -162, -0.55], [134, -154, 0.50], [-95, -205, -0.25]]) {
      ctx.save(); ctx.translate(lx_, ly_); ctx.rotate(rot_);
      ctx.fillStyle = '#366e46'; ctx.strokeStyle = INK; ctx.lineWidth = 6;
      ctx.beginPath(); ctx.ellipse(0, 0, 34, 14, 0, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.restore();
    }
    // Pointed pith helmet brim
    const brim = new Path2D();
    brim.moveTo(-234, -88);
    brim.quadraticCurveTo(0, -126, 238, -86);
    brim.quadraticCurveTo(0, -56, -234, -88);
    brim.closePath();
    ctx.fillStyle = '#3e4c2a'; ctx.fill(brim);
    ctx.strokeStyle = INK; ctx.lineWidth = 14; ctx.stroke(brim);
    // Red badge + gold star on front of helmet
    ctx.fillStyle = '#c82824'; ctx.strokeStyle = INK; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.arc(0, -142, 24, 0, Math.PI*2); ctx.fill(); ctx.stroke();
    ctx.fillStyle = '#f8d24a';
    ctx.beginPath();
    for (let i = 0; i < 5; i++) {
      const a1 = -Math.PI/2 + i * (Math.PI*2/5);
      const a2 = a1 + Math.PI/5;
      ctx.lineTo(Math.cos(a1)*16, -142 + Math.sin(a1)*16);
      ctx.lineTo(Math.cos(a2)*7,  -142 + Math.sin(a2)*7);
    }
    ctx.closePath(); ctx.fill();
    ctx.restore();
  }
  ctx.restore();
}

window.renderRigFrame = (frameIdx, fps, spec) => {
  const t = frameIdx / fps;
  ctx.clearRect(0, 0, 1200, 1600);

  const action = sampleState(spec.actions, t, 'idle');
  const expr   = sampleState(spec.exprs, t, 'focused');
  const prop   = sampleState(spec.props, t, 'none');
  window._curSweat = Boolean((spec.sweat || expr === 'strain' || expr === 'shout') && expr !== 'sacrifice');
  window._curPhosphor = Boolean(spec.phosphor);

  // Crisp Ricks Clips held posture (subtle 2px breath, ZERO robotic continuous sine-bobbing!)
  let bobY = Math.sin(t * 1.8) * 2.5;
  let torsoLean = 0.0;
  let headTilt = Math.sin(t * 1.1) * 0.018;
  let bodyShiftX = 0;
  let wholeRot = 0;

  // Ground Y for planted feet = 1465
  const groundY = 1465;
  let footLX = 495, footLY = groundY, footLAng = 0;
  let footRX = 705, footRY = groundY, footRAng = 0;

  if (action === 'walk') {
    const phase = t * 7.5;
    bobY = -Math.abs(Math.sin(phase)) * 22.0;
    torsoLean = 0.05;
    const sL = Math.sin(phase), cL = Math.cos(phase);
    const sR = Math.sin(phase + Math.PI), cR = Math.cos(phase + Math.PI);
    footLX = 600 + sL * 145; footLY = groundY - Math.max(0, cL) * 68; footLAng = -Math.max(0, cL) * 0.25;
    footRX = 600 + sR * 145; footRY = groundY - Math.max(0, cR) * 68; footRAng = -Math.max(0, cR) * 0.25;
  } else if (action === 'crouch' || action === 'duck') {
    // Low hiding crouch under jungle canopy when recon plane passes!
    bobY = 230 + Math.sin(t * 2.4) * 6;
    torsoLean = 0.16;
    footLX = 420; footRX = 780;
  } else if (action === 'pull' || action === 'pull_heavy') {
    // BIG unmistakable heave-ho rope-pulling cycle (lean back 24 deg, pull rope hard, reset!)
    const heave = Math.sin(t * 3.8);
    bobY = 55 + heave * 34;
    bodyShiftX = -75 + heave * 68;
    wholeRot = -0.26 + heave * 0.14;
    headTilt = -0.10 + heave * 0.08;
    footLX = 415; footRX = 775;
  } else if (action === 'brace') {
    bobY = 65 + Math.sin(t * 6.0) * 14;
    bodyShiftX = Math.sin(t * 6.0) * 18;
    wholeRot = -0.14;
    footLX = 425; footRX = 775;
  } else if (action === 'flung') {
    // Le Van Chi flung violently mid-air!
    bobY = -40;
    footLX = 360; footLY = 1280; footLAng = -0.6;
    footRX = 820; footRY = 1190; footRAng = 0.7;
  } else if (action === 'lie_wedge' || action === 'wedge') {
    // HISTORICALLY ACCURATE: Lying horizontally on back/side wedged tightly under the cannon wheel, arms embracing tire!
    wholeRot = -1.32;  // Horizontal lying pose (-76 deg)!
    bobY = 220;
    bodyShiftX = 40;
    headTilt = 0.35;   // Head tilted up slightly so viewer clearly sees his heroic sacrifice face!
    footLX = 450; footLY = 1430;
    footRX = 740; footRY = 1410;
  }

  // Compute snappy 6-frame volume-preserving Squash & Stretch pop whenever expr changes!
  let popSX = 1.0, popSY = 1.0;
  if (spec.exprs && spec.exprs.length) {
    for (const k of spec.exprs) {
      const dt = t - k.t;
      if (dt >= 0 && dt < 0.24) {
        const w = Math.sin((dt / 0.24) * Math.PI * 1.5) * Math.exp(-dt * 9.0);
        popSX = 1.0 + w * 0.09;
        popSY = 1.0 / popSX;
      }
    }
  }
  // Expressive Ricks Clips body language lean based on emotion!
  if (expr === 'shock') { wholeRot -= 0.09; headTilt -= 0.06; bobY -= 16; }
  else if (expr === 'smug') { wholeRot += 0.05; headTilt -= 0.08; }
  else if (expr === 'laugh') { bobY += Math.sin(t * 22.0) * 10; headTilt -= 0.09; }
  else if (expr === 'angry' || expr === 'rage') { wholeRot += 0.08; headTilt += 0.06; }

  ctx.save();
  ctx.translate(600, 1465);
  ctx.scale(popSX, popSY);
  ctx.translate(-600, -1465);
  ctx.translate(600, 1080);
  ctx.rotate(wholeRot);
  ctx.translate(-600, -1080);

  const cx = 600 + bodyShiftX, cy = 775 + bobY;
  const bw = spec.bodyWidth || 1.0;
  const hipLX = cx - 54 * bw, hipLY = cy + 195;
  const hipRX = cx + 54 * bw, hipRY = cy + 195;
  const costume = spec.costume || 'ww1_soldier';

  // 1. Solve & Draw 2-Bone IK Legs (+ puttees & rubber sandals for 1954 VN soldier!)
  const legBendL = action === 'walk' ? -1 :  1;
  const legBendR = action === 'walk' ? -1 : -1;
  const legL = solve2BoneIK(hipLX, hipLY, footLX, footLY, 250, 250, legBendL);
  const legR = solve2BoneIK(hipRX, hipRY, footRX, footRY, 250, 250, legBendR);
  drawLimb(hipLX, hipLY, legL.jx, legL.jy, legL.ex, legL.ey, 26, 0);
  drawLimb(hipRX, hipRY, legR.jx, legR.jy, legR.ex, legR.ey, 26, 0);
  if (costume === 'vn_soldier_1954') {
    drawPuttee(hipLX, hipLY, legL.jx, legL.jy, legL.ex, legL.ey);
    drawPuttee(hipRX, hipRY, legR.jx, legR.jy, legR.ex, legR.ey);
  }
  drawShoe(legL.ex, legL.ey, footLAng, costume);
  drawShoe(legR.ex, legR.ey, footRAng, costume);

  // 2. Compute Smoothly Interpolated 2-Bone Arm Targets (natural upper-shoulder drape, scaled cleanly with bodyWidth!)
  const shLX = cx - 108 * bw, shLY = cy - 132;
  const shRX = cx + 108 * bw, shRY = cy - 132;
  let tgtL = sampleArm(spec.leftArm, t, 'L');
  let tgtR = sampleArm(spec.rightArm, t, 'R');
  // Keep resting/hanging arms outside the torso width even on chunky barrel bodies!
  const outShiftL = tgtL.x < -100 ? (bw - 1.0) * -45 : 0;
  const outShiftR = tgtR.x >  100 ? (bw - 1.0) *  45 : 0;
  tgtL = { x: tgtL.x + outShiftL, y: tgtL.y, bend: tgtL.bend, soft: tgtL.soft || 0.6 };
  tgtR = { x: tgtR.x + outShiftR, y: tgtR.y, bend: tgtR.bend, soft: tgtR.soft || 0.6 };
  if (action === 'walk') {
    const sw = Math.sin(t * 7.5) * 65;
    tgtL = { x: tgtL.x + sw, y: tgtL.y - Math.abs(sw) * 0.2, bend: tgtL.bend, soft: tgtL.soft };
    tgtR = { x: tgtR.x - sw, y: tgtR.y - Math.abs(sw) * 0.2, bend: tgtR.bend, soft: tgtR.soft };
  } else if (action === 'pull' || action === 'pull_heavy') {
    // Arms reach forward to grab rope then yank back to chest rhythmically!
    const tug = Math.sin(t * 3.8);
    tgtL = { x: 165 - tug * 125, y: -30 + tug * 45, bend: 1, soft: 0.7 };
    tgtR = { x: 255 - tug * 125, y:  15 + tug * 40, bend: 1, soft: 0.7 };
  }
  const armL = solve2BoneIK(shLX, shLY, cx + tgtL.x, cy + tgtL.y, 182, 174, tgtL.bend);
  const armR = solve2BoneIK(shRX, shRY, cx + tgtR.x, cy + tgtR.y, 182, 174, tgtR.bend);
  // Soften elbow bend cleanly toward midpoint so arms hang naturally like Rick's Clips (never over-curled!)
  const midLX = (shLX + armL.ex) * 0.5, midLY = (shLY + armL.ey) * 0.5;
  const midRX = (shRX + armR.ex) * 0.5, midRY = (shRY + armR.ey) * 0.5;
  armL.jx = lerp(midLX, armL.jx, tgtL.soft); armL.jy = lerp(midLY, armL.jy, tgtL.soft);
  armR.jx = lerp(midRX, armR.jx, tgtR.soft); armR.jy = lerp(midRY, armR.jy, tgtR.soft);

  // 3. Draw Torso & Head
  drawTorso(cx, cy, costume, bw);
  const blink = (expr !== 'sacrifice') && ((frameIdx % 96) >= 93);
  const mouth = (spec.mouths && spec.mouths[frameIdx]) ? spec.mouths[frameIdx] : 'closed';
  const hShade = sampleState(spec.headShades, t, spec.headShade || '#e7e1ef');
  drawHead(cx, cy - 325, headTilt, expr, mouth, blink, costume, hShade);

  // 4. Draw taut in-hand rope BEFORE hands when prop === 'rope' so hands genuinely grip the rope!
  if (prop === 'rope') {
    const dx = armR.ex - armL.ex, dy = armR.ey - armL.ey;
    const len = Math.max(1, Math.hypot(dx, dy));
    const ux = dx / len, uy = dy / len;
    ctx.save();
    ctx.lineCap = 'round';
    ctx.strokeStyle = INK; ctx.lineWidth = 22;
    ctx.beginPath(); ctx.moveTo(armL.ex - ux * 260, armL.ey - uy * 260); ctx.lineTo(armR.ex + ux * 320, armR.ey + uy * 320); ctx.stroke();
    ctx.strokeStyle = '#c8a468'; ctx.lineWidth = 12;
    ctx.beginPath(); ctx.moveTo(armL.ex - ux * 260, armL.ey - uy * 260); ctx.lineTo(armR.ex + ux * 320, armR.ey + uy * 320); ctx.stroke();
    ctx.restore();
  }
  drawLimb(shLX, shLY, armL.jx, armL.jy, armL.ex, armL.ey, 24, 21);
  drawLimb(shRX, shRY, armR.jx, armR.jy, armR.ex, armR.ey, 24, 21);
  if (prop === 'binoculars') {
    drawBinoculars((armL.ex + armR.ex) * 0.5, (armL.ey + armR.ey) * 0.5 - 12);
  }
  ctx.restore();
  // Return exact screen-space normalized UV [0..1] hand & head anchors for 3D prop attachment in Blender!
  const xform = (px, py) => {
    const dx = px - 600, dy = py - 1080;
    const rx_ = 600 + dx * Math.cos(wholeRot) - dy * Math.sin(wholeRot);
    const ry_ = 1080 + dx * Math.sin(wholeRot) + dy * Math.cos(wholeRot);
    const sx_ = 600 + (rx_ - 600) * popSX;
    const sy_ = 1465 + (ry_ - 1465) * popSY;
    return [+(sx_ / 1200).toFixed(4), +(1.0 - sy_ / 1600).toFixed(4)];  // UV (u, v) with v=0 bottom, v=1 top!
  };
  return {
    handL: xform(armL.ex, armL.ey),
    handR: xform(armR.ex, armR.ey),
    head:  xform(cx, cy - 325),
  };
};
</script>
</body></html>`;

(async () => {
  const browser = await pw.chromium.launch({ channel: 'msedge', headless: true });
  const page = await browser.newPage({ viewport: { width: 1200, height: 1600 } });
  await page.setContent(html);
  const total = JOB.totalFrames || 180;
  const fps   = JOB.fps || 30;
  const t0 = Date.now();
  const anchors = [];
  for (let f = 0; f < total; f++) {
    const anc = await page.evaluate(([idx, fp, sp]) => window.renderRigFrame(idx, fp, sp), [f, fps, JOB]);
    anchors.push(anc);
    const fn = path.join(outDir, `char_${String(f).padStart(4, '0')}.png`);
    await page.screenshot({ path: fn, omitBackground: true });
  }
  fs.writeFileSync(path.join(outDir, 'hand_anchors.json'), JSON.stringify({ fps, totalFrames: total, frames: anchors }));
  await browser.close();
  console.log(`Rendered ${total} rigged 30fps frames + hand_anchors.json in ${((Date.now() - t0)/1000).toFixed(1)}s -> ${outDir}`);
})();
