// Rich 3D Set for v2_l01_c2 (Long 16:9 Chapter 2: Cơn Sốt Tiền Mặt & Nước Sạch)
// Uses SkyWeather3D, CityBackdropVN, BookshelfVN, BeverageCoolerVN, GroceryShelvesVN, edge-to-edge TubeHouseVN.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {shotAt} from '../../engine/core/clock';
import {PolyModel} from '../../engine/kits/PolyModel';
import {CompareScale3D} from '../../engine/fx/Explainers3D';
import {BrandMark3D} from '../../engine/fx/BrandMark3D';
import {SkyWeather3D} from '../../engine/fx/SkyWeather3D';
import {
  TubeHouseVN, CityBackdropVN, RoadMarkingsVN, ElectricPoleVN, OverheadWiresVN,
  TraDaStallVN, VendorCartVN, CeilingLampVN, WindowWithCurtainsVN, WallDecorVN,
  WallACUnit, BookshelfVN, BeverageCoolerVN, GroceryShelvesVN, WaterJugStackVN,
  PlasticStoolVN, MovingTrafficVN, makeBrickPlasterTex,
} from '../../engine/kits/vn_props';
import type {StoryHudSpec} from '../../engine/fx/StoryHUD';
import type {TransitionCue} from '../../engine/fx/Transitions';
import {SHOT_REAL as R} from './timeline';
import type {Stage} from './stage';

export const AUDIO = {
  voice: 'v2_l01_c2/voice.wav',
  bed: 'v2_l01_c2/bed.wav',
};

export const HUD: StoryHudSpec = {
  kind: 'survival_clock',
  day: 1,
  startHour: 32,
  keys: [
    [R.c2_01_cashier, 32.25],
    [R.c2_02_qr_dead, 32.42],
    [R.c2_03_atm_queue, 34.25],
    [R.c2_04_water_pump, 36.5],
    [R.c2_05_fridge_chart, 40.0],
    [R.c2_06_cliff, 42.0],
  ],
  label: 'MẤT ĐIỆN',
};

export const TRANSITIONS: TransitionCue[] = [
  {t: Math.max(0, R.c2_03_atm_queue - 0.12), dur: 0.3, kind: 'wipe'},
  {t: Math.max(0, R.c2_04_water_pump - 0.12), dur: 0.3, kind: 'time_skip'},
  {t: Math.max(0, R.c2_05_fridge_chart - 0.12), dur: 0.3, kind: 'wipe'},
  {t: Math.max(0, R.c2_06_cliff - 0.12), dur: 0.3, kind: 'wipe'},
];

export const useSetData = () => null;

function makeSignTex(title: string, bg: string, fg: string, crossRed = false): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 256;
  c.height = 256;
  const ctx = c.getContext('2d');
  if (!ctx) return null;
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, 256, 256);
  ctx.strokeStyle = '#241726';
  ctx.lineWidth = 10;
  ctx.strokeRect(10, 10, 236, 236);
  ctx.fillStyle = fg;
  ctx.font = '900 44px "Be Vietnam Pro", Arial, sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(title, 128, 70);
  // Stylized QR blocks
  ctx.fillStyle = '#212529';
  for (let r = 0; r < 5; r++) {
    for (let col = 0; col < 5; col++) {
      if ((r + col) % 2 === 0 || (r === 0 && col < 2)) {
        ctx.fillRect(68 + col * 24, 108 + r * 24, 18, 18);
      }
    }
  }
  if (crossRed) {
    ctx.strokeStyle = '#e03131';
    ctx.lineWidth = 18;
    ctx.beginPath();
    ctx.moveTo(32, 32); ctx.lineTo(224, 224);
    ctx.moveTo(224, 32); ctx.lineTo(32, 224);
    ctx.stroke();
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

const WaterPumpDiagram3D: React.FC<{position: [number, number, number]; progress: number}> = ({position, progress}) => {
  const dryFloors = Math.min(4, Math.floor(progress * 5));
  const titleTex = useMemo(() => {
    if (typeof document === 'undefined') return null;
    const c = document.createElement('canvas');
    c.width = 512; c.height = 96;
    const ctx = c.getContext('2d');
    if (!ctx) return null;
    ctx.fillStyle = '#241726'; ctx.fillRect(0, 0, 512, 96);
    ctx.strokeStyle = '#ffd43b'; ctx.lineWidth = 6; ctx.strokeRect(4, 4, 504, 88);
    ctx.fillStyle = '#ffd43b'; ctx.font = '900 38px "Be Vietnam Pro", Arial, sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText('TRẠM BƠM TẮT · TẦNG 5–8 CẠN NƯỚC', 256, 48, 484);
    const tex = new THREE.CanvasTexture(c);
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  }, []);
  return (
    <group position={position}>
      {/* Dark presentation board + clear Vietnamese header */}
      <mesh><boxGeometry args={[3.4, 2.2, 0.12]} /><meshToonMaterial color="#1d2b44" /></mesh>
      {titleTex && (
        <mesh position={[0, 1.32, 0.08]}><planeGeometry args={[3.1, 0.44]} /><meshBasicMaterial map={titleTex} /></mesh>
      )}
      {/* 8-story apartment building cutaway with window panes */}
      <group position={[0.55, -0.92, 0.1]}>
        {Array.from({length: 8}, (_, fl) => {
          const isUpperDry = fl >= 4 && (fl - 4) < dryFloors;
          const col = isUpperDry ? '#e03131' : fl < 4 ? '#339af0' : '#495057';
          return (
            <group key={fl} position={[0, 0.14 + fl * 0.22, 0]}>
              <mesh><boxGeometry args={[1.22, 0.18, 0.14]} /><meshToonMaterial color={col} /></mesh>
              {[-0.35, 0, 0.35].map((wx) => (
                <mesh key={wx} position={[wx, 0, 0.08]}><planeGeometry args={[0.16, 0.1]} /><meshBasicMaterial color="#f8f9fa" /></mesh>
              ))}
            </group>
          );
        })}
      </group>
      {/* Detailed industrial water booster pump motor + red valve wheel + pressure pipe */}
      <group position={[-0.95, -0.52, 0.12]}>
        <mesh position={[0, -0.18, 0]}><boxGeometry args={[0.72, 0.12, 0.36]} /><meshToonMaterial color="#343a40" /></mesh>
        <mesh rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.22, 0.22, 0.56, 12]} /><meshToonMaterial color="#1971c2" /></mesh>
        <mesh position={[0, 0.28, 0]}><cylinderGeometry args={[0.07, 0.07, 0.24, 10]} /><meshToonMaterial color="#adb5bd" /></mesh>
        <mesh position={[0, 0.42, 0.06]}><torusGeometry args={[0.14, 0.03, 8, 16]} /><meshToonMaterial color="#e03131" /></mesh>
        {/* Pipe going up to building */}
        <mesh position={[0.48, 0.22, 0]} rotation={[0, 0, Math.PI / 2]}>
          <cylinderGeometry args={[0.045, 0.045, 0.92, 8]} />
          <meshToonMaterial color="#868e96" />
        </mesh>
      </group>
    </group>
  );
};

export const SetBefore: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = ({f}) => {
  const {name, t} = shotAt(f);
  const shopWallTex = useMemo(() => makeBrickPlasterTex('#f0e4cc', '#d4b890', false), []);
  const ctrlWallTex = useMemo(() => makeBrickPlasterTex('#3a4864', '#242e44', false), []);
  const kitchenWallTex = useMemo(() => makeBrickPlasterTex('#e6dfd0', '#c4b8a0', false), []);
  const qrTex = useMemo(() => makeSignTex('MÃ QR', '#ffffff', '#1971c2', true), []);

  if (name === 'c2_01_cashier' || name === 'c2_02_qr_dead') {
    const ceilY = 3.6;
    return (
      <group>
        {/* Cozy Vietnamese Grocery Store Interior behind cashier counter */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[14, 12]} /><meshToonMaterial color="#cfc4ae" /></mesh>
        <mesh position={[0, 0.02, 0.4]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[4.6, 2.8]} /><meshToonMaterial color="#9e5a44" /></mesh>
        <mesh position={[0, ceilY, 2]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[14, 14]} /><meshToonMaterial color="#ece4d4" /></mesh>
        <mesh position={[0, ceilY / 2, -2.2]}><boxGeometry args={[10, ceilY, 0.2]} /><meshToonMaterial map={shopWallTex ?? undefined} color="#ffffff" /></mesh>
        <mesh position={[-3.9, ceilY / 2, 2]}><boxGeometry args={[0.2, ceilY, 12]} /><meshToonMaterial color="#e6dac2" /></mesh>
        <mesh position={[3.9, ceilY / 2, 2]}><boxGeometry args={[0.2, ceilY, 12]} /><meshToonMaterial color="#e6dac2" /></mesh>
        <CeilingLampVN x={0} z={-0.6} ceilingY={ceilY} drop={0.5} powerOn={false} />
        <WallDecorVN clockPos={[-1.6, 2.65, -2.06]} calPos={[-3.0, 2.0, -2.06]} />
        <GroceryShelvesVN position={[-1.9, 0, -1.85]} />
        <GroceryShelvesVN position={[1.4, 0, -1.85]} />
        <BeverageCoolerVN position={[3.2, 0, -1.55]} rotation={[0, -0.2, 0]} powerOn={false} />
        <WaterJugStackVN position={[-3.1, 0, -0.7]} />
        {/* Foreground framing props for 3-layer interior depth (C=2) */}
        <PolyModel file="wooden-crate-e46521.glb" position={[-2.9, 0, 1.65]} height={0.74} />
        <PolyModel file="potted-shrub-43bd21.glb" position={[3.0, 0, 1.55]} height={0.85} />
        {/* Wooden cashier counter with dead black POS terminal & red-crossed QR stand */}
        <mesh position={[0, 0.48, -0.55]} castShadow><boxGeometry args={[2.5, 0.96, 0.65]} /><meshToonMaterial color="#8c5830" /></mesh>
        <mesh position={[-0.55, 1.08, -0.55]}><boxGeometry args={[0.42, 0.26, 0.3]} /><meshToonMaterial color="#212529" /></mesh>
        <mesh position={[-0.55, 1.09, -0.39]}><planeGeometry args={[0.34, 0.18]} /><meshBasicMaterial color="#0b0d14" /></mesh>
        {/* QR code stand with red X */}
        <mesh position={[0.15, 1.2, -0.45]}>
          <boxGeometry args={[0.44, 0.48, 0.05]} />
          <meshToonMaterial color="#f8f9fa" />
        </mesh>
        {qrTex && (
          <mesh position={[0.15, 1.2, -0.42]}>
            <planeGeometry args={[0.38, 0.42]} />
            <meshBasicMaterial map={qrTex} />
          </mesh>
        )}
        {/* Bottled water on counter */}
        <mesh position={[0.75, 1.08, -0.5]}><cylinderGeometry args={[0.05, 0.055, 0.24, 10]} /><meshToonMaterial color="#74c0fc" /></mesh>
        <PolyModel file="wooden-crate-e46521.glb" position={[2.6, 0, 0.7]} height={0.78} />
        <BrandMark3D position={[2.6, 0.39, 1.1]} size={0.28} style="stencil" era="modern" />
        <PlasticStoolVN position={[-2.4, 0, 0.8]} color="#d03e2f" />
      </group>
    );
  }

  if (name === 'c2_03_atm_queue') {
    return (
      <group>
        <SkyWeather3D f={f} weather="sunny" z={-22} yBase={10.5} seed={91} />
        <CityBackdropVN z={-14.0} night={false} />
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#d4cab4" /></mesh>
        <mesh position={[0, 0.04, 3.3]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[60, 5.2]} /><meshToonMaterial color="#585c66" /></mesh>
        <RoadMarkingsVN zCenter={3.3} curbZ={0.95} />
        <OverheadWiresVN y={4.6} z={-1.8} span={32} />
        {/* Edge-to-edge TubeHouses extending far past left/right edges */}
        <TubeHouseVN position={[-14.4, 0, -4.4]} width={4.8} height={6.0} wallColor="#e6cf9e" trimColor="#b8733b" shopName="PHỞ BÒ GIA TRUYỀN" />
        <TubeHouseVN position={[-9.6, 0, -4.4]} width={4.8} height={6.6} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="TIỆM THUỐC TÂY" />
        <TubeHouseVN position={[-4.8, 0, -4.4]} width={4.8} height={6.2} wallColor="#d0e2f2" trimColor="#1971c2" shopName="NGÂN HÀNG ATM 24H" signBg="#1864ab" signFg="#ffd43b" />
        <TubeHouseVN position={[0.0, 0, -4.4]} width={4.8} height={6.8} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="CÀ PHÊ SỮA ĐÁ" />
        <TubeHouseVN position={[4.8, 0, -4.4]} width={4.8} height={5.8} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="TẠP HÓA BÌNH AN" />
        <TubeHouseVN position={[9.6, 0, -4.4]} width={4.8} height={6.4} wallColor="#e6cf9e" trimColor="#b8733b" shopName="HIỆU SÁCH NHÂN DÂN" />
        <TubeHouseVN position={[14.4, 0, -4.4]} width={4.8} height={6.1} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="CƠM BÌNH DÂN" />
        {/* Bank ATM Booth with 2 dead black ATM screens */}
        <group position={[-3.4, 0, -1.7]}>
          <mesh position={[0, 1.3, 0]} castShadow><boxGeometry args={[2.2, 2.6, 1.1]} /><meshToonMaterial color="#1864ab" /></mesh>
          <mesh position={[0, 2.52, 0.1]}><boxGeometry args={[2.35, 0.24, 1.25]} /><meshToonMaterial color="#ffd43b" /></mesh>
          {[-0.5, 0.5].map((ax) => (
            <group key={ax} position={[ax, 1.32, 0.58]}>
              <mesh><boxGeometry args={[0.72, 1.1, 0.08]} /><meshToonMaterial color="#dee2e6" /></mesh>
              <mesh position={[0, 0.16, 0.05]}><planeGeometry args={[0.56, 0.42]} /><meshBasicMaterial color="#0b0d14" /></mesh>
              <mesh position={[0, -0.25, 0.05]}><boxGeometry args={[0.48, 0.14, 0.04]} /><meshToonMaterial color="#495057" /></mesh>
            </group>
          ))}
        </group>
        <TraDaStallVN position={[5.6, 0, -0.2]} />
        <VendorCartVN position={[-6.2, 0, 1.8]} rotation={[0, 0.35, 0]} />
        {/* Poles placed strictly at boundaries between tube houses (x=±2.4) so ZERO signs are crossed (H=2) */}
        <ElectricPoleVN position={[2.4, 0, -1.6]} height={5.2} />
        <PolyModel file="street-lamp-29f365.glb" position={[-2.4, 0, -1.6]} height={4.2} />
        <PolyModel file="rental-scooter-031ee2.glb" position={[4.2, 0, 1.6]} rotation={[0, -0.6, 0]} height={1.12} />
        <MovingTrafficVN f={f} zNear={2.25} zFar={3.85} span={28} />
      </group>
    );
  }

  if (name === 'c2_04_water_pump') {
    const ceilY = 3.6;
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[16, 14]} /><meshToonMaterial color="#3c4456" /></mesh>
        <mesh position={[0, 0.02, 0.4]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[6.4, 3.8]} /><meshToonMaterial color="#3c5264" /></mesh>
        <mesh position={[0, ceilY, 2]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[16, 14]} /><meshToonMaterial color="#262e42" /></mesh>
        <mesh position={[0, ceilY / 2, -2.0]}><boxGeometry args={[12, ceilY, 0.2]} /><meshToonMaterial map={ctrlWallTex ?? undefined} color="#ffffff" /></mesh>
        <mesh position={[0, 0.52, -1.88]}><boxGeometry args={[11.6, 1.04, 0.06]} /><meshToonMaterial color="#5a4232" /></mesh>
        <CeilingLampVN x={-2.3} z={-0.6} ceilingY={ceilY} drop={0.42} powerOn />
        <WallACUnit position={[-2.2, 3.05, -1.86]} powerOn={false} />
        <WindowWithCurtainsVN position={[2.6, 1.95, -1.86]} width={1.6} height={1.15} nightOutside={false} />
        <WallDecorVN clockPos={[-1.85, 2.55, -1.86]} calPos={[-3.0, 1.9, -1.86]} />
        <PolyModel file="computer-bench-run-lit-87d9cf.glb" position={[-2.5, 0, -1.25]} rotation={[0, 0.35, 0]} height={1.35} />
        <BookshelfVN position={[3.85, 0, -1.55]} rotation={[0, -0.4, 0]} />
        <WaterJugStackVN position={[2.5, 0, -0.6]} />
        <PolyModel file="wooden-crate-e46521.glb" position={[-2.8, 0, 1.05]} height={0.76} />
        <WaterPumpDiagram3D position={[0.5, 1.5, 0]} progress={Math.min(1, t * 1.4)} />
      </group>
    );
  }

  if (name === 'c2_05_fridge_chart') {
    const ceilY = 3.6;
    const spikeVal = 0.35 + Math.min(1, t * 1.8) * 0.6;
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[16, 14]} /><meshToonMaterial color="#c9b496" /></mesh>
        <mesh position={[0, 0.02, 0.4]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[6.4, 3.8]} /><meshToonMaterial color="#7a4c3e" /></mesh>
        <mesh position={[0, ceilY, 2]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[16, 14]} /><meshToonMaterial color="#ece4d4" /></mesh>
        <mesh position={[0, ceilY / 2, -2.0]}><boxGeometry args={[12, ceilY, 0.2]} /><meshToonMaterial map={kitchenWallTex ?? undefined} color="#ffffff" /></mesh>
        <CeilingLampVN x={-2.3} z={-0.6} ceilingY={ceilY} drop={0.42} powerOn={false} />
        {/* Clock placed far left away from tall red NGÀY 02 x3 bar (H=2) */}
        <WallDecorVN clockPos={[-1.65, 2.65, -1.86]} calPos={[3.1, 1.9, -1.86]} />
        {/* Powerless household fridge (powerOn=false!) + water jug stack + bookshelf */}
        <BeverageCoolerVN position={[2.8, 0, -1.35]} rotation={[0, -0.35, 0]} powerOn={false} />
        <WaterJugStackVN position={[-2.9, 0, -1.1]} />
        <BookshelfVN position={[-3.7, 0, -1.55]} rotation={[0, 0.28, 0]} />
        {/* Crate moved left of host so pvm_host stands 100% unobstructed (H=2) */}
        <PolyModel file="wooden-crate-e46521.glb" position={[-3.05, 0, 0.35]} height={0.78} />
        <PolyModel file="potted-shrub-43bd21.glb" position={[2.45, 0, 0.85]} height={0.9} />
        <CompareScale3D
          position={[0.45, 0, 0]}
          leftLabel="NGÀY 01"
          rightLabel="NGÀY 02 x3"
          leftVal={0.32}
          rightVal={spikeVal}
          progress={1}
          leftColor="#4dabf7"
          rightColor="#e03131"
        />
      </group>
    );
  }

  // c2_06_cliff: Golden late afternoon Vietnamese street (edge-to-edge + SkyWeather3D golden!)
  return (
    <group>
      <SkyWeather3D f={f} weather="golden" z={-22} yBase={10.5} seed={102} />
      <CityBackdropVN z={-13.5} night={false} />
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#c9b898" /></mesh>
      <mesh position={[0, 0.04, 3.3]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[60, 5.2]} /><meshToonMaterial color="#585c66" /></mesh>
      <RoadMarkingsVN zCenter={3.3} curbZ={0.95} />
      {[-1.8, -1.1, -0.4, 0.3, 1.0, 1.7].map((zx) => (
        <mesh key={zx} position={[zx, 0.055, 1.85]} rotation={[-Math.PI / 2, 0, 0]}>
          <planeGeometry args={[0.38, 1.25]} />
          <meshBasicMaterial color="#ebe7dc" />
        </mesh>
      ))}
      <OverheadWiresVN y={4.6} z={-1.8} span={32} />
      <TubeHouseVN position={[-14.4, 0, -4.2]} width={4.8} height={6.0} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="PHỞ BÒ GIA TRUYỀN" />
      <TubeHouseVN position={[-9.6, 0, -4.2]} width={4.8} height={5.8} wallColor="#e6cf9e" trimColor="#b8733b" shopName="TRẠM Y TẾ PHƯỜNG" />
      <TubeHouseVN position={[-4.8, 0, -4.2]} width={4.8} height={6.4} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="TIỆM THUỐC TÂY" />
      <TubeHouseVN position={[0.0, 0, -4.2]} width={4.8} height={6.0} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="TẠP HÓA MINH ANH" />
      <TubeHouseVN position={[4.8, 0, -4.2]} width={4.8} height={6.6} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="CÀ PHÊ PHỐ CỔ" />
      <TubeHouseVN position={[9.6, 0, -4.2]} width={4.8} height={5.9} wallColor="#e6cf9e" trimColor="#b8733b" shopName="CƠM BÌNH DÂN" />
      <TubeHouseVN position={[14.4, 0, -4.2]} width={4.8} height={6.2} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="TIỆM BÁNH MÌ" />
      <TraDaStallVN position={[-4.2, 0, -0.6]} />
      <WaterJugStackVN position={[3.6, 0, -1.1]} />
      <VendorCartVN position={[5.2, 0, 1.8]} rotation={[0, -0.4, 0]} />
      <PolyModel file="rental-scooter-031ee2.glb" position={[-3.4, 0, 1.85]} rotation={[0, 0.5, 0]} height={1.12} />
      <PolyModel file="street-lamp-29f365.glb" position={[-1.8, 0, -1.6]} height={4.2} />
    </group>
  );
};

export const SetAfter: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = () => null;
