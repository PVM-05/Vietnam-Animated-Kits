// Dedicated 3D River Harbor & Pier kit (Bến Tàu / Cảng Sông) — 100% PVM lookToon + Canvas2D style.
// Zero grocery/restaurant assets: wooden pier, river water, full-scale vintage steamship, ticket pavilion & distant hills.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {LOOK_SKY, lookToon, type Tod} from '../../look/look';
import {drawPlaque} from '../../look/draw';
import {PolyModel} from '../PolyModel';

const box = new THREE.BoxGeometry(1, 1, 1);
const cyl = new THREE.CylinderGeometry(0.5, 0.5, 1, 14);
const sph = new THREE.SphereGeometry(0.5, 12, 10);
const pln = new THREE.PlaneGeometry(1, 1);

const cv = (w: number, h: number) => {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  return c;
};
const tex = (c: HTMLCanvasElement, rep = false, rx = 1, ry = 1) => {
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  if (rep) {
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.repeat.set(rx, ry);
  }
  return t;
};

function drawPlanks() {
  const c = cv(512, 512), g = c.getContext('2d')!;
  g.fillStyle = '#9c734b';
  g.fillRect(0, 0, 512, 512);
  const tones = ['#a87d52', '#8f6742', '#9e754d', '#b3875b', '#86603c'];
  for (let i = 0; i < 8; i++) {
    const y = i * 64;
    g.fillStyle = tones[i % tones.length];
    g.fillRect(0, y + 2, 512, 60);
    g.fillStyle = '#4a3220';
    g.fillRect(0, y, 512, 3);
    // plank seams + nail dots
    const sx = (i * 173 + 90) % 440 + 36;
    g.fillRect(sx, y, 3, 64);
    g.fillStyle = '#332218';
    for (const nx of [sx - 12, sx + 14]) {
      g.beginPath(); g.arc(nx, y + 16, 3.2, 0, 7); g.fill();
      g.beginPath(); g.arc(nx, y + 48, 3.2, 0, 7); g.fill();
    }
  }
  return tex(c, true, 16, 4);
}

function drawWater() {
  const c = cv(512, 512), g = c.getContext('2d')!;
  g.fillStyle = '#2c7e8c';
  g.fillRect(0, 0, 512, 512);
  g.fillStyle = '#3b98a6';
  for (let i = 0; i < 42; i++) {
    const x = (i * 97) % 480, y = (i * 61) % 490, w = 48 + (i % 4) * 22;
    g.fillRect(x, y, w, 6);
  }
  g.fillStyle = 'rgba(255, 240, 200, 0.28)';
  for (let i = 0; i < 26; i++) {
    const x = (i * 131 + 20) % 460, y = (i * 79 + 14) % 490, w = 32 + (i % 3) * 18;
    g.fillRect(x, y, w, 4);
  }
  return tex(c, true, 24, 14);
}

function drawSky(tod: Tod) {
  const S: any = LOOK_SKY[tod] ?? LOOK_SKY.day;
  const c = cv(64, 512), g = c.getContext('2d')!;
  const gr = g.createLinearGradient(0, 0, 0, 512);
  if (Array.isArray(S?.stops) && S.stops.length > 0) {
    for (const [off, col] of S.stops) gr.addColorStop(off, col);
  } else {
    const pal = tod === 'golden' ? ['#6b7fb8', '#d99b82', '#f7d6a0'] : ['#4a86c8', '#89bde6', '#dcecf7'];
    gr.addColorStop(0, pal[0]); gr.addColorStop(0.55, pal[1]); gr.addColorStop(1, pal[2]);
  }
  g.fillStyle = gr;
  g.fillRect(0, 0, 64, 512);
  return tex(c);
}

export type HarborOpts = {
  tod?: Tod;
  f?: number;
  pierSign?: string;
  pierSub?: string;
  shipName?: string;
  bannerTop?: string;
  bannerSub?: string;
  showBanner?: boolean;
};

/** Solids for gates.ts so camera never enters pavilion, crates, or steamship */
export function harborSolids(): [number, number, number, number, number, number, string][] {
  return [
    [5.4, 12.6, 0, 4.8, 2.8, 5.2, 'harbor pavilion'],
    [-13.5, -5.8, 0, 4.6, 2.8, 5.2, 'harbor warehouse'],
    [-7.5, 7.5, 0, 5.6, -4.4, 2.2, 'steamship'],
  ];
}

export const Harbor: React.FC<HarborOpts> = ({
  tod = 'day',
  f = 0,
  pierSign = 'BẾN TÀU BẠCH THÁI BƯỞI',
  pierSub = 'NAM ĐỊNH · HÀ NỘI · HẢI PHÒNG',
  shipName = 'TÀU BÌNH CHUẨN',
  bannerTop = 'NGƯỜI VIỆT ĐI TÀU VIỆT',
  bannerSub = 'TRƯNG TRẮC · TRƯNG NHỊ · BÌNH CHUẨN',
  showBanner = true,
}) => {
  const m = useMemo(() => {
    const signTex = drawPlaque(
      [[pierSign, 1.35, '#f6e7b4'], [pierSub, 0.72, '#e9b64a']],
      {w: 1024, h: 256, bg: '#1e4a44', border: '#e9b64a', inner: '#f6e7b4', rivets: true},
    );
    const shipTex = drawPlaque(
      [[shipName, 1.5, '#f6e7b4']],
      {w: 768, h: 160, bg: '#22324a', border: '#f2b234', inner: '#f6e7b4', rivets: false},
    );
    const banTex = drawPlaque(
      [[bannerTop, 1.55, '#f6e7b4'], [bannerSub, 0.78, '#ffd43b']],
      {w: 1024, h: 272, bg: '#b2391f', border: '#f2b234', inner: '#f6e7b4', rivets: true},
    );
    return {
      planks: lookToon({map: drawPlanks()}),
      water: lookToon({map: drawWater()}),
      stone: lookToon({color: '#c9bba4'}),
      stoneD: lookToon({color: '#8f8270'}),
      woodD: lookToon({color: '#5a3b26'}),
      woodL: lookToon({color: '#c2925e'}),
      crate: lookToon({color: '#d49a56'}),
      iron: lookToon({color: '#2b2d38'}),
      brass: lookToon({color: '#f2b234'}),
      rope: lookToon({color: '#d8be8a'}),
      hull: lookToon({color: '#24344c'}),
      hullRed: lookToon({color: '#b83728'}),
      cabin: lookToon({color: '#fbf5e6'}),
      funnel: lookToon({color: '#c8432a'}),
      roof: lookToon({color: '#a83c28'}),
      wallCream: lookToon({color: '#f0dec0'}),
      shutter: lookToon({color: '#266b5e'}),
      windowGlow: lookToon({color: '#ffe59e', emissive: '#e8a838', emissiveIntensity: 0.45}),
      hillFar: lookToon({color: '#5c8c84'}),
      hillNear: lookToon({color: '#467a68'}),
      steam: new THREE.MeshBasicMaterial({color: '#fdf9f2', transparent: true, opacity: 0.72}),
      sign: lookToon({map: signTex}),
      shipSign: lookToon({map: shipTex}),
      banner: lookToon({map: banTex, emissive: '#2a0e06'}),
    };
  }, [pierSign, pierSub, shipName, bannerTop, bannerSub]);

  const skyMat = useMemo(() => new THREE.MeshBasicMaterial({map: drawSky(tod), side: THREE.BackSide, fog: false}), [tod]);

  // Subtle bobbing of the moored steamship & rising steam puffs
  const t = f / 30;
  const bobY = Math.sin(t * 1.4) * 0.04;
  const bobRoll = Math.sin(t * 1.1) * 0.008;

  return (
    <group>
      {/* Painted sky dome */}
      <mesh material={skyMat} position={[0, 18, 0]} scale={[220, 120, 220]}>
        <sphereGeometry args={[1, 20, 14]} />
      </mesh>

      {/* Sparkling river water extending far behind the pier */}
      <mesh geometry={pln} material={m.water} rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.55, -42]} scale={[180, 96, 1]} receiveShadow />

      {/* Distant riverbank & misty hills across the water */}
      <mesh geometry={box} material={m.hillNear} position={[0, -0.2, -52]} scale={[180, 1.4, 18]} />
      {[[-38, 3.2, -56, 28, 7.5], [-10, 4.4, -62, 34, 10], [22, 3.6, -58, 30, 8.5], [48, 2.8, -54, 26, 6.8]].map(([x, y, z, w, h], i) => (
        <mesh key={i} geometry={sph} material={i % 2 === 0 ? m.hillFar : m.hillNear} position={[x, y, z]} scale={[w, h, 12]} />
      ))}

      {/* Main wooden plank pier (walkable zone z ∈ [3.2, 16.5], y = 0) */}
      <mesh geometry={box} material={m.planks} position={[0, -0.16, 9.8]} scale={[52, 0.32, 13.2]} receiveShadow />
      {/* Pier stone curb edge & water-side timber beam */}
      <mesh geometry={box} material={m.woodD} position={[0, -0.02, 3.28]} scale={[52, 0.14, 0.24]} castShadow receiveShadow />
      {/* Heavy wooden pilings going down into the river */}
      {[-14, -10.5, -7, -3.5, 0, 3.5, 7, 10.5, 14].map((x, i) => (
        <group key={i} position={[x, -0.25, 3.2]}>
          <mesh geometry={cyl} material={m.woodD} position={[0, -0.45, 0]} scale={[0.28, 1.8, 0.28]} castShadow />
          {/* Iron mooring bollard on alternate pilings */}
          {i % 2 === 0 && (
            <group position={[0, 0.42, 0.28]}>
              <mesh geometry={cyl} material={m.iron} position={[0, 0.16, 0]} scale={[0.16, 0.32, 0.16]} castShadow />
              <mesh geometry={cyl} material={m.iron} position={[0, 0.34, 0]} scale={[0.24, 0.08, 0.24]} />
              <mesh geometry={cyl} material={m.rope} position={[0, 0.06, 0]} scale={[0.28, 0.09, 0.28]} />
            </group>
          )}
        </group>
      ))}

      {/* FULL-SCALE VINTAGE RIVER STEAMSHIP moored at the pier (z = 0.2) */}
      <group position={[-0.4, -0.45 + bobY, 0.1]} rotation={[0, 0, bobRoll]}>
        {/* Lower dark hull + crimson waterline */}
        <mesh geometry={box} material={m.hullRed} position={[0, 0.22, 0]} scale={[13.2, 0.48, 3.6]} castShadow />
        <mesh geometry={box} material={m.hull} position={[0, 0.92, 0]} scale={[13.8, 1.05, 3.8]} castShadow receiveShadow />
        {/* Pointed bow (right) & rounded stern (left) */}
        <mesh geometry={cyl} material={m.hull} position={[6.9, 0.92, 0]} scale={[1.8, 1.05, 3.6]} />
        <mesh geometry={cyl} material={m.hull} position={[-6.9, 0.92, 0]} scale={[1.4, 1.05, 3.6]} />
        {/* White stripe & ship nameplate facing the pier */}
        <mesh geometry={box} material={m.cabin} position={[0, 1.38, 1.92]} scale={[13.6, 0.12, 0.06]} />
        <mesh geometry={box} material={m.shipSign} position={[2.8, 0.96, 1.94]} scale={[2.8, 0.56, 0.06]} />

        {/* Main deck + white passenger cabin */}
        <mesh geometry={box} material={m.woodL} position={[0, 1.48, 0]} scale={[13.2, 0.12, 3.6]} receiveShadow />
        <mesh geometry={box} material={m.cabin} position={[-0.3, 2.28, 0]} scale={[9.8, 1.5, 2.9]} castShadow receiveShadow />
        {/* Warm glowing cabin windows along pier-facing side */}
        {[-3.8, -2.5, -1.2, 0.1, 1.4, 2.7, 3.8].map((wx, i) => (
          <group key={i} position={[wx, 2.38, 1.48]}>
            <mesh geometry={box} material={m.woodD} scale={[0.74, 0.68, 0.06]} />
            <mesh geometry={box} material={m.windowGlow} position={[0, 0, 0.02]} scale={[0.58, 0.52, 0.05]} />
          </group>
        ))}

        {/* Upper promenade deck & railings */}
        <mesh geometry={box} material={m.woodD} position={[-0.3, 3.08, 0]} scale={[10.4, 0.14, 3.3]} castShadow />
        <mesh geometry={box} material={m.cabin} position={[-0.3, 3.55, 1.58]} scale={[10.2, 0.08, 0.08]} />
        {[-5.0, -3.3, -1.6, 0.1, 1.8, 3.5, 4.7].map((px, i) => (
          <mesh key={i} geometry={box} material={m.cabin} position={[px, 3.32, 1.58]} scale={[0.07, 0.48, 0.07]} />
        ))}

        {/* Captain's wheelhouse */}
        <mesh geometry={box} material={m.cabin} position={[2.4, 3.72, 0]} scale={[2.4, 1.2, 2.2]} castShadow />
        <mesh geometry={box} material={m.roof} position={[2.4, 4.38, 0]} scale={[2.7, 0.16, 2.5]} castShadow />
        <mesh geometry={box} material={m.windowGlow} position={[2.4, 3.82, 1.12]} scale={[1.7, 0.48, 0.06]} />

        {/* Twin classic red-and-gold smokestacks with gentle rising steam */}
        {[-0.4, -2.1].map((fx, i) => (
          <group key={i} position={[fx, 4.15, 0]}>
            <mesh geometry={cyl} material={m.funnel} position={[0, 0, 0]} scale={[0.78, 2.1, 0.78]} castShadow />
            <mesh geometry={cyl} material={m.brass} position={[0, 0.72, 0]} scale={[0.84, 0.22, 0.84]} />
            <mesh geometry={cyl} material={m.iron} position={[0, 1.08, 0]} scale={[0.82, 0.14, 0.82]} />
            {[0, 1, 2].map((s) => {
              const phase = (t * 0.45 + s * 0.33 + i * 0.2) % 1;
              const sc = 0.45 + phase * 0.85;
              return (
                <mesh
                  key={s}
                  geometry={sph}
                  material={m.steam}
                  position={[-phase * 1.1, 1.3 + phase * 1.9, -phase * 0.3]}
                  scale={[sc, sc * 0.8, sc]}
                />
              );
            })}
          </group>
        ))}

        {/* Bow mast & fluttering red-gold flag */}
        <mesh geometry={cyl} material={m.woodD} position={[5.6, 3.2, 0]} scale={[0.1, 3.8, 0.1]} />
        <mesh geometry={box} material={m.hullRed} position={[4.95, 4.75, 0]} scale={[1.25, 0.65, 0.05]} />
        <mesh geometry={box} material={m.brass} position={[4.95, 4.75, 0.03]} scale={[0.32, 0.32, 0.04]} />

        {/* Iconic red Vietnamese slogan banner hung right along the upper deck facing the pier */}
        {showBanner && (
          <mesh geometry={box} material={m.banner} position={[-0.2, 3.55, 1.66]} scale={[6.8, 1.25, 0.08]} castShadow />
        )}
      </group>

      {/* Wooden gangplank connecting pier to steamship */}
      <group position={[3.2, 0.32, 2.55]} rotation={[-0.18, 0, 0]}>
        <mesh geometry={box} material={m.woodL} scale={[1.35, 0.1, 2.1]} castShadow receiveShadow />
        <mesh geometry={box} material={m.woodD} position={[-0.62, 0.42, 0]} scale={[0.07, 0.07, 2.1]} />
        <mesh geometry={box} material={m.woodD} position={[0.62, 0.42, 0]} scale={[0.07, 0.07, 2.1]} />
      </group>

      {/* Classic Vietnamese Harbor Ticket Pavilion on the right side of the pier */}
      <group position={[8.8, 0, 4.0]}>
        <mesh geometry={box} material={m.wallCream} position={[0, 1.75, 0]} scale={[6.6, 3.5, 2.2]} castShadow receiveShadow />
        <mesh geometry={box} material={m.roof} position={[0, 3.72, 0]} scale={[7.2, 0.55, 2.8]} castShadow />
        <mesh geometry={box} material={m.sign} position={[0, 3.1, 1.16]} scale={[5.6, 1.05, 0.12]} castShadow />
        {/* Ticket windows with green louvered shutters */}
        {[-1.7, 0, 1.7].map((wx, i) => (
          <group key={i} position={[wx, 1.45, 1.12]}>
            <mesh geometry={box} material={m.shutter} scale={[1.15, 1.35, 0.08]} />
            <mesh geometry={box} material={m.windowGlow} position={[0, 0, 0.03]} scale={[0.85, 1.05, 0.05]} />
          </group>
        ))}
      </group>

      {/* Wooden Cargo Warehouse & stacked crates on the left side of the pier */}
      <group position={[-9.6, 0, 4.0]}>
        <mesh geometry={box} material={m.woodL} position={[0, 1.8, 0]} scale={[7.2, 3.6, 2.4]} castShadow receiveShadow />
        <mesh geometry={box} material={m.roof} position={[0, 3.8, 0]} scale={[7.8, 0.5, 2.9]} castShadow />
        <mesh geometry={box} material={m.woodD} position={[0, 1.25, 1.22]} scale={[2.4, 2.5, 0.08]} />
      </group>

      {/* Cargo crates & barrels along the pier edge (Polyfork 3D crates + barrels) */}
      <PolyModel file="wooden-crate-e46521.glb" position={[-4.4, 0, 4.35]} height={0.95} />
      <PolyModel file="wooden-crate-e46521.glb" position={[-3.35, 0, 4.45]} rotation={[0, 0.3, 0]} height={0.82} />
      <PolyModel file="barrel-8d63c4.glb" position={[-5.35, 0, 4.5]} height={0.95} />
      <PolyModel file="barrel-8d63c4.glb" position={[4.5, 0, 4.45]} height={0.95} />
      <PolyModel file="wooden-crate-e46521.glb" position={[5.45, 0, 4.55]} rotation={[0, -0.2, 0]} height={0.88} />

      {/* Vintage Harbor Lamp Posts */}
      {[-5.6, 5.2].map((lx, i) => (
        <group key={i} position={[lx, 0, 3.85]}>
          <mesh geometry={cyl} material={m.iron} position={[0, 1.85, 0]} scale={[0.1, 3.7, 0.1]} castShadow />
          <mesh geometry={cyl} material={m.iron} position={[0, 0.2, 0]} scale={[0.26, 0.4, 0.26]} />
          <mesh geometry={sph} material={m.windowGlow} position={[0, 3.82, 0]} scale={[0.42, 0.48, 0.42]} />
          <mesh geometry={cyl} material={m.iron} position={[0, 4.08, 0]} scale={[0.48, 0.08, 0.48]} />
        </group>
      ))}
    </group>
  );
};
