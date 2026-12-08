// Rich, densely packed 3D Set for v2_l01_c1 using shared vn_props.tsx + Polyfork catalog:
// Cozy Vietnamese Living Room (ceiling-mounted lamp, AC, fan, tea table, TV, sofa, bookshelf, curtains, clock, calendar),
// Dense Avenue Traffic Jam, 3D Signal Map, 3D Battery Scale, Vietnamese Tube-House Night Quarter, & Bustling Grocery Store.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {shotAt} from '../../engine/core/clock';
import {PolyModel} from '../../engine/kits/PolyModel';
import {VehicleStream3D} from '../../engine/fx/Transforms3D';
import {MapRoute3D, CompareScale3D} from '../../engine/fx/Explainers3D';
import {BrandMark3D} from '../../engine/fx/BrandMark3D';
import {
  CeilingLampVN, WallACUnit, StandingFanVN, CoffeeTableVN, WindowWithCurtainsVN,
  WallDecorVN, PlasticStoolVN, ElectricPoleVN, StripedAwningVN, GroceryShelvesVN,
  TraDaStallVN, WaterJugStackVN, RoadMarkingsVN, OverheadWiresVN, VendorCartVN,
  TubeHouseVN, MovingTrafficVN, makeBrickPlasterTex,
} from '../../engine/kits/vn_props';
import type {StoryHudSpec} from '../../engine/fx/StoryHUD';
import type {TransitionCue} from '../../engine/fx/Transitions';
import {SHOT_REAL as R} from './timeline';
import type {Stage} from './stage';

export const AUDIO = {
  voice: 'v2_l01_c1/voice.wav',
  bed: 'v2_l01_c1/bed.wav',
};

export const HUD: StoryHudSpec = {
  kind: 'survival_clock',
  day: 1,
  startHour: 20,
  hoursSpan: 12,
  label: 'MẤT ĐIỆN',
};

export const TRANSITIONS: TransitionCue[] = [
  {t: Math.max(0, R.b03_avenue - 0.15), dur: 0.3, kind: 'wipe'},
  {t: Math.max(0, R.b04_signal - 0.15), dur: 0.3, kind: 'wipe'},
  {t: Math.max(0, R.b06_night - 0.15), dur: 0.35, kind: 'time_skip'},
  {t: Math.max(0, R.b07_store - 0.15), dur: 0.35, kind: 'time_skip'},
];

function makeStoreSignTex(title: string, sub: string): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 512;
  c.height = 144;
  const ctx = c.getContext('2d')!;
  ctx.fillStyle = '#c83e2b';
  ctx.fillRect(0, 0, 512, 144);
  ctx.strokeStyle = '#ffd43b';
  ctx.lineWidth = 8;
  ctx.strokeRect(8, 8, 496, 128);
  ctx.fillStyle = '#fff9e6';
  ctx.font = '900 48px "Be Vietnam Pro", sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(title, 256, 56);
  ctx.fillStyle = '#ffd43b';
  ctx.font = '700 24px "Be Vietnam Pro", sans-serif';
  ctx.fillText(sub, 256, 106);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

export const useSetData = () => null;

const LivingRoomVN: React.FC<{lightsOn: boolean; f: number}> = ({lightsOn, f}) => {
  const ceilY = 3.7;
  return (
    <group>
      {/* Cozy Vietnamese room proportions: 9.2m wide x 3.7m tall x 8m deep */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[12, 10]} />
        <meshToonMaterial color={lightsOn ? '#e8dcc4' : '#35384a'} />
      </mesh>
      {/* Woven floor rug under coffee table */}
      <mesh position={[0, 0.015, -0.3]} rotation={[-Math.PI / 2, 0, 0]}>
        <planeGeometry args={[3.4, 2.2]} />
        <meshToonMaterial color={lightsOn ? '#b8563c' : '#322638'} />
      </mesh>
      {/* Real ceiling at y=3.7m extending past camera so no cut edge ever shows */}
      <mesh position={[0, ceilY, 3.5]} rotation={[Math.PI / 2, 0, 0]}>
        <planeGeometry args={[12, 16]} />
        <meshToonMaterial color={lightsOn ? '#f6f0e4' : '#232738'} />
      </mesh>
      {/* Back, left & right walls + wooden baseboards */}
      <mesh position={[0, ceilY / 2, -2.5]} receiveShadow>
        <boxGeometry args={[9.6, ceilY, 0.2]} />
        <meshToonMaterial color={lightsOn ? '#f4ebd4' : '#2a2e42'} />
      </mesh>
      <mesh position={[0, 0.09, -2.38]}>
        <boxGeometry args={[9.4, 0.18, 0.05]} />
        <meshToonMaterial color="#7a4e2e" />
      </mesh>
      <mesh position={[-4.6, ceilY / 2, 3.5]} receiveShadow>
        <boxGeometry args={[0.2, ceilY, 16]} />
        <meshToonMaterial color={lightsOn ? '#eadfc6' : '#24283a'} />
      </mesh>
      <mesh position={[4.6, ceilY / 2, 3.5]} receiveShadow>
        <boxGeometry args={[0.2, ceilY, 16]} />
        <meshToonMaterial color={lightsOn ? '#eadfc6' : '#24283a'} />
      </mesh>

      {/* Ceiling lamp firmly mounted into ceilingY=3.7 */}
      <CeilingLampVN x={0} z={-0.3} ceilingY={ceilY} drop={0.68} powerOn={lightsOn} />
      {/* Wall AC unit with status LED */}
      <WallACUnit position={[0, 3.12, -2.28]} powerOn={lightsOn} />
      {/* Window with wooden frame & curtains */}
      <WindowWithCurtainsVN position={[2.35, 1.95, -2.38]} width={1.75} height={1.25} nightOutside />
      {/* Wall clock + Vietnamese red-gold Tết calendar */}
      <WallDecorVN clockPos={[-1.45, 2.55, -2.38]} calPos={[-3.35, 1.85, -2.38]} />
      {/* Framed landscape painting */}
      <mesh position={[-2.25, 1.95, -2.38]}>
        <boxGeometry args={[1.15, 0.78, 0.05]} />
        <meshToonMaterial color="#6b4224" />
      </mesh>
      <mesh position={[-2.25, 1.95, -2.34]}>
        <planeGeometry args={[1.0, 0.64]} />
        <meshBasicMaterial color={lightsOn ? '#4f94c4' : '#1e2c40'} />
      </mesh>

      {/* Wooden TV cabinet + Flat-Screen TV + Speakers + Wi-Fi Router */}
      <mesh position={[0, 0.34, -1.92]} castShadow>
        <boxGeometry args={[2.4, 0.68, 0.62]} />
        <meshToonMaterial color="#7a4e2e" />
      </mesh>
      <PolyModel file="flat-screen-television-97b1f3.glb" position={[0, 0.68, -1.92]} height={0.92} />
      <mesh position={[0, 1.15, -1.78]}>
        <planeGeometry args={[1.24, 0.66]} />
        <meshBasicMaterial color={lightsOn ? '#64d2ff' : '#111420'} />
      </mesh>
      {/* Pair of black bookshelf speakers flanking TV */}
      {[-0.95, 0.95].map((sx) => (
        <mesh key={sx} position={[sx, 0.88, -1.88]} castShadow>
          <boxGeometry args={[0.24, 0.4, 0.24]} />
          <meshToonMaterial color="#2a2830" />
        </mesh>
      ))}
      {/* Wi-Fi router with blinking green LED (turns off on blackout) */}
      <mesh position={[0.62, 0.73, -1.72]}>
        <boxGeometry args={[0.24, 0.06, 0.16]} />
        <meshToonMaterial color="#2c303a" />
      </mesh>
      <mesh position={[0.68, 0.75, -1.63]}>
        <sphereGeometry args={[0.018, 8, 8]} />
        <meshBasicMaterial color={lightsOn ? '#51cf66' : '#1a1c24'} />
      </mesh>

      {/* Dense cozy furniture: Sofa, Coffee table with tea set, Standing fan, Bookshelf, Floor lamp, Plants */}
      <PolyModel file="sofa-9c0e7e.glb" position={[-3.05, 0, -0.55]} rotation={[0, Math.PI / 2.15, 0]} height={0.96} />
      <PolyModel file="floor-lamp-f0ba3f.glb" position={[-3.75, 0, -1.82]} height={1.72} />
      <PolyModel file="bookshelf-5e881a.glb" position={[3.65, 0, -1.75]} rotation={[0, -0.35, 0]} height={1.95} />
      <PolyModel file="potted-shrub-43bd21.glb" position={[-1.72, 0, -1.85]} height={0.88} />
      <PolyModel file="potted-shrub-43bd21.glb" position={[2.65, 0, -1.85]} height={0.82} />
      <StandingFanVN position={[1.95, 0, -1.35]} rotation={[0, -0.4, 0]} f={f} powerOn={lightsOn} />
      <CoffeeTableVN position={[0, 0, -0.35]} />
      <PlasticStoolVN position={[2.85, 0, 0.45]} color="#d03e2f" />
      <PlasticStoolVN position={[-2.45, 0, 0.85]} color="#2f6f9a" />
    </group>
  );
};

const AvenueJamVN: React.FC<{f: number}> = ({f}) => (
  <group>
    <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
      <planeGeometry args={[70, 28]} />
      <meshToonMaterial color="#3c404d" />
    </mesh>
    {/* Wide sidewalks */}
    <mesh position={[0, 0.08, 3.2]} receiveShadow>
      <boxGeometry args={[64, 0.16, 3.2]} />
      <meshToonMaterial color="#8d887e" />
    </mesh>
    <mesh position={[0, 0.08, -4.6]} receiveShadow>
      <boxGeometry args={[64, 0.16, 3.4]} />
      <meshToonMaterial color="#8d887e" />
    </mesh>
    {/* White lane dashes */}
    {[-14, -10, -6, -2, 2, 6, 10, 14].map((x) => (
      <mesh key={x} position={[x, 0.02, -0.7]} rotation={[-Math.PI / 2, 0, 0]}>
        <planeGeometry args={[2.1, 0.18]} />
        <meshBasicMaterial color="#d8d4c8" />
      </mesh>
    ))}
    {/* Dead traffic light + electric poles + trees lining the avenue */}
    <PolyModel file="traffic-light-b217a2.glb" position={[2.2, 0.16, -2.8]} rotation={[0, -0.4, 0]} height={4.2} />
    <ElectricPoleVN position={[-5.2, 0.16, -3.5]} height={5.2} />
    <ElectricPoleVN position={[6.4, 0.16, -3.5]} height={5.2} />
    <PolyModel file="oak-tree-50ee7c.glb" position={[-7.6, 0.16, -3.8]} height={4.3} />
    <PolyModel file="oak-tree-50ee7c.glb" position={[4.5, 0.16, -3.8]} height={4.1} />
    <PolyModel file="wooden-crate-e46521.glb" position={[-4.4, 0.16, 2.5]} height={0.75} />
    <PlasticStoolVN position={[3.8, 0.16, 2.6]} color="#d03e2f" />
    <PlasticStoolVN position={[4.3, 0.16, 2.5]} color="#2f6f9a" />
    {/* Dense foreground Polyfork cars, truck & scooters stuck in traffic */}
    <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[-3.3, 0, -1.5]} rotation={[0, Math.PI / 2, 0]} height={1.45} />
    <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[1.7, 0, -1.5]} rotation={[0, Math.PI / 2, 0]} height={1.45} />
    <PolyModel file="sound-recording-truck-e85459.glb" position={[6.2, 0, -1.6]} rotation={[0, Math.PI / 2, 0]} height={2.35} />
    <PolyModel file="rental-scooter-031ee2.glb" position={[-0.6, 0, 0.45]} rotation={[0, Math.PI / 2, 0]} height={1.15} />
    <PolyModel file="rental-scooter-031ee2.glb" position={[2.5, 0, 0.5]} rotation={[0, Math.PI / 2, 0]} height={1.15} />
    <PolyModel file="rental-scooter-031ee2.glb" position={[-3.3, 0, 0.55]} rotation={[0, Math.PI / 2, 0]} height={1.15} />
    <PolyModel file="rental-scooter-031ee2.glb" position={[-5.6, 0, 0.45]} rotation={[0, Math.PI / 2, 0]} height={1.15} />
    {/* Far-lane creeping vehicle stream */}
    <VehicleStream3D f={f} count={10} origin={[0, 0, -3.2]} length={32} speed={0.38} />
    {/* Background darkened Vietnamese shophouses with brick/plaster textures, balconies & signs */}
    <TubeHouseVN position={[-9.5, 0, -7.4]} width={4.4} height={6.2} wallColor="#c9a87c" trimColor="#8a5836" shopName="PHỞ BÒ GIA TRUYỀN" night />
    <TubeHouseVN position={[-4.8, 0, -7.4]} width={4.4} height={7.4} wallColor="#9db8b4" trimColor="#4a6e72" shopName="TIỆM THUỐC TÂY" night />
    <TubeHouseVN position={[0.0, 0, -7.4]} width={4.6} height={6.0} wallColor="#d6a584" trimColor="#9c4f34" shopName="CÀ PHÊ SỮA ĐÁ" night />
    <TubeHouseVN position={[4.8, 0, -7.4]} width={4.4} height={7.2} wallColor="#c4c8d4" trimColor="#546078" shopName="SỬA XE MÁY" night />
    <TubeHouseVN position={[9.5, 0, -7.4]} width={4.4} height={6.4} wallColor="#dec896" trimColor="#9a6e3e" shopName="CƠM BÌNH DÂN" night />
    <PolyModel file="street-lamp-29f365.glb" position={[-2.4, 0.16, -3.5]} height={4.4} />
    <PolyModel file="street-lamp-29f365.glb" position={[7.4, 0.16, -3.5]} height={4.4} />
    <PolyModel file="park-bench-3059dc.glb" position={[5.6, 0.16, 2.5]} height={0.85} />
    <PolyModel file="metal-trash-can-f57043.glb" position={[-5.4, 0.16, 2.5]} height={0.8} />
  </group>
);

const NightQuarterVN: React.FC<{f: number}> = ({f}) => {
  const flicker = 0.65 + 0.35 * Math.sin(f * 0.35);
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[60, 40]} />
        <meshToonMaterial color="#2a2e3d" />
      </mesh>
      {/* Row of Vietnamese tube houses with balconies, awnings & flickering flashlight windows */}
      {[-6.5, -3.2, 0.1, 3.4, 6.7].map((x, i) => (
        <group key={x} position={[x, 0, -3.4]}>
          <mesh position={[0, 2.4 + (i % 2) * 0.6, 0]}>
            <boxGeometry args={[3.0, 4.8 + (i % 2) * 1.2, 2.6]} />
            <meshToonMaterial color={i % 2 === 0 ? '#32384c' : '#2a3042'} />
          </mesh>
          {/* Balcony ledge + awning */}
          <mesh position={[0, 2.15, 1.55]}>
            <boxGeometry args={[2.8, 0.14, 0.55]} />
            <meshToonMaterial color="#464d64" />
          </mesh>
          <StripedAwningVN position={[0, 1.9, 1.65]} width={2.8} colorA="#503a48" colorB="#343b50" />
          {/* Dim flickering flashlight window */}
          <mesh position={[0, 2.85, 1.32]}>
            <planeGeometry args={[0.95, 0.72]} />
            <meshBasicMaterial color={i % 2 === 0 ? '#ffe184' : '#3a4258'} transparent opacity={i % 2 === 0 ? flicker : 0.6} />
          </mesh>
        </group>
      ))}
      <ElectricPoleVN position={[4.9, 0, -1.8]} height={5.0} />
      <PolyModel file="oak-tree-50ee7c.glb" position={[-5.4, 0, -1.2]} height={4.6} />
      <PolyModel file="wall-lantern-abf2b1.glb" position={[0.1, 2.1, -2.0]} height={0.5} />
      <PolyModel file="rental-scooter-031ee2.glb" position={[-3.4, 0, -1.6]} rotation={[0, 0.6, 0]} height={1.12} />
      <PolyModel file="wooden-crate-e46521.glb" position={[3.6, 0, -1.5]} height={0.78} />
      <PlasticStoolVN position={[-1.9, 0, -1.2]} color="#d03e2f" />
      <PlasticStoolVN position={[-1.4, 0, -1.3]} color="#2f6f9a" />
      <PlasticStoolVN position={[2.2, 0, -1.1]} color="#d03e2f" />
    </group>
  );
};

const StoreFrontVN: React.FC<{f: number}> = ({f}) => {
  const signTex = useMemo(() => makeStoreSignTex('TẠP HÓA MINH ANH', 'THỰC PHẨM · NƯỚC SẠCH · GIA DỤNG'), []);
  const facadeTex = useMemo(() => makeBrickPlasterTex('#f2e4c8', '#d49a64', true), []);
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[60, 40]} />
        <meshToonMaterial color="#d8ceb8" />
      </mesh>
      {/* Storefront building with REAL recessed open interior + textured brick/plaster facade */}
      <mesh position={[0, 1.5, -4.6]} receiveShadow><boxGeometry args={[6.4, 3.0, 0.2]} /><meshToonMaterial color="#e8dec6" /></mesh>
      <mesh position={[0, 0.03, -3.1]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[6.2, 3.2]} /><meshToonMaterial color="#c8bea8" /></mesh>
      <mesh position={[0, 2.75, -3.1]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[6.2, 3.2]} /><meshToonMaterial color="#dfd4bc" /></mesh>
      {/* Front facade split around a real 3.6m x 2.5m open doorway */}
      <mesh position={[-3.3, 1.25, -1.72]} castShadow><boxGeometry args={[2.9, 2.5, 0.24]} /><meshToonMaterial map={facadeTex ?? undefined} color="#ffffff" /></mesh>
      <mesh position={[3.3, 1.25, -1.72]} castShadow><boxGeometry args={[2.9, 2.5, 0.24]} /><meshToonMaterial map={facadeTex ?? undefined} color="#ffffff" /></mesh>
      <mesh position={[0, 3.65, -3.15]} castShadow><boxGeometry args={[9.5, 2.3, 3.1]} /><meshToonMaterial map={facadeTex ?? undefined} color="#ffffff" /></mesh>
      {/* Roof parapet trim */}
      <mesh position={[0, 4.88, -3.15]}><boxGeometry args={[9.7, 0.22, 3.25]} /><meshToonMaterial color="#c86b3c" /></mesh>
      {/* Left & right side walls of the building */}
      <mesh position={[-4.65, 2.4, -3.2]}><boxGeometry args={[0.2, 4.8, 3.2]} /><meshToonMaterial map={facadeTex ?? undefined} color="#ffffff" /></mesh>
      <mesh position={[4.65, 2.4, -3.2]}><boxGeometry args={[0.2, 4.8, 3.2]} /><meshToonMaterial map={facadeTex ?? undefined} color="#ffffff" /></mesh>
      {/* Rolled-up aluminum shutter box & door frame */}
      <mesh position={[0, 2.46, -1.62]}><boxGeometry args={[3.72, 0.22, 0.26]} /><meshToonMaterial color="#8c94a0" /></mesh>
      {[-1.84, 1.84].map((dx) => (
        <mesh key={dx} position={[dx, 1.25, -1.6]}><boxGeometry args={[0.09, 2.5, 0.26]} /><meshToonMaterial color="#5c6470" /></mesh>
      ))}
      {/* REAL INTERIOR inside the open doorway: back shelves, side beverage fridge, wooden cashier counter & ceiling light */}
      <GroceryShelvesVN position={[0, 0, -4.25]} />
      <GroceryShelvesVN position={[-2.15, 0, -3.2]} />
      <group position={[1.55, 0, -3.7]}>
        <mesh position={[0, 1.0, 0]}><boxGeometry args={[0.85, 2.0, 0.65]} /><meshToonMaterial color="#d03e2f" /></mesh>
        <mesh position={[0, 1.08, 0.34]}><planeGeometry args={[0.7, 1.45]} /><meshBasicMaterial color="#a5d8ff" /></mesh>
      </group>
      <mesh position={[-0.75, 0.48, -2.55]} castShadow><boxGeometry args={[1.65, 0.96, 0.58]} /><meshToonMaterial color="#8c5830" /></mesh>
      <mesh position={[-0.95, 1.08, -2.55]}><boxGeometry args={[0.38, 0.26, 0.3]} /><meshToonMaterial color="#2c303a" /></mesh>
      <CeilingLampVN x={0} z={-2.8} ceilingY={2.75} drop={0.42} powerOn={false} />
      {/* Striped Vietnamese shop awning */}
      <StripedAwningVN position={[0, 2.68, -1.1]} width={6.4} colorA="#d03e2f" colorB="#fff8ea" />
      {/* Realistic Vietnamese grocery store sign */}
      {signTex && (
        <mesh position={[0, 3.65, -1.55]}>
          <planeGeometry args={[5.8, 1.38]} />
          <meshBasicMaterial map={signTex} />
        </mesh>
      )}
      {/* Rich textured multi-story neighboring Vietnamese Tube Houses (ZERO plain 1-color boxes!) */}
      <TubeHouseVN position={[-7.2, 0, -3.2]} width={4.8} height={5.8} wallColor="#e6cf9e" trimColor="#b8733b" awningColor="#2f6f73" shopName="PHỞ BÒ GIA TRUYỀN" signBg="#1f5e4b" signFg="#ffd43b" />
      <TubeHouseVN position={[7.2, 0, -3.2]} width={4.8} height={5.5} wallColor="#c2d6dc" trimColor="#4a6e7a" awningColor="#e88a38" shopName="TIỆM THUỐC TÂY" signBg="#1e4e79" signFg="#ffffff" />
      {/* Rich Vietnamese street: asphalt road + yellow/black curb + white dashes + storm drain + trash bin */}
      <mesh position={[0, 0.04, 3.3]} rotation={[-Math.PI / 2, 0, 0]}>
        <planeGeometry args={[55, 5.2]} />
        <meshToonMaterial color="#585c66" />
      </mesh>
      <RoadMarkingsVN zCenter={3.3} curbZ={0.95} />
      <OverheadWiresVN y={4.55} z={-1.4} span={24} />
      {/* REAL animated moving Polyfork motorbikes, cars & truck driving along the road! */}
      <MovingTrafficVN f={f} zNear={2.15} zFar={3.85} span={28} />
      {/* Dense Vietnamese sidewalk life: trà đá stall, vendor cart, vending machine, bicycle, bench, streetlamp, water jugs */}
      <TraDaStallVN position={[-5.1, 0, 0.1]} />
      <VendorCartVN position={[5.9, 0, 1.75]} rotation={[0, -0.35, 0]} />
      <WaterJugStackVN position={[-2.2, 0, -1.2]} />
      <PolyModel file="soda-vending-machine-4a5347.glb" position={[3.9, 0, -1.25]} height={1.95} />
      <PolyModel file="city-bicycle-5b67d1.glb" position={[-4.5, 0, -0.65]} rotation={[0, 0.55, 0]} height={1.08} />
      <PolyModel file="park-bench-3059dc.glb" position={[6.5, 0, -0.8]} rotation={[0, -0.15, 0]} height={0.85} />
      <PolyModel file="street-lamp-29f365.glb" position={[-5.7, 0, 0.55]} height={4.2} />
      <PolyModel file="metal-trash-can-f57043.glb" position={[4.85, 0, 0.5]} height={0.82} />
      <PolyModel file="wooden-crate-e46521.glb" position={[-3.3, 0, -1.15]} height={0.9} />
      <BrandMark3D position={[-3.3, 0.45, -0.66]} size={0.32} style="stencil" era="modern" />
      <PolyModel file="barrel-8d63c4.glb" position={[-4.2, 0, -1.2]} height={0.92} />
      <PolyModel file="rental-scooter-031ee2.glb" position={[4.6, 0, -0.55]} rotation={[0, -0.8, 0]} height={1.12} />
      <PlasticStoolVN position={[2.8, 0, -1.2]} color="#d03e2f" />
      <PlasticStoolVN position={[3.25, 0, -1.15]} color="#2f6f9a" />
      <ElectricPoleVN position={[5.6, 0, -1.4]} height={5.2} />
      <ElectricPoleVN position={[-6.8, 0, -1.4]} height={5.2} />
      <PolyModel file="potted-shrub-43bd21.glb" position={[2.35, 0, -1.35]} height={0.9} />
      <PolyModel file="oak-tree-50ee7c.glb" position={[-8.8, 0, -1.25]} height={4.4} />
      <PolyModel file="oak-tree-50ee7c.glb" position={[8.6, 0, -1.25]} height={4.2} />
    </group>
  );
};

export const SetBefore: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = ({f}) => {
  const {name, t} = shotAt(f);

  if (name === 'b01_blackout') return <LivingRoomVN lightsOn={t < 0.22} f={f} />;
  if (name === 'b02_room') return <LivingRoomVN lightsOn={false} f={f} />;
  if (name === 'b03_avenue') return <AvenueJamVN f={f} />;

  if (name === 'b04_signal') {
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
          <planeGeometry args={[40, 40]} />
          <meshToonMaterial color="#252f42" />
        </mesh>
        <PolyModel file="computer-bench-run-lit-87d9cf.glb" position={[-3.4, 0, -1.5]} rotation={[0, 0.4, 0]} height={1.35} />
        <PolyModel file="office-desk-021eb3.glb" position={[3.4, 0, -1.4]} rotation={[0, -0.35, 0]} height={0.8} />
        <PolyModel file="office-chair-7c9874.glb" position={[3.4, 0, -0.6]} rotation={[0, -0.6, 0]} height={0.95} />
        <MapRoute3D position={[0.55, 1.5, 0]} progress={Math.min(1, t * 1.2)} routeColor="#ff4d4f" title="TRẠM SÓNG QUÁ TẢI" />
      </group>
    );
  }

  if (name === 'b05_battery') {
    const dropVal = Math.max(0.08, 0.95 - Math.min(1, t * 2.4) * 0.87);
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
          <planeGeometry args={[40, 40]} />
          <meshToonMaterial color="#262838" />
        </mesh>
        <PolyModel file="wooden-crate-e46521.glb" position={[-3.2, 0, -1.4]} height={0.85} />
        <PolyModel file="potted-shrub-43bd21.glb" position={[3.1, 0, -1.3]} height={0.9} />
        <CompareScale3D
          position={[0.45, 0, 0]}
          leftLabel="PIN 100%"
          rightLabel="CÒN 8%"
          leftVal={0.95}
          rightVal={dropVal}
          progress={1}
          leftColor="#3f9a8c"
          rightColor="#e03131"
        />
      </group>
    );
  }

  if (name === 'b06_night') return <NightQuarterVN f={f} />;
  return <StoreFrontVN f={f} />;
};

export const SetAfter: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = () => null;
