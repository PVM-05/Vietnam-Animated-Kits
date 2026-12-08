// Rich 3D Modern Vietnamese Office kit (Văn Phòng Công Sở — Ngách 6 & 8)
// Interactive `powerOn` prop + detailed monitors, keyboards, mugs, filing cabinets, water cooler, city window & binders!
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {lookToon, type Tod} from '../../look/look';
import {drawPlaque} from '../../look/draw';
import {PolyModel} from '../PolyModel';

const box = new THREE.BoxGeometry(1, 1, 1);
const cyl = new THREE.CylinderGeometry(0.5, 0.5, 1, 12);
const sph = new THREE.SphereGeometry(0.5, 12, 10);

export type OfficeOpts = {
  tod?: Tod;
  powerOn?: boolean;
  boardTitle?: string;
  boardSub?: string;
};

export function officeSolids(): [number, number, number, number, number, number, string][] {
  return [
    [-7.5, 7.5, 0, 4.4, -2.6, -2.0, 'office back wall'],
    [-7.6, -7.0, 0, 4.4, -2.6, 9.0, 'office left wall'],
    [7.0, 7.6, 0, 4.4, -2.6, 9.0, 'office right wall'],
  ];
}

function drawMonitor(on: boolean) {
  const c = document.createElement('canvas');
  c.width = 512; c.height = 320;
  const g = c.getContext('2d')!;
  if (!on) {
    g.fillStyle = '#121722'; g.fillRect(0, 0, 512, 320);
  } else {
    g.fillStyle = '#1e2c3d'; g.fillRect(0, 0, 512, 320);
    g.fillStyle = '#2d4561'; g.fillRect(0, 0, 512, 38);
    g.fillStyle = '#4dabf7'; g.fillRect(18, 56, 210, 110);
    g.fillStyle = '#ffd43b'; g.fillRect(244, 56, 250, 48);
    g.fillStyle = '#51cf66'; g.fillRect(244, 118, 250, 48);
    for (let i = 0; i < 4; i++) {
      g.fillStyle = '#cbd5e1'; g.fillRect(18, 190 + i * 28, 476, 14);
    }
  }
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

function drawCityWindow(tod: Tod) {
  const c = document.createElement('canvas');
  c.width = 512; c.height = 288;
  const g = c.getContext('2d')!;
  const gr = g.createLinearGradient(0, 0, 0, 288);
  if (tod === 'day') { gr.addColorStop(0, '#5a9ed6'); gr.addColorStop(1, '#cde6f7'); }
  else { gr.addColorStop(0, '#3a4a7a'); gr.addColorStop(1, '#e89d74'); }
  g.fillStyle = gr; g.fillRect(0, 0, 512, 288);
  // Distant city skyline buildings
  const bldgs = [[18, 120, 68], [94, 80, 74], [178, 140, 62], [250, 95, 80], [340, 115, 70], [420, 135, 76]];
  for (const [x, top, w] of bldgs) {
    g.fillStyle = tod === 'day' ? '#6c8aa6' : '#2c3554';
    g.fillRect(x, top, w, 288 - top);
    g.fillStyle = tod === 'day' ? 'rgba(255,255,255,0.35)' : 'rgba(255,220,120,0.45)';
    for (let wy = top + 14; wy < 270; wy += 24) {
      for (let wx = x + 10; wx < x + w - 14; wx += 18) g.fillRect(wx, wy, 10, 12);
    }
  }
  // Subtle window reflection stripes
  g.fillStyle = 'rgba(255,255,255,0.16)';
  g.beginPath(); g.moveTo(310, 0); g.lineTo(370, 0); g.lineTo(220, 288); g.lineTo(160, 288); g.closePath(); g.fill();
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

export const Office: React.FC<OfficeOpts> = ({
  tod = 'day',
  powerOn = true,
  boardTitle = 'KẾ HOẠCH CÔNG VIỆC TUẦN NÀY',
  boardSub = 'DỰ ÁN · LỊCH HỌP · BÁO CÁO',
}) => {
  const m = useMemo(() => {
    const wbTex = drawPlaque(
      [[boardTitle, 1.1, '#1e2c3a'], [boardSub, 0.72, '#c8432a']],
      {w: 1024, h: 320, bg: '#f7f9fc', border: '#3a4a5e', inner: '#cbd5e1', rivets: false},
    );
    return {
      floor: lookToon({color: '#6e7887'}),
      wall: lookToon({color: '#ebeef2'}),
      accent: lookToon({color: '#2c5364'}),
      desk: lookToon({color: '#e6d4b8'}),
      woodD: lookToon({color: '#5a3d28'}),
      iron: lookToon({color: '#2d333d'}),
      cabinet: lookToon({color: '#b8c2cc'}),
      screen: new THREE.MeshBasicMaterial({map: drawMonitor(powerOn)}),
      windowTex: new THREE.MeshBasicMaterial({map: drawCityWindow(tod)}),
      plant: lookToon({color: '#3c8050'}),
      pot: lookToon({color: '#c96f40'}),
      whiteboard: lookToon({map: wbTex}),
      chair: lookToon({color: '#2f3640'}),
      mug: lookToon({color: '#f2f4f8'}),
      waterBottle: lookToon({color: '#6ec6ff'}),
      folderR: lookToon({color: '#c8432a'}),
      folderB: lookToon({color: '#2f6f8f'}),
      folderY: lookToon({color: '#f2b234'}),
      ledOn: lookToon({color: '#ffffff', emissive: '#e8f4ff', emissiveIntensity: 0.8}),
      ledOff: lookToon({color: '#8c94a0'}),
    };
  }, [tod, powerOn, boardTitle, boardSub]);

  return (
    <group>
      {/* Carpeted office floor & walls */}
      <mesh geometry={box} material={m.floor} position={[0, -0.1, 3.2]} scale={[15, 0.2, 12]} receiveShadow />
      <mesh geometry={box} material={m.wall} position={[0, 2.2, -2.2]} scale={[15, 4.4, 0.2]} receiveShadow />
      <mesh geometry={box} material={m.accent} position={[0, 0.55, -2.08]} scale={[15, 1.1, 0.05]} />
      <mesh geometry={box} material={m.wall} position={[-7.2, 2.2, 3.2]} scale={[0.2, 4.4, 12]} />
      <mesh geometry={box} material={m.wall} position={[7.2, 2.2, 3.2]} scale={[0.2, 4.4, 12]} />

      {/* Ceiling LED Panels */}
      {[-3.2, 0, 3.2].map((lx, i) => (
        <mesh key={i} geometry={box} material={powerOn ? m.ledOn : m.ledOff} position={[lx, 4.2, 1.2]} scale={[1.6, 0.06, 0.65]} />
      ))}

      {/* Large City Skyline Glass Window with Mullions on Left + Whiteboard on Right */}
      <group position={[-3.2, 2.3, -2.06]}>
        <mesh geometry={box} material={m.iron} scale={[4.6, 2.3, 0.08]} />
        <mesh geometry={box} material={m.windowTex} position={[0, 0, 0.04]} scale={[4.3, 2.02, 0.03]} />
        <mesh geometry={box} material={m.iron} position={[-0.75, 0, 0.06]} scale={[0.07, 2.05, 0.04]} />
        <mesh geometry={box} material={m.iron} position={[0.75, 0, 0.06]} scale={[0.07, 2.05, 0.04]} />
        <mesh geometry={box} material={m.iron} position={[0, 0.15, 0.06]} scale={[4.35, 0.07, 0.04]} />
      </group>
      <mesh geometry={box} material={m.whiteboard} position={[2.6, 2.3, -2.04]} scale={[4.6, 1.65, 0.08]} castShadow />
      <mesh geometry={box} material={m.iron} position={[2.6, 1.44, -1.96]} scale={[4.6, 0.07, 0.16]} />

      {/* Tall Filing Cabinets & Water Cooler against Back Wall */}
      <group position={[-6.1, 0, -1.55]}>
        <mesh geometry={box} material={m.cabinet} position={[0, 1.0, 0]} scale={[1.05, 2.0, 0.65]} castShadow receiveShadow />
        {[0.45, 1.0, 1.55].map((dy, i) => (
          <mesh key={i} geometry={box} material={m.iron} position={[0, dy, 0.34]} scale={[0.32, 0.06, 0.04]} />
        ))}
      </group>
      <group position={[5.9, 0, -1.55]}>
        <mesh geometry={box} material={m.mug} position={[0, 0.52, 0]} scale={[0.52, 1.04, 0.52]} castShadow />
        <mesh geometry={cyl} material={m.waterBottle} position={[0, 1.32, 0]} scale={[0.42, 0.56, 0.42]} />
      </group>

      {/* Rich Workstations (Monitors, Keyboards, Mugs, Stacked Folders, Chairs) */}
      {[-3.0, 3.0].map((dx, i) => (
        <group key={i} position={[dx, 0, 1.8]}>
          <mesh geometry={box} material={m.desk} position={[0, 0.76, 0]} scale={[2.5, 0.08, 1.1]} castShadow receiveShadow />
          <mesh geometry={box} material={m.iron} position={[-1.12, 0.38, 0]} scale={[0.08, 0.76, 0.94]} />
          <mesh geometry={box} material={m.iron} position={[1.12, 0.38, 0]} scale={[0.08, 0.76, 0.94]} />
          {/* Monitor */}
          <mesh geometry={box} material={m.iron} position={[0, 1.18, -0.22]} scale={[0.98, 0.58, 0.06]} castShadow />
          <mesh geometry={box} material={m.screen} position={[0, 1.18, -0.18]} scale={[0.9, 0.5, 0.02]} />
          <mesh geometry={box} material={m.iron} position={[0, 0.86, -0.22]} scale={[0.12, 0.16, 0.12]} />
          {/* Keyboard & Mouse */}
          <mesh geometry={box} material={m.iron} position={[-0.08, 0.82, 0.14]} scale={[0.52, 0.03, 0.18]} />
          <mesh geometry={box} material={m.iron} position={[0.32, 0.82, 0.14]} scale={[0.1, 0.03, 0.14]} />
          {/* Coffee Mug + Stacked Folders */}
          <mesh geometry={cyl} material={m.mug} position={[0.72, 0.88, 0.15]} scale={[0.12, 0.16, 0.12]} />
          <mesh geometry={box} material={m.folderR} position={[-0.82, 0.84, -0.05]} scale={[0.36, 0.06, 0.28]} />
          <mesh geometry={box} material={m.folderB} position={[-0.8, 0.9, -0.05]} rotation={[0, 0.12, 0]} scale={[0.36, 0.06, 0.28]} />
          <mesh geometry={box} material={m.folderY} position={[-0.84, 0.96, -0.05]} rotation={[0, -0.08, 0]} scale={[0.36, 0.06, 0.28]} />
          {/* Chair */}
          <mesh geometry={box} material={m.chair} position={[0, 0.48, 0.78]} scale={[0.56, 0.09, 0.52]} />
          <mesh geometry={box} material={m.chair} position={[0, 0.88, 1.0]} scale={[0.52, 0.72, 0.08]} />
          <mesh geometry={cyl} material={m.iron} position={[0, 0.24, 0.78]} scale={[0.08, 0.48, 0.08]} />
        </group>
      ))}

      {/* Potted Office Plants & Polyfork Office Props */}
      {[-5.6, 5.6].map((px, i) => (
        <PolyModel key={i} file="potted-shrub-43bd21.glb" position={[px, 0, 0.3]} height={1.35} />
      ))}
      <PolyModel file="office-chair-7c9874.glb" position={[-4.8, 0, -0.6]} rotation={[0, 0.5, 0]} height={1.15} />
      <PolyModel file="bookshelf-5e881a.glb" position={[6.2, 0, 1.5]} rotation={[0, -Math.PI / 2, 0]} height={1.9} />
    </group>
  );
};
