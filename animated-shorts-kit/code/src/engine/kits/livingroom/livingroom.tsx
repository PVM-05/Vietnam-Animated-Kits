// Rich 3D Vietnamese Family Living Room kit (Phòng Khách Gia Đình Việt — Ngách 1, 6, 10)
// Interactive `powerOn` prop: ceiling fan spins/stops, TV broadcast turns on/off, lamps turn on/off, candle glows during blackout!
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {lookToon, type Tod} from '../../look/look';
import {drawPlaque} from '../../look/draw';
import {PolyModel} from '../PolyModel';

const box = new THREE.BoxGeometry(1, 1, 1);
const cyl = new THREE.CylinderGeometry(0.5, 0.5, 1, 14);
const sph = new THREE.SphereGeometry(0.5, 12, 10);

export type LivingRoomOpts = {
  tod?: Tod;
  f?: number;
  powerOn?: boolean;
  calMonth?: string;
  calDay?: string;
};

export function livingRoomSolids(): [number, number, number, number, number, number, string][] {
  return [
    [-7.0, 7.0, 0, 4.2, -2.6, -2.0, 'livingroom back wall'],
    [-7.2, -6.6, 0, 4.2, -2.6, 9.0, 'livingroom left wall'],
    [6.6, 7.2, 0, 4.2, -2.6, 9.0, 'livingroom right wall'],
  ];
}

function drawTVScreen(on: boolean) {
  const c = document.createElement('canvas');
  c.width = 512; c.height = 288;
  const g = c.getContext('2d')!;
  if (!on) {
    g.fillStyle = '#10141c';
    g.fillRect(0, 0, 512, 288);
    g.fillStyle = 'rgba(255,255,255,0.06)';
    g.beginPath(); g.moveTo(280, 0); g.lineTo(360, 0); g.lineTo(180, 288); g.lineTo(100, 288); g.closePath(); g.fill();
  } else {
    const gr = g.createLinearGradient(0, 0, 512, 288);
    gr.addColorStop(0, '#1e4e8c'); gr.addColorStop(1, '#3b88c3');
    g.fillStyle = gr; g.fillRect(0, 0, 512, 288);
    // News studio graphics
    g.fillStyle = '#d93829'; g.fillRect(0, 224, 512, 64);
    g.fillStyle = '#ffd43b'; g.fillRect(0, 218, 512, 8);
    g.fillStyle = '#ffffff'; g.font = '900 32px "Be Vietnam Pro", sans-serif';
    g.fillText('THỜI SỰ 20:00 · TIN TỨC', 24, 266);
    // Studio anchor silhouette
    g.fillStyle = '#fdf9f6'; g.beginPath(); g.arc(256, 112, 34, 0, 7); g.fill();
    g.fillStyle = '#24344c'; g.fillRect(216, 146, 80, 72);
  }
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

export const LivingRoom: React.FC<LivingRoomOpts> = ({
  tod = 'day',
  f = 0,
  powerOn = true,
  calMonth = 'THÁNG 12',
  calDay = '08',
}) => {
  const m = useMemo(() => {
    const calTex = drawPlaque(
      [[calMonth, 0.95, '#ffd43b'], [calDay, 1.8, '#fff8e1']],
      {w: 512, h: 512, bg: '#b82e24', border: '#ffd43b', inner: '#f7d97e', rivets: false},
    );
    return {
      tile: lookToon({color: '#e5d4b7'}),
      rug: lookToon({color: '#9e3b33'}),
      rugTrim: lookToon({color: '#e8b64a'}),
      wall: lookToon({color: '#f5e4c2'}),
      wallTrim: lookToon({color: '#c9a97c'}),
      wood: lookToon({color: '#8c542e'}),
      woodL: lookToon({color: '#b87d4b'}),
      woodD: lookToon({color: '#522e18'}),
      cushion: lookToon({color: '#c84a32'}),
      pillow: lookToon({color: '#e8b64a'}),
      teal: lookToon({color: '#2e6f68'}),
      gold: lookToon({color: '#e8b64a'}),
      ceramic: lookToon({color: '#f7f3ea'}),
      curtain: lookToon({color: '#346a73'}),
      skyOut: lookToon({color: tod === 'day' ? '#88c4e8' : '#223052', emissive: tod === 'day' ? '#4a8ec2' : '#101830', emissiveIntensity: 0.35}),
      plant: lookToon({color: '#3c8050'}),
      pot: lookToon({color: '#c46a3a'}),
      tvFrame: lookToon({color: '#1e222b'}),
      tvScreen: new THREE.MeshBasicMaterial({map: drawTVScreen(powerOn)}),
      lampOn: lookToon({color: '#fff0b3', emissive: '#ffbf47', emissiveIntensity: 0.9}),
      lampOff: lookToon({color: '#8a8275'}),
      candle: lookToon({color: '#f7f2e4'}),
      flame: new THREE.MeshBasicMaterial({color: '#ffae2b'}),
      fanBlade: lookToon({color: '#d8e4e0'}),
      iron: lookToon({color: '#2b303a'}),
      cal: lookToon({map: calTex}),
      bookR: lookToon({color: '#c8432a'}),
      bookB: lookToon({color: '#2f6f8f'}),
      bookG: lookToon({color: '#3f7a52'}),
      bookY: lookToon({color: '#e6b23a'}),
    };
  }, [tod, powerOn, calMonth, calDay]);

  const t = f / 30;
  const fanRot = powerOn ? t * 7.5 : 0.4;
  const flicker = 1 + Math.sin(t * 18) * 0.12;

  return (
    <group>
      {/* Tiled floor, woven living-room rug & walls */}
      <mesh geometry={box} material={m.tile} position={[0, -0.1, 3.2]} scale={[14, 0.2, 12]} receiveShadow />
      <mesh geometry={box} material={m.rugTrim} position={[0, 0.004, 0.55]} scale={[4.4, 0.01, 2.5]} receiveShadow />
      <mesh geometry={box} material={m.rug} position={[0, 0.008, 0.55]} scale={[4.1, 0.01, 2.2]} receiveShadow />

      <mesh geometry={box} material={m.wall} position={[0, 2.1, -2.2]} scale={[14, 4.2, 0.2]} receiveShadow />
      <mesh geometry={box} material={m.woodD} position={[0, 0.12, -2.08]} scale={[14, 0.24, 0.05]} />
      <mesh geometry={box} material={m.wallTrim} position={[0, 3.95, -2.08]} scale={[14, 0.16, 0.08]} />
      <mesh geometry={box} material={m.wall} position={[-6.8, 2.1, 3.2]} scale={[0.2, 4.2, 12]} />
      <mesh geometry={box} material={m.wall} position={[6.8, 2.1, 3.2]} scale={[0.2, 4.2, 12]} />

      {/* Spinning / Stopped Ceiling Fan (Quạt trần) + Ceiling Fluorescent Tube */}
      <group position={[0, 3.75, 0.4]}>
        <mesh geometry={cyl} material={m.iron} position={[0, 0.25, 0]} scale={[0.08, 0.5, 0.08]} />
        <mesh geometry={cyl} material={m.fanBlade} position={[0, 0, 0]} scale={[0.38, 0.12, 0.38]} />
        <group rotation={[0, fanRot, 0]}>
          {[0, 1, 2].map((i) => (
            <group key={i} rotation={[0, (i * Math.PI * 2) / 3, 0]}>
              <mesh geometry={box} material={m.fanBlade} position={[0.72, 0, 0]} scale={[1.25, 0.03, 0.22]} />
            </group>
          ))}
        </group>
      </group>
      <mesh geometry={box} material={powerOn ? m.lampOn : m.lampOff} position={[0, 3.95, -1.6]} scale={[2.2, 0.08, 0.12]} />

      {/* Curtained Window on Left-Back Wall + Wall Clock + Vietnamese Red Wall Calendar */}
      <group position={[-4.5, 2.2, -2.06]}>
        <mesh geometry={box} material={m.woodD} scale={[2.1, 1.85, 0.08]} />
        <mesh geometry={box} material={m.skyOut} position={[0, 0, 0.03]} scale={[1.85, 1.6, 0.03]} />
        <mesh geometry={box} material={m.woodD} position={[0, 0, 0.05]} scale={[0.07, 1.65, 0.04]} />
        <mesh geometry={box} material={m.woodD} position={[0, 0, 0.05]} scale={[1.9, 0.07, 0.04]} />
        <mesh geometry={box} material={m.curtain} position={[-0.95, 0, 0.1]} scale={[0.42, 2.05, 0.08]} />
        <mesh geometry={box} material={m.curtain} position={[0.95, 0, 0.1]} scale={[0.42, 2.05, 0.08]} />
        <mesh geometry={cyl} material={m.woodD} position={[0, 1.05, 0.1]} rotation={[0, 0, Math.PI / 2]} scale={[0.06, 2.5, 0.06]} />
      </group>
      <mesh geometry={box} material={m.cal} position={[-2.25, 2.2, -2.05]} scale={[0.72, 0.92, 0.06]} castShadow />
      {/* Wall Clock */}
      <group position={[2.2, 2.75, -2.05]}>
        <mesh geometry={cyl} material={m.woodD} rotation={[Math.PI / 2, 0, 0]} scale={[0.56, 0.08, 0.56]} />
        <mesh geometry={cyl} material={m.ceramic} rotation={[Math.PI / 2, 0, 0]} position={[0, 0, 0.03]} scale={[0.46, 0.04, 0.46]} />
        <mesh geometry={box} material={m.iron} position={[0, 0.08, 0.06]} scale={[0.03, 0.18, 0.02]} />
        <mesh geometry={box} material={m.iron} position={[0.07, 0, 0.06]} scale={[0.14, 0.03, 0.02]} />
      </group>

      {/* Framed Landscape Painting above Sofa */}
      <group position={[0, 2.42, -2.05]}>
        <mesh geometry={box} material={m.woodD} scale={[2.5, 1.28, 0.06]} />
        <mesh geometry={box} material={m.teal} position={[0, 0, 0.03]} scale={[2.25, 1.05, 0.03]} />
        <mesh geometry={sph} material={m.gold} position={[0.55, 0.22, 0.05]} scale={[0.34, 0.34, 0.05]} />
      </group>

      {/* Wooden Family Sofa with Throw Pillows */}
      <group position={[0, 0, -1.25]}>
        <mesh geometry={box} material={m.wood} position={[0, 0.36, 0]} scale={[3.4, 0.38, 0.95]} castShadow receiveShadow />
        <mesh geometry={box} material={m.cushion} position={[0, 0.58, 0.02]} scale={[3.15, 0.14, 0.82]} />
        <mesh geometry={box} material={m.woodD} position={[0, 0.88, -0.42]} scale={[3.4, 0.72, 0.12]} castShadow />
        <mesh geometry={box} material={m.woodD} position={[-1.65, 0.62, 0]} scale={[0.14, 0.52, 0.95]} />
        <mesh geometry={box} material={m.woodD} position={[1.65, 0.62, 0]} scale={[0.14, 0.52, 0.95]} />
        <mesh geometry={box} material={m.pillow} position={[-1.2, 0.82, -0.18]} rotation={[0.15, 0.2, 0.12]} scale={[0.42, 0.38, 0.16]} />
        <mesh geometry={box} material={m.pillow} position={[1.2, 0.82, -0.18]} rotation={[0.15, -0.2, -0.12]} scale={[0.42, 0.38, 0.16]} />
      </group>

      {/* Low Wooden Tea Table with Teapot, 4 Teacups & Blackout Candle */}
      <group position={[0, 0, 0.12]}>
        <mesh geometry={box} material={m.woodL} position={[0, 0.44, 0]} scale={[1.65, 0.08, 0.78]} castShadow receiveShadow />
        {[[-0.72, -0.3], [0.72, -0.3], [-0.72, 0.3], [0.72, 0.3]].map(([lx, lz], i) => (
          <mesh key={i} geometry={box} material={m.woodD} position={[lx, 0.22, lz]} scale={[0.08, 0.44, 0.08]} />
        ))}
        {/* Ceramic teapot & cups */}
        <mesh geometry={sph} material={m.ceramic} position={[-0.25, 0.58, 0]} scale={[0.24, 0.2, 0.24]} />
        {[0.1, 0.26, 0.42].map((cx, i) => (
          <mesh key={i} geometry={cyl} material={m.ceramic} position={[cx, 0.53, (i % 2 === 0 ? 0.12 : -0.12)]} scale={[0.09, 0.1, 0.09]} />
        ))}
        {/* Flickering Candle when power is off */}
        {!powerOn && (
          <group position={[-0.55, 0.48, 0.12]}>
            <mesh geometry={cyl} material={m.candle} position={[0, 0.1, 0]} scale={[0.07, 0.2, 0.07]} />
            <mesh geometry={sph} material={m.flame} position={[0, 0.24, 0]} scale={[0.055 * flicker, 0.11 * flicker, 0.055 * flicker]} />
          </group>
        )}
      </group>

      {/* TV Console Cabinet + Interactive TV Screen + Potted Plant on Right */}
      <group position={[4.15, 0, -1.45]}>
        <mesh geometry={box} material={m.wood} position={[0, 0.42, 0]} scale={[2.2, 0.84, 0.72]} castShadow receiveShadow />
        <mesh geometry={box} material={m.tvFrame} position={[0, 1.38, 0]} scale={[1.75, 1.02, 0.08]} castShadow />
        <mesh geometry={box} material={m.tvScreen} position={[0, 1.38, 0.05]} scale={[1.62, 0.9, 0.02]} />
        <mesh geometry={box} material={m.iron} position={[0, 0.86, 0]} scale={[0.45, 0.06, 0.24]} />
      </group>

      {/* Bookshelf packed with colorful books + Standing Lamp + Potted Plant on Left */}
      <group position={[-5.35, 0, -1.45]}>
        <mesh geometry={box} material={m.woodD} position={[0, 1.05, 0]} scale={[1.25, 2.1, 0.45]} castShadow receiveShadow />
        {[0.45, 0.95, 1.45].map((by, row) => (
          <group key={row} position={[0, by, 0.05]}>
            {[-0.4, -0.22, -0.05, 0.14, 0.34].map((bx, i) => (
              <mesh
                key={i}
                geometry={box}
                material={[m.bookR, m.bookB, m.bookG, m.bookY][(i + row) % 4]}
                position={[bx, 0.14, 0]}
                scale={[0.14, 0.3 + ((i + row) % 2) * 0.06, 0.28]}
              />
            ))}
          </group>
        ))}
      </group>
      <group position={[-3.45, 0, -1.35]}>
        <mesh geometry={cyl} material={m.woodD} position={[0, 0.95, 0]} scale={[0.08, 1.9, 0.08]} castShadow />
        <mesh geometry={cyl} material={powerOn ? m.lampOn : m.lampOff} position={[0, 1.95, 0]} scale={[0.56, 0.44, 0.56]} />
      </group>
      <group position={[5.8, 0, -1.3]}>
        <PolyModel file="potted-shrub-43bd21.glb" height={1.35} />
      </group>
      <PolyModel file="bookshelf-5e881a.glb" position={[-6.1, 0, 0.7]} rotation={[0, Math.PI / 2, 0]} height={1.95} />
      <PolyModel file="floor-lamp-f0ba3f.glb" position={[2.65, 0, -1.4]} height={1.85} />
    </group>
  );
};
