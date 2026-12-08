// Rich 3D Set for v2_l01_c3 (Chapter 3: Bệnh Viện Cạn Dầu & Cuộc Di Tản — SkyWeather3D rain + CityBackdropVN)
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {shotAt} from '../../engine/core/clock';
import {PolyModel} from '../../engine/kits/PolyModel';
import {CompareScale3D} from '../../engine/fx/Explainers3D';
import {VehicleStream3D} from '../../engine/fx/Transforms3D';
import {BrandMark3D} from '../../engine/fx/BrandMark3D';
import {SkyWeather3D} from '../../engine/fx/SkyWeather3D';
import {
  TubeHouseVN, CityBackdropVN, RoadMarkingsVN, ElectricPoleVN, OverheadWiresVN,
  TraDaStallVN, VendorCartVN, CeilingLampVN, WindowWithCurtainsVN, WallDecorVN,
  BookshelfVN, WaterJugStackVN, makeBrickPlasterTex,
} from '../../engine/kits/vn_props';
import type {StoryHudSpec} from '../../engine/fx/StoryHUD';
import type {TransitionCue} from '../../engine/fx/Transitions';
import {SHOT_REAL as R} from './timeline';
import type {Stage} from './stage';

export const AUDIO = {voice: 'v2_l01_c3/voice.wav', bed: 'v2_l01_c3/bed.wav'};

export const HUD: StoryHudSpec = {
  kind: 'survival_clock',
  day: 5,
  startHour: 14,
  keys: [
    [R.c3_01_hospital, 14.0],
    [R.c3_02_generator, 18.0],
    [R.c3_03_highway, 40.5],
    [R.c3_04_supply_chart, 58.0],
    [R.c3_05_cliff, 67.0],
  ],
  label: 'MẤT ĐIỆN',
};

export const TRANSITIONS: TransitionCue[] = [
  {t: Math.max(0, R.c3_02_generator - 0.12), dur: 0.3, kind: 'wipe'},
  {t: Math.max(0, R.c3_03_highway - 0.12), dur: 0.3, kind: 'time_skip'},
  {t: Math.max(0, R.c3_04_supply_chart - 0.12), dur: 0.3, kind: 'wipe'},
  {t: Math.max(0, R.c3_05_cliff - 0.12), dur: 0.3, kind: 'wipe'},
];

export const useSetData = () => null;

function makeHospitalSign(): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 512; c.height = 128;
  const ctx = c.getContext('2d');
  if (!ctx) return null;
  ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, 512, 128);
  ctx.strokeStyle = '#e03131'; ctx.lineWidth = 10; ctx.strokeRect(6, 6, 500, 116);
  ctx.fillStyle = '#e03131';
  ctx.fillRect(34, 46, 56, 20); ctx.fillRect(52, 28, 20, 56);
  ctx.font = '900 40px "Be Vietnam Pro", Arial, sans-serif';
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.fillText('BỆNH VIỆN CẤP CỨU', 112, 66, 380);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

export const SetBefore: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = ({f}) => {
  const {name, t} = shotAt(f);
  const hospTex = useMemo(() => makeHospitalSign(), []);
  const genWallTex = useMemo(() => makeBrickPlasterTex('#4a5464', '#323a48', true), []);
  const ctrlWallTex = useMemo(() => makeBrickPlasterTex('#3a4864', '#242e44', false), []);

  if (name === 'c3_01_hospital') {
    return (
      <group>
        <SkyWeather3D f={f} weather="rain" z={-22} yBase={11.0} seed={131} />
        <CityBackdropVN z={-14.5} night />
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#3c4250" /></mesh>
        <RoadMarkingsVN zCenter={3.4} curbZ={1.2} />
        <OverheadWiresVN y={4.8} z={-2.2} span={32} />
        {/* Main Hospital Building with Red Cross Sign */}
        <group position={[0, 0, -4.4]}>
          <mesh position={[0, 3.2, 0]} castShadow><boxGeometry args={[9.2, 6.4, 3.6]} /><meshToonMaterial color="#c8d2de" /></mesh>
          <mesh position={[0, 6.5, 0]}><boxGeometry args={[9.5, 0.25, 3.8]} /><meshToonMaterial color="#e03131" /></mesh>
          {hospTex && <mesh position={[0, 4.9, 1.85]}><planeGeometry args={[5.4, 1.25]} /><meshBasicMaterial map={hospTex} /></mesh>}
          {/* Recessed ER canopy + emergency red beacon */}
          <mesh position={[0, 2.5, 2.3]}><boxGeometry args={[4.4, 0.25, 1.6]} /><meshToonMaterial color="#e03131" /></mesh>
          <mesh position={[0, 1.2, 1.82]}><planeGeometry args={[3.4, 2.3]} /><meshBasicMaterial color="#1f2838" /></mesh>
          <pointLight position={[0, 2.2, 2.4]} intensity={1.8} distance={7} color="#ff8787" />
        </group>
        {/* Flanking edge-to-edge buildings */}
        <TubeHouseVN position={[-12.2, 0, -4.6]} width={4.8} height={6.0} wallColor="#9db8b4" trimColor="#4a6e72" shopName="NHÀ THUỐC 24H" night />
        <TubeHouseVN position={[-7.2, 0, -4.6]} width={4.8} height={6.6} wallColor="#c9a87c" trimColor="#8a5836" shopName="PHỞ BÒ GIA TRUYỀN" night />
        <TubeHouseVN position={[7.2, 0, -4.6]} width={4.8} height={6.4} wallColor="#c4c8d4" trimColor="#546078" shopName="TIỆM THUỐC TÂY" night />
        <TubeHouseVN position={[12.2, 0, -4.6]} width={4.8} height={5.8} wallColor="#d6a584" trimColor="#9c4f34" shopName="CÀ PHÊ SỮA ĐÁ" night />
        <PolyModel file="sound-recording-truck-e85459.glb" position={[-4.2, 0, 2.4]} rotation={[0, Math.PI / 2, 0]} height={2.25} />
        <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[4.5, 0, 2.6]} rotation={[0, -Math.PI / 2, 0]} height={1.42} />
        <ElectricPoleVN position={[-5.0, 0, -2.0]} height={5.2} />
        <ElectricPoleVN position={[5.0, 0, -2.0]} height={5.2} />
      </group>
    );
  }

  if (name === 'c3_02_generator') {
    const ceilY = 3.6;
    const fuelPct = Math.max(0.12, 0.65 - t * 0.5);
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[14, 12]} /><meshToonMaterial color="#495057" /></mesh>
        <mesh position={[0, 0.02, 0.3]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[5.2, 3.2]} /><meshToonMaterial color="#343a40" /></mesh>
        <mesh position={[0, ceilY, 2]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[14, 14]} /><meshToonMaterial color="#343a40" /></mesh>
        <mesh position={[0, ceilY / 2, -2.2]}><boxGeometry args={[10, ceilY, 0.2]} /><meshToonMaterial map={genWallTex ?? undefined} color="#ffffff" /></mesh>
        <CeilingLampVN x={0} z={-0.6} ceilingY={ceilY} drop={0.48} powerOn />
        <WallDecorVN clockPos={[-2.2, 2.6, -2.06]} calPos={[2.6, 2.1, -2.06]} />
        {/* Large industrial yellow/red backup diesel generator with dropping fuel bar */}
        <group position={[0, 0, -0.8]}>
          <mesh position={[0, 0.72, 0]} castShadow><boxGeometry args={[2.2, 1.35, 1.05]} /><meshToonMaterial color="#f08c00" /></mesh>
          <mesh position={[0, 0.1, 0]}><boxGeometry args={[2.4, 0.2, 1.2]} /><meshToonMaterial color="#212529" /></mesh>
          <mesh position={[-0.75, 1.55, 0]}><cylinderGeometry args={[0.1, 0.12, 0.55, 10]} /><meshToonMaterial color="#495057" /></mesh>
          {/* Fuel gauge panel on front */}
          <mesh position={[0.45, 0.85, 0.54]}><planeGeometry args={[0.75, 0.45]} /><meshBasicMaterial color="#181b24" /></mesh>
          <mesh position={[0.45 - (1 - fuelPct) * 0.3, 0.85, 0.55]}><planeGeometry args={[0.62 * fuelPct, 0.22]} /><meshBasicMaterial color="#e03131" /></mesh>
        </group>
        <PolyModel file="barrel-8d63c4.glb" position={[-2.6, 0, -1.1]} height={0.95} />
        <PolyModel file="barrel-8d63c4.glb" position={[-3.3, 0, -0.5]} height={0.95} />
        <PolyModel file="wooden-crate-e46521.glb" position={[2.6, 0, -0.9]} height={0.82} />
        <BrandMark3D position={[2.6, 0.41, -0.45]} size={0.3} style="stencil" era="modern" />
        <WaterJugStackVN position={[2.8, 0, 0.8]} />
      </group>
    );
  }

  if (name === 'c3_03_highway') {
    return (
      <group>
        <SkyWeather3D f={f} weather="rain" z={-24} yBase={11.0} seed={133} />
        <CityBackdropVN z={-15.0} night={false} />
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[70, 32]} /><meshToonMaterial color="#444a58" /></mesh>
        <RoadMarkingsVN zCenter={-0.6} curbZ={1.6} length={50} />
        <RoadMarkingsVN zCenter={3.8} curbZ={2.8} length={50} />
        <OverheadWiresVN y={4.8} z={-4.0} span={38} />
        <TubeHouseVN position={[-17.5, 0, -7.2]} width={4.9} height={6.0} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="CÂY XĂNG HẾT DẦU" />
        <TubeHouseVN position={[-12.5, 0, -7.2]} width={4.9} height={6.4} wallColor="#e6cf9e" trimColor="#b8733b" shopName="SỬA XE MÁY" />
        <TubeHouseVN position={[-7.5, 0, -7.2]} width={4.9} height={5.8} wallColor="#d6a584" trimColor="#9c4f34" shopName="PHỞ BÒ GIA TRUYỀN" />
        <TubeHouseVN position={[-2.5, 0, -7.2]} width={4.9} height={6.8} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="TIỆM THUỐC TÂY" />
        <TubeHouseVN position={[2.5, 0, -7.2]} width={4.9} height={6.0} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="CÀ PHÊ SỮA ĐÁ" />
        <TubeHouseVN position={[7.5, 0, -7.2]} width={4.9} height={6.6} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="TẠP HÓA BÌNH AN" />
        <TubeHouseVN position={[12.5, 0, -7.2]} width={4.9} height={6.2} wallColor="#dec896" trimColor="#9a6e3e" shopName="CƠM BÌNH DÂN" />
        <TubeHouseVN position={[17.5, 0, -7.2]} width={4.9} height={6.0} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="TRẠM DỪNG CHÂN" />
        {/* Bumper-to-bumper highway exodus */}
        <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[-3.4, 0, -1.2]} rotation={[0, Math.PI / 2, 0]} height={1.45} />
        <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[1.8, 0, -1.2]} rotation={[0, Math.PI / 2, 0]} height={1.45} />
        <PolyModel file="sound-recording-truck-e85459.glb" position={[6.5, 0, -1.4]} rotation={[0, Math.PI / 2, 0]} height={2.35} />
        <PolyModel file="rental-scooter-031ee2.glb" position={[-0.8, 0, 0.5]} rotation={[0, Math.PI / 2, 0]} height={1.15} />
        <PolyModel file="rental-scooter-031ee2.glb" position={[2.6, 0, 0.55]} rotation={[0, Math.PI / 2, 0]} height={1.15} />
        <PolyModel file="rental-scooter-031ee2.glb" position={[-4.1, 0, 0.6]} rotation={[0, Math.PI / 2, 0]} height={1.15} />
        <VehicleStream3D f={f} count={10} origin={[0, 0, -3.1]} length={34} speed={0.25} />
        <TraDaStallVN position={[3.6, 0, 2.3]} />
        <VendorCartVN position={[-4.5, 0, 2.4]} rotation={[0, 0.35, 0]} />
      </group>
    );
  }

  if (name === 'c3_04_supply_chart') {
    const ceilY = 3.6;
    const dropVal = Math.max(0.2, 0.95 - Math.min(1, t * 2.0) * 0.75);
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[16, 14]} /><meshToonMaterial color="#3c4054" /></mesh>
        <mesh position={[0, 0.02, 0.4]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[6.4, 3.8]} /><meshToonMaterial color="#583c48" /></mesh>
        <mesh position={[0, ceilY, 2]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[16, 14]} /><meshToonMaterial color="#262a3e" /></mesh>
        <mesh position={[0, ceilY / 2, -2.0]}><boxGeometry args={[12, ceilY, 0.2]} /><meshToonMaterial map={ctrlWallTex ?? undefined} color="#ffffff" /></mesh>
        <CeilingLampVN x={-2.3} z={-0.6} ceilingY={ceilY} drop={0.42} powerOn />
        <WindowWithCurtainsVN position={[-2.5, 1.95, -1.86]} width={1.6} height={1.15} nightOutside />
        <WallDecorVN clockPos={[2.2, 2.55, -1.86]} calPos={[3.2, 1.9, -1.86]} />
        <BookshelfVN position={[-3.4, 0, -1.55]} rotation={[0, 0.3, 0]} />
        <PolyModel file="computer-bench-run-lit-87d9cf.glb" position={[2.65, 0, -1.2]} rotation={[0, -0.35, 0]} height={1.35} />
        <PolyModel file="wooden-crate-e46521.glb" position={[-3.0, 0, 0.35]} height={0.78} />
        <PolyModel file="potted-shrub-43bd21.glb" position={[2.45, 0, 0.85]} height={0.9} />
        <CompareScale3D
          position={[0.45, 0, 0]}
          leftLabel="NGÀY 01: 100%"
          rightLabel="NGÀY 07: 20%"
          leftVal={0.95}
          rightVal={dropVal}
          progress={1}
          leftColor="#3f9a8c"
          rightColor="#e03131"
        />
      </group>
    );
  }

  // c3_05_cliff: Rainy blackout street
  return (
    <group>
      <SkyWeather3D f={f} weather="rain" z={-22} yBase={10.5} seed={135} />
      <CityBackdropVN z={-13.5} night />
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#282f42" /></mesh>
      <RoadMarkingsVN zCenter={3.3} curbZ={0.95} />
      {[-1.8, -1.1, -0.4, 0.3, 1.0, 1.7].map((zx) => (
        <mesh key={zx} position={[zx, 0.055, 1.85]} rotation={[-Math.PI / 2, 0, 0]}>
          <planeGeometry args={[0.38, 1.25]} />
          <meshBasicMaterial color="#9aa4b8" />
        </mesh>
      ))}
      <OverheadWiresVN y={4.6} z={-1.8} span={32} />
      <TubeHouseVN position={[-12.0, 0, -4.2]} width={4.8} height={6.0} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="PHỞ BÒ GIA TRUYỀN" night />
      <TubeHouseVN position={[-7.2, 0, -4.2]} width={4.8} height={6.2} wallColor="#e6cf9e" trimColor="#b8733b" shopName="TIỆM THUỐC TÂY" night />
      <TubeHouseVN position={[-2.4, 0, -4.2]} width={4.8} height={6.4} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="TẠP HÓA MINH ANH" night />
      <TubeHouseVN position={[2.4, 0, -4.2]} width={4.8} height={5.8} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="CÀ PHÊ PHỐ CỔ" night />
      <TubeHouseVN position={[7.2, 0, -4.2]} width={4.8} height={6.6} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="CƠM BÌNH DÂN" night />
      <TubeHouseVN position={[12.0, 0, -4.2]} width={4.8} height={6.0} wallColor="#e6cf9e" trimColor="#b8733b" shopName="TIỆM BÁNH MÌ" night />
      <pointLight position={[0, 1.2, 0.8]} intensity={1.5} distance={6.5} color="#ffcf70" />
      <TraDaStallVN position={[-4.2, 0, -0.6]} />
      <VendorCartVN position={[5.0, 0, 1.8]} rotation={[0, -0.4, 0]} />
      <PolyModel file="rental-scooter-031ee2.glb" position={[-3.2, 0, 1.85]} rotation={[0, 0.5, 0]} height={1.12} />
    </group>
  );
};

export const SetAfter: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = () => null;
