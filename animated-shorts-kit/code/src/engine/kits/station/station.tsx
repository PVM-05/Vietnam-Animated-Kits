// Dedicated 3D Vietnamese Railway Station kit (Nhà Ga Tàu Hỏa) — 100% PVM lookToon + Canvas2D style.
// Classic yellow-ochre colonial station building, tiled platform, steel tracks, and a 3D vintage train!
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {LOOK_SKY, lookToon, type Tod} from '../../look/look';
import {drawPlaque} from '../../look/draw';

const box = new THREE.BoxGeometry(1, 1, 1);
const cyl = new THREE.CylinderGeometry(0.5, 0.5, 1, 14);
const sph = new THREE.SphereGeometry(0.5, 12, 10);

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

function drawPlatformTiles() {
  const c = cv(512, 512), g = c.getContext('2d')!;
  g.fillStyle = '#d8cbb4';
  g.fillRect(0, 0, 512, 512);
  for (let y = 0; y < 512; y += 64) {
    for (let x = 0; x < 512; x += 64) {
      g.fillStyle = (x + y) % 128 === 0 ? '#dfd2bc' : '#cfc1a8';
      g.fillRect(x + 2, y + 2, 60, 60);
    }
  }
  return tex(c, true, 16, 4);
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

export type StationOpts = {
  tod?: Tod;
  f?: number;
  stationName?: string;
  stationSub?: string;
  trainLabel?: string;
};

export function stationSolids(): [number, number, number, number, number, number, string][] {
  return [
    [-12, 12, 0, 5.2, -4.5, 1.8, 'train'],
    [6.5, 14, 0, 5.0, 2.8, 5.5, 'station building'],
  ];
}

export const Station: React.FC<StationOpts> = ({
  tod = 'day',
  f = 0,
  stationName = 'GA HÀ NỘI',
  stationSub = 'TUYẾN BẮC - NAM · ĐƯỜNG SẮT VIỆT NAM',
  trainLabel = 'TÀU THỐNG NHẤT',
}) => {
  const m = useMemo(() => {
    const signTex = drawPlaque(
      [[stationName, 1.6, '#fff8e1'], [stationSub, 0.72, '#ffd43b']],
      {w: 1024, h: 256, bg: '#9e2b20', border: '#ffd43b', inner: '#fff8e1', rivets: true},
    );
    const trainTex = drawPlaque(
      [[trainLabel, 1.4, '#fff8e1']],
      {w: 768, h: 150, bg: '#1e4a44', border: '#ffd43b', inner: '#fff8e1', rivets: false},
    );
    return {
      tiles: lookToon({map: drawPlatformTiles()}),
      gravel: lookToon({color: '#6b655c'}),
      yellowLine: lookToon({color: '#f2b824'}),
      steel: lookToon({color: '#4b525e'}),
      woodD: lookToon({color: '#5a3b26'}),
      wallOchre: lookToon({color: '#e8c474'}),
      trimCream: lookToon({color: '#faf2dc'}),
      shutter: lookToon({color: '#236854'}),
      roof: lookToon({color: '#a83c28'}),
      iron: lookToon({color: '#2c303a'}),
      trainBlue: lookToon({color: '#254a6b'}),
      trainRed: lookToon({color: '#c23a28'}),
      trainCream: lookToon({color: '#f4ead2'}),
      windowGlow: lookToon({color: '#ffe59e', emissive: '#e8a838', emissiveIntensity: 0.45}),
      tree: lookToon({color: '#3f7a4e'}),
      sign: lookToon({map: signTex}),
      trainSign: lookToon({map: trainTex}),
      steam: new THREE.MeshBasicMaterial({color: '#fdf9f2', transparent: true, opacity: 0.65}),
    };
  }, [stationName, stationSub, trainLabel]);

  const skyMat = useMemo(() => new THREE.MeshBasicMaterial({map: drawSky(tod), side: THREE.BackSide, fog: false}), [tod]);
  const t = f / 30;

  return (
    <group>
      {/* Sky dome */}
      <mesh material={skyMat} position={[0, 18, 0]} scale={[220, 120, 220]}>
        <sphereGeometry args={[1, 20, 14]} />
      </mesh>

      {/* Gravel track bed (z < 3.2) */}
      <mesh geometry={box} material={m.gravel} position={[0, -0.58, -12]} scale={[120, 0.3, 30]} receiveShadow />

      {/* Steel rails & wooden sleepers */}
      <mesh geometry={box} material={m.steel} position={[0, -0.34, 1.3]} scale={[80, 0.1, 0.1]} />
      <mesh geometry={box} material={m.steel} position={[0, -0.34, -0.5]} scale={[80, 0.1, 0.1]} />
      {Array.from({length: 34}, (_, i) => -16 + i * 1.0).map((x, i) => (
        <mesh key={i} geometry={box} material={m.woodD} position={[x, -0.42, 0.4]} scale={[0.24, 0.08, 2.3]} />
      ))}

      {/* Main tiled railway platform (walkable zone z ∈ [3.2, 16.0], y = 0) */}
      <mesh geometry={box} material={m.tiles} position={[0, -0.22, 9.6]} scale={[54, 0.44, 12.8]} receiveShadow />
      {/* Yellow safety line along platform edge */}
      <mesh geometry={box} material={m.yellowLine} position={[0, 0.005, 3.55]} scale={[54, 0.015, 0.22]} />

      {/* 3D CLASSIC LOCOMOTIVE + PASSENGER COACHES parked on tracks (z = 0.4) */}
      <group position={[0.4, -0.32, 0.4]}>
        {/* Locomotive engine on the right */}
        <group position={[5.6, 0, 0]}>
          <mesh geometry={box} material={m.iron} position={[0, 0.45, 0]} scale={[5.6, 0.5, 2.3]} castShadow />
          <mesh geometry={box} material={m.trainRed} position={[-0.2, 1.55, 0]} scale={[4.8, 1.75, 2.25]} castShadow />
          <mesh geometry={box} material={m.trainCream} position={[-0.2, 1.55, 1.15]} scale={[4.8, 0.28, 0.04]} />
          <mesh geometry={box} material={m.windowGlow} position={[2.25, 1.4, 0]} scale={[0.1, 0.5, 0.5]} />
          <mesh geometry={cyl} material={m.iron} position={[1.4, 2.7, 0]} scale={[0.45, 0.85, 0.45]} />
          {[0, 1].map((s) => {
            const p = (t * 0.5 + s * 0.5) % 1;
            const sc = 0.35 + p * 0.65;
            return <mesh key={s} geometry={sph} material={m.steam} position={[1.4 - p * 0.9, 3.2 + p * 1.4, 0]} scale={[sc, sc * 0.8, sc]} />;
          })}
        </group>

        {/* Passenger coach 1 (center) */}
        <group position={[-1.4, 0, 0]}>
          <mesh geometry={box} material={m.iron} position={[0, 0.4, 0]} scale={[7.6, 0.45, 2.3]} castShadow />
          <mesh geometry={box} material={m.trainBlue} position={[0, 1.52, 0]} scale={[7.4, 1.85, 2.25]} castShadow />
          <mesh geometry={box} material={m.trainCream} position={[0, 1.95, 1.14]} scale={[7.4, 0.72, 0.04]} />
          <mesh geometry={box} material={m.roof} position={[0, 2.52, 0]} scale={[7.5, 0.22, 2.35]} />
          <mesh geometry={box} material={m.trainSign} position={[0, 0.98, 1.16]} scale={[2.6, 0.42, 0.05]} />
          {[-2.8, -1.7, -0.6, 0.5, 1.6, 2.7].map((wx, i) => (
            <mesh key={i} geometry={box} material={m.windowGlow} position={[wx, 1.95, 1.17]} scale={[0.72, 0.52, 0.04]} />
          ))}
        </group>

        {/* Passenger coach 2 (left) */}
        <group position={[-9.4, 0, 0]}>
          <mesh geometry={box} material={m.iron} position={[0, 0.4, 0]} scale={[7.6, 0.45, 2.3]} castShadow />
          <mesh geometry={box} material={m.trainBlue} position={[0, 1.52, 0]} scale={[7.4, 1.85, 2.25]} castShadow />
          <mesh geometry={box} material={m.trainCream} position={[0, 1.95, 1.14]} scale={[7.4, 0.72, 0.04]} />
          <mesh geometry={box} material={m.roof} position={[0, 2.52, 0]} scale={[7.5, 0.22, 2.35]} />
        </group>
      </group>

      {/* Platform canopy iron columns & hanging Vietnamese station sign */}
      {[-5.5, 0, 5.5].map((cx, i) => (
        <group key={i} position={[cx, 0, 4.1]}>
          <mesh geometry={cyl} material={m.iron} position={[0, 2.1, 0]} scale={[0.14, 4.2, 0.14]} castShadow />
        </group>
      ))}
      <mesh geometry={box} material={m.roof} position={[0, 4.25, 4.3]} scale={[15, 0.18, 2.8]} castShadow />
      <mesh geometry={box} material={m.sign} position={[0, 3.65, 4.15]} scale={[4.4, 0.88, 0.1]} castShadow />

      {/* Colonial yellow-ochre Vietnamese Station Building on the right */}
      <group position={[9.8, 0, 4.2]}>
        <mesh geometry={box} material={m.wallOchre} position={[0, 2.1, 0]} scale={[7.2, 4.2, 2.6]} castShadow receiveShadow />
        <mesh geometry={box} material={m.trimCream} position={[0, 4.0, 1.32]} scale={[7.3, 0.22, 0.1]} />
        <mesh geometry={box} material={m.roof} position={[0, 4.5, 0]} scale={[7.8, 0.7, 3.1]} castShadow />
        {[-2.0, 0, 2.0].map((wx, i) => (
          <group key={i} position={[wx, 1.6, 1.32]}>
            <mesh geometry={box} material={m.shutter} scale={[1.1, 1.5, 0.08]} />
            <mesh geometry={box} material={m.windowGlow} position={[0, 0, 0.03]} scale={[0.8, 1.2, 0.05]} />
          </group>
        ))}
      </group>

      {/* Platform wooden bench & vintage suitcases */}
      <group position={[-3.6, 0, 4.4]}>
        <mesh geometry={box} material={m.woodD} position={[0, 0.45, 0]} scale={[1.8, 0.1, 0.55]} castShadow />
        <mesh geometry={box} material={m.woodD} position={[0, 0.82, -0.22]} scale={[1.8, 0.45, 0.08]} castShadow />
        <mesh geometry={box} material={m.iron} position={[-0.75, 0.22, 0]} scale={[0.08, 0.44, 0.48]} />
        <mesh geometry={box} material={m.iron} position={[0.75, 0.22, 0]} scale={[0.08, 0.44, 0.48]} />
      </group>

      {/* Distant trees across the tracks */}
      {[-18, -11, -3, 6, 14, 21].map((tx, i) => (
        <group key={i} position={[tx, 0, -14]}>
          <mesh geometry={cyl} material={m.woodD} position={[0, 1.2, 0]} scale={[0.35, 2.6, 0.35]} />
          <mesh geometry={sph} material={m.tree} position={[0, 3.4, 0]} scale={[3.2, 3.4, 3.0]} />
        </group>
      ))}
    </group>
  );
};
