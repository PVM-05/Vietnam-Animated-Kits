import React, {useMemo} from 'react';
import * as THREE from 'three';
import {ThreeCanvas} from '@remotion/three';
import {AbsoluteFill, useVideoConfig} from 'remotion';

// Deterministic 2D value noise & FBM
function hash2(x: number, y: number): number {
  const s = Math.sin(x * 127.1 + y * 311.7) * 43758.5453123;
  return s - Math.floor(s);
}
function smoothNoise(x: number, y: number): number {
  const ix = Math.floor(x), iy = Math.floor(y);
  const fx = x - ix, fy = y - iy;
  const ux = fx * fx * (3 - 2 * fx);
  const uy = fy * fy * (3 - 2 * fy);
  const a = hash2(ix, iy);
  const b = hash2(ix + 1, iy);
  const c = hash2(ix, iy + 1);
  const d = hash2(ix + 1, iy + 1);
  return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy;
}
function fbm(x: number, y: number, oct = 4): number {
  let v = 0, amp = 0.5, freq = 1;
  for (let i = 0; i < oct; i++) {
    v += amp * smoothNoise(x * freq, y * freq);
    freq *= 2.03;
    amp *= 0.5;
  }
  return v;
}
function clamp01(v: number): number {
  return v < 0 ? 0 : v > 1 ? 1 : v;
}
function smoothstep(e0: number, e1: number, x: number): number {
  const t = clamp01((x - e0) / (e1 - e0));
  return t * t * (3 - 2 * t);
}

// ---------- 1. PAINTERLY DOMAIN-WARPED FBM CLOUDY SKY (Zero oval artifacts!) ----------
function makePainterlySkyTexture(): THREE.CanvasTexture {
  const W = 540, H = 960;
  const c = document.createElement('canvas');
  c.width = W;
  c.height = H;
  const ctx = c.getContext('2d')!;
  const img = ctx.createImageData(W, H);

  for (let py = 0; py < H; py++) {
    const v = py / H; // 0 = top, 1 = bottom
    // Sky occupies top 65% of backdrop
    const skyV = clamp01(v / 0.65);
    // Perspective squash: clouds flatten horizontally as they approach horizon
    const perspY = Math.pow(skyV, 1.85) * 4.8;

    for (let px = 0; px < W; px++) {
      const u = px / W;

      // Base sky color: deep vivid cobalt blue top-right -> softer sky blue -> pale warm-blue horizon
      let sr = 22 + skyV * 175;
      let sg = 112 + skyV * 102;
      let sb = 228 + skyV * 8;

      // Domain-warped painterly FBM cloud density
      const wx = fbm(u * 2.8 + 1.2, perspY * 1.4 + 2.1, 3) * 1.1;
      const wy = fbm(u * 2.8 + 5.7, perspY * 1.4 + 8.3, 3) * 0.7;
      const nMain = fbm(u * 2.6 + wx, perspY * 1.65 + wy, 4);
      const nDetail = fbm(u * 6.5 - wx * 0.6, perspY * 3.8 + wy * 0.6, 3);
      let cloud = nMain * 0.78 + nDetail * 0.22;

      // Shape cloud coverage: dramatic sweeping clouds with vivid cobalt-blue patch top-right & mid-right
      const blueHole1 = Math.exp(-((u - 0.85) ** 2 / 0.018 + (v - 0.14) ** 2 / 0.014));
      const blueHole2 = Math.exp(-((u - 0.99) ** 2 / 0.010 + (v - 0.37) ** 2 / 0.008));
      const lowerBoost = smoothstep(0.24, 0.56, v) * 0.44;
      const leftBoost = (1 - u) * 0.18;

      cloud = cloud + lowerBoost + leftBoost - blueHole1 * 0.68 - blueHole2 * 0.52;
      const cov = smoothstep(0.43, 0.64, cloud);

      // Higher-contrast dramatic cloud lighting: bright cream tops (#f6f6fa) & rich slate-lavender bellies (#565f88)
      const nShifted = fbm(u * 2.6 + wx - 0.12, perspY * 1.65 + wy - 0.24, 4);
      const belly = smoothstep(0.40, 0.62, nMain - (nShifted - 0.5) * 0.52 + smoothstep(0.16, 0.56, v) * 0.22);
      const streak = smoothstep(0.48, 0.72, fbm(u * 3.2 + 3.1, perspY * 2.9 + 1.4, 3));
      const shade = clamp01(belly * 0.58 + streak * 0.62);

      const cr = 247 * (1 - shade) + 84 * shade;
      const cg = 247 * (1 - shade) + 92 * shade;
      const cb = 252 * (1 - shade) + 134 * shade;

      let r = sr * (1 - cov) + cr * cov;
      let g = sg * (1 - cov) + cg * cov;
      let b = sb * (1 - cov) + cb * cov;

      // Subtle warm horizon haze near v = 0.55..0.66
      const hz = smoothstep(0.50, 0.65, v) * 0.36;
      r = r * (1 - hz) + 235 * hz;
      g = g * (1 - hz) + 225 * hz;
      b = b * (1 - hz) + 220 * hz;

      const idx = (py * W + px) * 4;
      img.data[idx] = Math.round(clamp01(r / 255) * 255);
      img.data[idx + 1] = Math.round(clamp01(g / 255) * 255);
      img.data[idx + 2] = Math.round(clamp01(b / 255) * 255);
      img.data[idx + 3] = 255;
    }
  }
  ctx.putImageData(img, 0, 0);

  // Soft rising distant smoke plumes (left horizon & behind soldier right-center)
  const smokePlume = (pts: [number, number, number, number][], col: string) => {
    for (const [x, y, rx, a] of pts) {
      const g = ctx.createRadialGradient(x, y, rx * 0.1, x, y, rx);
      g.addColorStop(0, col);
      g.addColorStop(1, 'rgba(145, 134, 132, 0)');
      ctx.save();
      ctx.globalAlpha = a;
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(x, y, rx, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }
  };
  // Right-center rising smoke column positioned cleanly to the LEFT of the soldier (matching ref!)
  smokePlume([
    [352, 590, 18, 0.68],
    [356, 558, 24, 0.65],
    [362, 524, 28, 0.55],
    [372, 490, 34, 0.38],
  ], '#958886');
  // Far-left drifting smoke
  smokePlume([
    [22, 540, 48, 0.45],
    [55, 505, 52, 0.32],
  ], '#8e8385');

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

// ---------- 2. ORGANIC INTERLOCKING BARK TEXTURE + SCULPTED GNARLED TRUNK ----------
function makeBarkTexture(): {map: THREE.CanvasTexture; bump: THREE.CanvasTexture} {
  const W = 1024, H = 1024;
  const c = document.createElement('canvas');
  c.width = W;
  c.height = H;
  const ctx = c.getContext('2d')!;
  const b = document.createElement('canvas');
  b.width = W;
  b.height = H;
  const bctx = b.getContext('2d')!;

  const img = ctx.createImageData(W, H);
  const bimg = bctx.createImageData(W, H);

  for (let py = 0; py < H; py++) {
    const v = py / H;
    for (let px = 0; px < W; px++) {
      const u = px / W;
      const ang = u * Math.PI * 2;
      const cx = Math.cos(ang), cz = Math.sin(ang);

      // Deep continuous interlocking vertical bark flutes with razor-sharp dark V-fissures (matching ref!)
      const warpA = fbm(cx * 2.0 + 3.1, v * 3.8 + cz * 2.0, 4) * 1.15;
      const warpB = fbm(cx * 4.2 + 8.3, v * 8.5 - cz * 4.2, 3) * 0.42;
      const f1 = Math.abs(Math.sin(ang * 16 + warpA * 4.2));
      const f2 = Math.abs(Math.sin(ang * 24 - warpA * 3.2 + warpB * 2.8));
      const ridge = f1 * 0.68 + f2 * 0.32;
      // Strong dark vertical crevices + crisp pale tan-ochre sunlit bark ridges
      const fissure = smoothstep(0.24, 0.62, ridge);
      const grain = fbm(u * 90, v * 46, 3);
      const val = clamp01(fissure * (0.72 + grain * 0.38));

      // Pale sunlit weathered tan-beige ridges (#e6cca2) + deep espresso-black crevices (#120b07)
      const r = Math.round(14 + val * 218);
      const g = Math.round(9 + val * 184);
      const bl = Math.round(6 + val * 138);

      const idx = (py * W + px) * 4;
      img.data[idx] = r;
      img.data[idx + 1] = g;
      img.data[idx + 2] = bl;
      img.data[idx + 3] = 255;

      const bv = Math.round(val * 255);
      bimg.data[idx] = bv;
      bimg.data[idx + 1] = bv;
      bimg.data[idx + 2] = bv;
      bimg.data[idx + 3] = 255;
    }
  }
  ctx.putImageData(img, 0, 0);
  bctx.putImageData(bimg, 0, 0);

  // Two distinct smooth chipped/peeled bark patches on the front-right of trunk (matching ref!)
  const scar = (sx: number, sy: number, rx: number, ry: number, rot: number, col: string) => {
    ctx.save();
    ctx.translate(sx, sy);
    ctx.rotate(rot);
    ctx.fillStyle = col;
    ctx.beginPath();
    ctx.ellipse(0, 0, rx, ry, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = '#18100a';
    ctx.lineWidth = 5;
    ctx.stroke();
    ctx.restore();
  };
  scar(W * 0.30, H * 0.45, 22, 62, 0.08, '#776c66');
  scar(W * 0.31, H * 0.24, 18, 36, -0.05, '#a88c6a');

  const map = new THREE.CanvasTexture(c);
  map.wrapS = THREE.RepeatWrapping;
  map.wrapT = THREE.ClampToEdgeWrapping;
  map.colorSpace = THREE.SRGBColorSpace;

  const bump = new THREE.CanvasTexture(b);
  bump.wrapS = THREE.RepeatWrapping;
  bump.wrapT = THREE.ClampToEdgeWrapping;
  return {map, bump};
}

function makeFlutedTreeGeometry(): THREE.BufferGeometry {
  const segR = 96;
  const segH = 88;
  const H = 5.15;
  const geo = new THREE.CylinderGeometry(0.46, 0.78, H, segR, segH, false);
  const pos = geo.attributes.position;

  for (let i = 0; i < pos.count; i++) {
    const vx = pos.getX(i);
    const vy = pos.getY(i);
    const vz = pos.getZ(i);
    const t = (vy + H / 2) / H; // 0 = base, 1 = top
    const r0 = Math.hypot(vx, vz);
    if (r0 < 0.001) continue;
    const ang = Math.atan2(vz, vx);

    // Flared grooved root base -> graceful taper -> smooth trumpet flare into gnarled top crown (no bulbous pinch!)
    let profile = 1.0;
    if (t < 0.14) {
      const k = 1 - t / 0.14;
      profile += k * k * 0.22;
    } else if (t > 0.76) {
      const k = (t - 0.76) / 0.24;
      profile += k * k * 0.34;
    }

    // Deep continuous interlocking bark flutes matching texture
    const warp = fbm(Math.cos(ang) * 2.0 + 3.1, t * 3.8 + Math.sin(ang) * 2.0, 3) * 1.15;
    const f1 = Math.abs(Math.sin(ang * 16 + warp * 4.2));
    const f2 = Math.abs(Math.sin(ang * 24 - warp * 3.2));
    const ridge = f1 * 0.68 + f2 * 0.32 - 0.52;
    const fluteAmp = 0.095 + (t < 0.14 ? 0.04 * (1 - t / 0.14) : 0) + (t > 0.78 ? 0.03 * ((t - 0.78) / 0.22) : 0);

    // Subtle natural lean right as trunk rises
    const leanX = t * 0.22 + Math.sin(t * 2.5) * 0.04;
    const rNew = r0 * profile + ridge * fluteAmp;

    pos.setXYZ(i, Math.cos(ang) * rNew + leanX, vy, Math.sin(ang) * rNew);
  }
  geo.computeVertexNormals();
  return geo;
}

// ---------- 3. SCULPTED UNDULATING MUD TERRAIN ----------
function mudHeightAt(x: number, z: number): number {
  const h1 = Math.sin(x * 0.45 + 0.8) * Math.cos(z * 0.42 - 0.3) * 0.26;
  const h2 = Math.sin(x * 0.9 - z * 0.65) * 0.10;
  const h3 = (fbm(x * 0.35 + 10, z * 0.35 + 10, 3) - 0.5) * 0.32;
  // Shallow crater hollow in mid-distance for sky-reflecting puddle
  const dPuddle = Math.hypot((x + 0.2) * 0.52, (z + 4.8) * 0.85);
  const crater = dPuddle < 2.6 ? -0.38 * Math.cos((dPuddle / 2.6) * Math.PI * 0.5) : 0;
  // Soft rolling foreground mound near bottom of screen
  const fgMound = z > 1.2 ? Math.sin((z - 1.2) * 0.65) * 0.26 : 0;
  return h1 + h2 + h3 + crater + fgMound;
}

function makeMudGeometry(): THREE.BufferGeometry {
  const geo = new THREE.PlaneGeometry(60, 56, 130, 120);
  geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i);
    const z = pos.getZ(i);
    pos.setY(i, mudHeightAt(x, z));
  }
  geo.computeVertexNormals();
  return geo;
}

function makeMudTexture(): THREE.CanvasTexture {
  const S = 512;
  const c = document.createElement('canvas');
  c.width = S;
  c.height = S;
  const ctx = c.getContext('2d')!;
  const g = ctx.createLinearGradient(0, 0, S, S);
  g.addColorStop(0, '#a66e50');
  g.addColorStop(0.5, '#915c42');
  g.addColorStop(1, '#794a36');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, S, S);

  for (let i = 0; i < 80; i++) {
    const x = hash2(i, 1) * S;
    const y = hash2(i, 2) * S;
    const rx = 40 + hash2(i, 3) * 95;
    const ry = 14 + hash2(i, 4) * 32;
    ctx.fillStyle = i % 2 === 0 ? 'rgba(196, 138, 102, 0.14)' : 'rgba(58, 35, 28, 0.16)';
    ctx.beginPath();
    ctx.ellipse(x, y, rx, ry, (hash2(i, 5) - 0.5) * 0.35, 0, Math.PI * 2);
    ctx.fill();
  }
  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(4, 4);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

// ---------- 4. EXACT BRITISH WW1 BRODIE SOLDIER CARD (1200x1800 crisp Canvas2D) ----------
function makeBrodieSoldierTexture(): THREE.CanvasTexture {
  const W = 1200, H = 1800;
  const c = document.createElement('canvas');
  c.width = W;
  c.height = H;
  const ctx = c.getContext('2d')!;
  ctx.clearRect(0, 0, W, H);

  const INK = '#231718';
  const cx = 560;

  const strokePath = (pts: [number, number][], width: number, col = INK) => {
    ctx.save();
    ctx.strokeStyle = col;
    ctx.lineWidth = width;
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.beginPath();
    ctx.moveTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
    ctx.stroke();
    ctx.restore();
  };

  // A. WIDE STRAIGHT A-FRAME STICK LEGS (matching ref exact stance & thickness)
  const hipY = 1090;
  const footY = 1655;
  strokePath([[cx - 38, hipY], [cx - 255, footY]], 19, INK);
  strokePath([[cx - 255, footY], [cx - 295, footY + 14]], 18, INK);
  strokePath([[cx + 55, hipY], [cx + 275, footY + 6]], 19, INK);
  strokePath([[cx + 275, footY + 6], [cx + 318, footY - 2]], 18, INK);

  // B. UPRIGHT POINTED WOODEN-HANDLED SAW/SPEAR TOOL ON VIEWER'S RIGHT
  const toolX = cx + 188;
  ctx.save();
  // Pointed metallic spear/bayonet blade tip above helmet
  ctx.fillStyle = '#2d2624';
  ctx.beginPath();
  ctx.moveTo(toolX, 240);
  ctx.lineTo(toolX - 22, 342);
  ctx.lineTo(toolX + 22, 342);
  ctx.closePath();
  ctx.fill();
  ctx.strokeStyle = INK;
  ctx.lineWidth = 9;
  ctx.stroke();

  // Warm highlight on left edge of tip
  ctx.fillStyle = '#928a82';
  ctx.beginPath();
  ctx.moveTo(toolX - 2, 255);
  ctx.lineTo(toolX - 16, 338);
  ctx.lineTo(toolX - 4, 338);
  ctx.closePath();
  ctx.fill();

  // Wooden shaft
  const shaftG = ctx.createLinearGradient(toolX - 15, 0, toolX + 15, 0);
  shaftG.addColorStop(0, '#f7de9a');
  shaftG.addColorStop(0.55, '#c99c52');
  shaftG.addColorStop(1, '#7a5828');
  ctx.fillStyle = shaftG;
  ctx.beginPath();
  ctx.roundRect(toolX - 14, 340, 28, 465, 9);
  ctx.fill();
  ctx.strokeStyle = INK;
  ctx.lineWidth = 9;
  ctx.stroke();

  // Bottom handle cap
  ctx.fillStyle = '#3b281f';
  ctx.beginPath();
  ctx.roundRect(toolX - 18, 768, 36, 44, 10);
  ctx.fill();
  ctx.stroke();
  ctx.restore();

  // C. KHAKI-TAN BRITISH WW1 TUNIC TORSO
  ctx.save();
  const tx = cx + 8, ty = 900, tw = 268, th = 420;
  const torsoPath = () => {
    ctx.beginPath();
    ctx.roundRect(tx - tw / 2, ty - th / 2, tw, th, [118, 118, 108, 108]);
  };
  const tg = ctx.createLinearGradient(tx - tw / 2, ty, tx + tw / 2, ty);
  tg.addColorStop(0.0, '#f7e194');
  tg.addColorStop(0.15, '#d5b156');
  tg.addColorStop(0.65, '#b68e3b');
  tg.addColorStop(1.0, '#785a24');
  torsoPath();
  ctx.fillStyle = tg;
  ctx.fill();

  ctx.save();
  torsoPath();
  ctx.clip();

  // Center placket & buttons
  ctx.strokeStyle = 'rgba(35,23,24,0.72)';
  ctx.lineWidth = 5;
  ctx.beginPath();
  ctx.moveTo(tx - 6, ty - th / 2);
  ctx.lineTo(tx - 6, ty + th / 2);
  ctx.stroke();

  ctx.fillStyle = '#3a2b1c';
  for (const by of [ty - 135, ty - 85, ty - 35, ty + 15, ty + 112, ty + 152]) {
    ctx.beginPath();
    ctx.arc(tx - 6, by, 6.5, 0, Math.PI * 2);
    ctx.fill();
  }

  const drawPocket = (px: number, py: number, pw: number, ph: number) => {
    ctx.fillStyle = 'rgba(130, 96, 38, 0.34)';
    ctx.strokeStyle = INK;
    ctx.lineWidth = 5;
    ctx.beginPath();
    ctx.roundRect(px, py, pw, ph, 5);
    ctx.fill();
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(px, py + ph * 0.34);
    ctx.lineTo(px + pw, py + ph * 0.34);
    ctx.stroke();
    ctx.fillStyle = INK;
    ctx.beginPath();
    ctx.arc(px + pw / 2, py + ph * 0.22, 4.2, 0, Math.PI * 2);
    ctx.fill();
  };
  drawPocket(tx - 102, ty - 108, 72, 70);
  drawPocket(tx + 18, ty - 108, 72, 70);
  drawPocket(tx - 98, ty + 94, 74, 74);
  drawPocket(tx + 16, ty + 94, 74, 74);

  // Webbing belt + 4 ammo pouches + brass buckle
  const beltY = ty + 28;
  ctx.fillStyle = '#8b6d34';
  ctx.strokeStyle = INK;
  ctx.lineWidth = 5.5;
  ctx.fillRect(tx - tw / 2, beltY, tw, 44);
  ctx.strokeRect(tx - tw / 2, beltY, tw, 44);

  for (const px of [tx - 118, tx - 70, tx + 20, tx + 68]) {
    ctx.fillStyle = '#a7833d';
    ctx.beginPath();
    ctx.roundRect(px, beltY - 12, 41, 64, 4);
    ctx.fill();
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(px, beltY + 14);
    ctx.lineTo(px + 41, beltY + 14);
    ctx.stroke();
    ctx.fillStyle = INK;
    ctx.beginPath();
    ctx.arc(px + 20.5, beltY + 26, 3.8, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.fillStyle = '#e8c76e';
  ctx.strokeStyle = INK;
  ctx.lineWidth = 5.5;
  ctx.fillRect(tx - 24, beltY - 2, 36, 46);
  ctx.strokeRect(tx - 24, beltY - 2, 36, 46);
  ctx.strokeRect(tx - 13, beltY + 10, 15, 22);

  // Sunlit left rim highlight
  ctx.strokeStyle = 'rgba(255, 248, 212, 0.78)';
  ctx.lineWidth = 13;
  ctx.beginPath();
  ctx.moveTo(tx - tw / 2 + 11, ty - 138);
  ctx.lineTo(tx - tw / 2 + 11, ty + 138);
  ctx.stroke();
  ctx.restore();

  torsoPath();
  ctx.strokeStyle = INK;
  ctx.lineWidth = 15;
  ctx.stroke();
  ctx.restore();

  // D. ARMS GRIPPING THE UPRIGHT TOOL
  ctx.save();
  ctx.strokeStyle = INK;
  ctx.lineWidth = 20;
  ctx.lineCap = 'round';
  ctx.beginPath();
  ctx.moveTo(tx + 92, ty - 115);
  ctx.quadraticCurveTo(tx + 170, ty - 65, toolX, 742);
  ctx.stroke();
  ctx.fillStyle = INK;
  ctx.beginPath();
  ctx.arc(toolX, 742, 22, 0, Math.PI * 2);
  ctx.fill();

  ctx.beginPath();
  ctx.moveTo(tx + 38, ty - 165);
  ctx.quadraticCurveTo(tx + 122, ty - 232, toolX, 606);
  ctx.stroke();
  ctx.beginPath();
  ctx.arc(toolX, 606, 22, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();

  // E. TILTED WHITE HEAD + ANGRY GRITTING FACE + BRODIE HELMET
  ctx.save();
  const hx = cx - 22, hy = 576;
  ctx.translate(hx, hy);
  ctx.rotate(-0.18);

  const rx = 184, ry = 170;
  const headGrad = ctx.createRadialGradient(-rx * 0.42, -ry * 0.28, 20, 0, 0, rx * 1.15);
  headGrad.addColorStop(0.0, '#ffffff');
  headGrad.addColorStop(0.68, '#fcf8f2');
  headGrad.addColorStop(0.88, '#efe2d4');
  headGrad.addColorStop(1.0, '#d8c2ae');

  ctx.beginPath();
  ctx.ellipse(0, 0, rx, ry, 0, 0, Math.PI * 2);
  ctx.fillStyle = headGrad;
  ctx.fill();
  ctx.strokeStyle = INK;
  ctx.lineWidth = 16;
  ctx.stroke();

  const fx = -16, fy = 6;
  ctx.strokeStyle = INK;
  ctx.lineWidth = 15;
  ctx.lineCap = 'round';
  ctx.beginPath();
  ctx.moveTo(fx - 76, fy - 48);
  ctx.lineTo(fx - 18, fy - 24);
  ctx.moveTo(fx + 60, fy - 52);
  ctx.lineTo(fx + 6, fy - 24);
  ctx.stroke();

  ctx.fillStyle = INK;
  ctx.beginPath();
  ctx.ellipse(fx - 44, fy - 12, 13, 11, 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.beginPath();
  ctx.ellipse(fx + 32, fy - 14, 13, 11, 0, 0, Math.PI * 2);
  ctx.fill();

  ctx.strokeStyle = INK;
  ctx.lineWidth = 8;
  ctx.beginPath();
  ctx.moveTo(fx - 60, fy - 20);
  ctx.lineTo(fx - 26, fy - 14);
  ctx.moveTo(fx + 14, fy - 15);
  ctx.lineTo(fx + 50, fy - 22);
  ctx.stroke();

  // Gritting teeth mouth
  const mx = fx - 5, my = fy + 48, mw = 90, mh = 42;
  ctx.fillStyle = '#ffffff';
  ctx.strokeStyle = INK;
  ctx.lineWidth = 8.5;
  ctx.beginPath();
  ctx.roundRect(mx - mw / 2, my - mh / 2, mw, mh, 15);
  ctx.fill();
  ctx.stroke();
  ctx.lineWidth = 4.8;
  ctx.beginPath();
  ctx.moveTo(mx - mw / 2 + 4, my);
  ctx.lineTo(mx + mw / 2 - 4, my);
  for (const dx of [-22, 0, 22]) {
    ctx.moveTo(mx + dx, my - mh / 2 + 3);
    ctx.lineTo(mx + dx, my + mh / 2 - 3);
  }
  ctx.stroke();

  // British Brodie Helmet
  ctx.save();
  ctx.translate(0, -106);
  ctx.rotate(-0.08);
  ctx.fillStyle = '#3f3d21';
  ctx.beginPath();
  ctx.ellipse(0, 18, 252, 40, 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.strokeStyle = INK;
  ctx.lineWidth = 13;
  ctx.stroke();

  const domeG = ctx.createLinearGradient(-170, -120, 170, 20);
  domeG.addColorStop(0.0, '#dbd382');
  domeG.addColorStop(0.25, '#8f8b42');
  domeG.addColorStop(0.7, '#646230');
  domeG.addColorStop(1.0, '#3e3d21');
  ctx.fillStyle = domeG;
  ctx.beginPath();
  ctx.moveTo(-172, 0);
  ctx.quadraticCurveTo(-162, -124, 0, -128);
  ctx.quadraticCurveTo(162, -124, 172, 0);
  ctx.closePath();
  ctx.fill();
  ctx.strokeStyle = INK;
  ctx.lineWidth = 14;
  ctx.stroke();

  const brimG = ctx.createLinearGradient(-248, -10, 238, 25);
  brimG.addColorStop(0.0, '#e6db88');
  brimG.addColorStop(0.35, '#8a863e');
  brimG.addColorStop(0.85, '#59582c');
  brimG.addColorStop(1.0, '#3a3920');
  ctx.fillStyle = brimG;
  ctx.beginPath();
  ctx.moveTo(-254, 16);
  ctx.quadraticCurveTo(-118, -28, 0, -24);
  ctx.quadraticCurveTo(128, -22, 252, 18);
  ctx.quadraticCurveTo(118, 46, 0, 42);
  ctx.quadraticCurveTo(-122, 42, -254, 16);
  ctx.closePath();
  ctx.fill();
  ctx.strokeStyle = INK;
  ctx.lineWidth = 13;
  ctx.stroke();

  ctx.strokeStyle = 'rgba(255, 250, 204, 0.88)';
  ctx.lineWidth = 10;
  ctx.lineCap = 'round';
  ctx.beginPath();
  ctx.moveTo(-140, -32);
  ctx.quadraticCurveTo(-110, -102, -22, -112);
  ctx.stroke();
  ctx.restore();

  ctx.restore();

  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

// ---------- 5. DISTANT BARBED WIRE X-STAKE ----------
const BarbedWireRow: React.FC<{z: number; xStart: number; xEnd: number; step?: number; scale?: number}> = ({
  z,
  xStart,
  xEnd,
  step = 1.05,
  scale = 0.65,
}) => {
  const xs = useMemo(() => {
    const arr: number[] = [];
    for (let x = xStart; x <= xEnd; x += step) arr.push(x);
    return arr;
  }, [xStart, xEnd, step]);
  const span = xEnd - xStart;
  const cx = (xStart + xEnd) / 2;
  const baseY = mudHeightAt(cx, z);
  return (
    <group position={[0, 0, z]}>
      {xs.map((x, idx) => {
        const y = mudHeightAt(x, z);
        return (
          <group key={idx} position={[x, y + 0.28 * scale, 0]} rotation={[0, (idx % 3 - 1) * 0.14, 0]} scale={scale}>
            <mesh rotation={[0, 0, 0.56]}>
              <boxGeometry args={[0.055, 0.85, 0.055]} />
              <meshStandardMaterial color="#5c4230" roughness={0.95} />
            </mesh>
            <mesh rotation={[0, 0, -0.56]}>
              <boxGeometry args={[0.055, 0.85, 0.055]} />
              <meshStandardMaterial color="#4e3727" roughness={0.95} />
            </mesh>
          </group>
        );
      })}
      {[0.22 * scale, 0.38 * scale, 0.52 * scale].map((h, i) => (
        <mesh key={i} position={[cx, baseY + h, 0]}>
          <boxGeometry args={[span, 0.015, 0.015]} />
          <meshStandardMaterial color="#2b2628" roughness={0.9} />
        </mesh>
      ))}
    </group>
  );
};

// ---------- 6. WW1 OBSERVATION BLIMP IN DISTANT SKY ----------
const DistantBlimp: React.FC<{position: [number, number, number]}> = ({position}) => (
  <group position={position} rotation={[0, 0.12, 0.09]} scale={0.26}>
    <mesh scale={[1.9, 0.62, 0.62]}>
      <sphereGeometry args={[0.5, 24, 16]} />
      <meshStandardMaterial color="#ddd5c4" roughness={0.85} />
    </mesh>
    <mesh position={[-0.78, 0.16, 0]}>
      <boxGeometry args={[0.32, 0.28, 0.04]} />
      <meshStandardMaterial color="#a49b8c" roughness={0.9} />
    </mesh>
    <mesh position={[-0.78, -0.14, 0]}>
      <boxGeometry args={[0.32, 0.22, 0.04]} />
      <meshStandardMaterial color="#7e766b" roughness={0.9} />
    </mesh>
    <mesh position={[0.05, -0.38, 0]}>
      <boxGeometry args={[0.34, 0.11, 0.1]} />
      <meshStandardMaterial color="#5b4e43" roughness={0.9} />
    </mesh>
  </group>
);

// ---------- 7. MAIN 3D SCENE CONTENT ----------
const SceneContent: React.FC = () => {
  const skyTex = useMemo(() => makePainterlySkyTexture(), []);
  const {map: barkMap, bump: barkBump} = useMemo(() => makeBarkTexture(), []);
  const treeGeo = useMemo(() => makeFlutedTreeGeometry(), []);
  const mudGeo = useMemo(() => makeMudGeometry(), []);
  const mudTex = useMemo(() => makeMudTexture(), []);
  const soldierTex = useMemo(() => makeBrodieSoldierTexture(), []);

  // Exact hero placements calibrated for 50° FOV at z = 6.55
  const treeX = -1.04, treeZ = -1.35;
  const treeBaseY = mudHeightAt(treeX, treeZ);

  const solX = 1.44, solZ = -1.42;
  const solBaseY = mudHeightAt(solX, solZ);

  return (
    <>
      <fog attach="fog" args={['#b8bfd4', 18, 56]} />

      <ambientLight intensity={0.40} color="#b9c6e2" />
      <hemisphereLight args={['#c8dcff', '#7d523d', 0.88]} />
      <directionalLight
        position={[-11, 9.5, 6.8]}
        intensity={2.55}
        color="#ffe3bc"
        castShadow
        shadow-mapSize={[2048, 2048]}
        shadow-camera-left={-9}
        shadow-camera-right={9}
        shadow-camera-top={9}
        shadow-camera-bottom={-9}
        shadow-bias={-0.0005}
      />
      <directionalLight position={[10, 4, -5]} intensity={0.42} color="#96a8dc" />

      {/* 1. Painterly FBM Cloudy Sky Backdrop Plane */}
      <mesh position={[0.15, 7.6, -28]} rotation={[0.04, 0, 0]}>
        <planeGeometry args={[28, 49.8]} />
        <meshBasicMaterial map={skyTex} fog={false} />
      </mesh>

      {/* 2. Sculpted Undulating Mud Terrain */}
      <mesh geometry={mudGeo} receiveShadow>
        <meshStandardMaterial map={mudTex} roughness={0.86} metalness={0.02} />
      </mesh>

      {/* 3. Glossy Sky-Reflecting Water Puddles in Crater Hollows */}
      <mesh position={[-0.2, -0.22, -4.8]} rotation={[-Math.PI / 2, 0, 0]}>
        <circleGeometry args={[3.1, 36]} />
        <meshStandardMaterial color="#b2d3f0" roughness={0.07} metalness={0.35} />
      </mesh>
      <mesh position={[3.6, -0.20, -5.2]} rotation={[-Math.PI / 2, 0, 0]}>
        <circleGeometry args={[2.0, 28]} />
        <meshStandardMaterial color="#aacbe8" roughness={0.08} metalness={0.32} />
      </mesh>

      {/* 4. HERO FLUTED DEAD TREE TRUNK (Left Foreground, full sculpted branch-stub crown visible!) */}
      <group position={[treeX, treeBaseY + 2.38, treeZ]} rotation={[0.02, 0.25, -0.025]}>
        <mesh geometry={treeGeo} receiveShadow>
          <meshStandardMaterial
            map={barkMap}
            bumpMap={barkBump}
            bumpScale={0.35}
            roughness={0.86}
            metalness={0.02}
          />
        </mesh>
        {/* Asymmetric gnarled broken branch stubs emerging organically from the flared top crown */}
        {[
          {p: [-0.30, 2.74, 0.06], r: [0.06, 0.2, 0.38], s: [0.24, 0.88, 0.22]},
          {p: [-0.04, 2.94, 0.14], r: [0.08, 0.6, 0.08], s: [0.26, 1.02, 0.24]},
          {p: [0.34, 2.80, 0.04], r: [0.04, 0.9, -0.34], s: [0.24, 0.95, 0.22]},
          {p: [0.62, 2.58, -0.06], r: [-0.05, 0.3, -0.58], s: [0.16, 0.62, 0.16]},
        ].map((st, idx) => (
          <mesh
            key={idx}
            position={st.p as [number, number, number]}
            rotation={st.r as [number, number, number]}
          >
            <cylinderGeometry args={[st.s[0] * 0.36, st.s[0], st.s[1], 16, 6]} />
            <meshStandardMaterial map={barkMap} bumpMap={barkBump} bumpScale={0.28} roughness={0.88} />
          </mesh>
        ))}
        {/* Serrated brown circular disk peeking behind the blasted top crown */}
        <mesh position={[0.42, 3.08, -0.45]} rotation={[Math.PI / 2 - 0.10, 0.05, 0]}>
          <cylinderGeometry args={[0.62, 0.62, 0.08, 32]} />
          <meshStandardMaterial color="#8d4d2c" roughness={0.78} />
        </mesh>
      </group>

      {/* Grounded contact shadow under tree base */}
      <mesh position={[treeX + 0.15, treeBaseY + 0.03, treeZ + 0.08]} rotation={[-Math.PI / 2, 0, 0]}>
        <circleGeometry args={[1.15, 28]} />
        <meshBasicMaterial color="#2a1a16" transparent opacity={0.44} depthWrite={false} />
      </mesh>

      {/* 5. HERO BRITISH WW1 BRODIE SOLDIER (Fully inside right third, wide straight A-frame stance!) */}
      <group position={[solX, solBaseY + 1.22, solZ]} rotation={[0, -0.08, 0]}>
        <mesh>
          <planeGeometry args={[1.86, 2.79]} />
          <meshBasicMaterial map={soldierTex} transparent alphaTest={0.05} side={THREE.DoubleSide} />
        </mesh>
      </group>
      {/* Contact shadow under wide feet */}
      <mesh position={[solX - 0.36, solBaseY + 0.03, solZ + 0.02]} rotation={[-Math.PI / 2, 0, 0]}>
        <circleGeometry args={[0.13, 16]} />
        <meshBasicMaterial color="#2a1a16" transparent opacity={0.38} depthWrite={false} />
      </mesh>
      <mesh position={[solX + 0.42, solBaseY + 0.03, solZ + 0.02]} rotation={[-Math.PI / 2, 0, 0]}>
        <circleGeometry args={[0.13, 16]} />
        <meshBasicMaterial color="#2a1a16" transparent opacity={0.38} depthWrite={false} />
      </mesh>

      {/* 6. DISTANT BATTLEFIELD HORIZON (Properly scaled to match epic wide distance!) */}
      <BarbedWireRow z={-11.8} xStart={-8.0} xEnd={10.5} step={1.05} scale={0.58} />
      <BarbedWireRow z={-14.5} xStart={-8.5} xEnd={11.0} step={1.25} scale={0.50} />

      {/* Distant ammo crate & barrel */}
      <mesh position={[1.55, mudHeightAt(1.55, -10.5) + 0.16, -10.5]} rotation={[0, 0.3, 0]}>
        <boxGeometry args={[0.42, 0.28, 0.30]} />
        <meshStandardMaterial color="#c27c38" roughness={0.9} />
      </mesh>
      <mesh position={[0.25, mudHeightAt(0.25, -11.4) + 0.16, -11.4]} rotation={[0, 0.2, Math.PI / 2]}>
        <cylinderGeometry args={[0.15, 0.15, 0.38, 14]} />
        <meshStandardMaterial color="#966134" roughness={0.88} />
      </mesh>

      {/* Tiny perched black crow on wooden post in middle distance */}
      <group position={[-0.18, mudHeightAt(-0.18, -11.6), -11.6]} scale={0.62}>
        <mesh position={[0, 0.42, 0]}>
          <boxGeometry args={[0.06, 0.84, 0.06]} />
          <meshStandardMaterial color="#4a372a" roughness={0.95} />
        </mesh>
        <mesh position={[0, 0.84, 0]}>
          <boxGeometry args={[0.32, 0.05, 0.05]} />
          <meshStandardMaterial color="#4a372a" roughness={0.95} />
        </mesh>
        <mesh position={[0.02, 0.94, 0]}>
          <sphereGeometry args={[0.09, 10, 10]} />
          <meshBasicMaterial color="#18161a" />
        </mesh>
      </group>

      {/* Far ruined church spire & town skyline */}
      <group position={[2.8, -0.05, -20.5]} scale={0.85}>
        <mesh position={[0, 0.9, 0]}>
          <coneGeometry args={[0.22, 1.75, 5]} />
          <meshStandardMaterial color="#676268" roughness={0.95} />
        </mesh>
        <mesh position={[0.7, 0.35, -0.5]}>
          <boxGeometry args={[0.9, 0.7, 0.7]} />
          <meshStandardMaterial color="#797276" roughness={0.95} />
        </mesh>
        <mesh position={[-1.4, 0.32, -0.8]}>
          <boxGeometry args={[1.1, 0.65, 0.6]} />
          <meshStandardMaterial color="#736c72" roughness={0.95} />
        </mesh>
      </group>

      {/* Far left wreckage silhouette */}
      <group position={[-6.2, 0.15, -15.5]} rotation={[0, 0.4, 0.18]} scale={0.75}>
        <mesh>
          <boxGeometry args={[0.85, 0.45, 0.45]} />
          <meshStandardMaterial color="#58707a" roughness={0.9} />
        </mesh>
        <mesh position={[0, 0.38, 0]} rotation={[0, 0, -0.35]}>
          <boxGeometry args={[0.14, 0.85, 0.14]} />
          <meshStandardMaterial color="#4f646e" roughness={0.9} />
        </mesh>
      </group>

      {/* 7. Tiny WW1 Observation Blimp floating in center sky */}
      <DistantBlimp position={[0.08, 2.38, -11.5]} />
    </>
  );
};

export const SceneMatch: React.FC = () => {
  const {width, height} = useVideoConfig();
  return (
    <AbsoluteFill style={{backgroundColor: '#1a72df'}}>
      <ThreeCanvas
        width={width}
        height={height}
        shadows
        camera={{
          fov: 50,
          position: [0.18, 0.95, 6.55],
          near: 0.1,
          far: 120,
        }}
        onCreated={({camera, gl}) => {
          camera.lookAt(0.15, 2.15, -3.0);
          gl.toneMapping = THREE.ACESFilmicToneMapping;
          gl.toneMappingExposure = 1.06;
        }}
      >
        <SceneContent />
      </ThreeCanvas>

      {/* Centered bold white caption with crisp black stroke at ~28% from bottom */}
      <div
        style={{
          position: 'absolute',
          left: 0,
          right: 0,
          bottom: `${Math.round(height * 0.275)}px`,
          display: 'flex',
          justifyContent: 'center',
          pointerEvents: 'none',
        }}
      >
        <span
          style={{
            fontFamily: '"Arial Black", "Be Vietnam Pro", Impact, sans-serif',
            fontWeight: 900,
            fontSize: `${Math.round(width * 0.082)}px`,
            color: '#ffffff',
            WebkitTextStroke: `${Math.round(width * 0.014)}px #0b0a0c`,
            paintOrder: 'stroke fill',
            textShadow: '0 4px 10px rgba(0,0,0,0.45)',
            letterSpacing: '-0.01em',
          }}
        >
          He cut
        </span>
      </div>
    </AbsoluteFill>
  );
};
