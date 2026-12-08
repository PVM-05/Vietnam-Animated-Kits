// Rich 3D Set for v2_l01_c5 (Chapter 5: Khởi Động Đen Từ Thủy Điện Hòa Bình & Ngày Trở Lại Ánh Sáng)
import React, {useMemo} from 'react';
import {shotAt} from '../../engine/core/clock';
import {PolyModel} from '../../engine/kits/PolyModel';
import {MapRoute3D} from '../../engine/fx/Explainers3D';
import {BrandMark3D} from '../../engine/fx/BrandMark3D';
import {SkyWeather3D} from '../../engine/fx/SkyWeather3D';
import {
  TubeHouseVN, CityBackdropVN, RoadMarkingsVN, ElectricPoleVN, OverheadWiresVN,
  TraDaStallVN, VendorCartVN, CeilingLampVN, WindowWithCurtainsVN, WallDecorVN,
  WallACUnit, StandingFanVN, CoffeeTableVN, BookshelfVN, LandscapeArtVN,
  WaterJugStackVN, PlasticStoolVN, MovingTrafficVN, makeBrickPlasterTex,
} from '../../engine/kits/vn_props';
import type {StoryHudSpec} from '../../engine/fx/StoryHUD';
import type {TransitionCue} from '../../engine/fx/Transitions';
import {SHOT_REAL as R} from './timeline';
import type {Stage} from './stage';

export const AUDIO = {voice: 'v2_l01_c5/voice.wav', bed: 'v2_l01_c5/bed.wav'};

export const HUD: StoryHudSpec = {
  kind: 'survival_clock',
  day: 29,
  startHour: 6,
  keys: [
    [R.c5_01_hydro, 6.0],
    [R.c5_02_grid, 18.0],
    [R.c5_03_lights_on, 31.0],
    [R.c5_04_livingroom, 32.0],
    [R.c5_05_outro, 33.0],
  ],
  label: 'KHÔI PHỤC',
};

export const TRANSITIONS: TransitionCue[] = [
  {t: Math.max(0, R.c5_02_grid - 0.12), dur: 0.3, kind: 'wipe'},
  {t: Math.max(0, R.c5_03_lights_on - 0.12), dur: 0.35, kind: 'time_skip'},
  {t: Math.max(0, R.c5_04_livingroom - 0.12), dur: 0.3, kind: 'wipe'},
  {t: Math.max(0, R.c5_05_outro - 0.12), dur: 0.3, kind: 'wipe'},
];

export const useSetData = () => null;

export const SetBefore: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = ({f}) => {
  const {name, t} = shotAt(f);
  const ctrlWallTex = useMemo(() => makeBrickPlasterTex('#3a4864', '#242e44', false), []);

  if (name === 'c5_01_hydro') {
    const foam = Math.sin(f * 0.4) * 0.12;
    return (
      <group>
        <SkyWeather3D f={f} weather="golden" z={-26} yBase={12.0} seed={151} />
        {/* River water basin + foreground concrete observation deck */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[80, 50]} /><meshToonMaterial color="#2b6cb0" /></mesh>
        <mesh position={[0, 0.08, 2.2]} receiveShadow><boxGeometry args={[28, 0.16, 4.4]} /><meshToonMaterial color="#adb5bd" /></mesh>
        {/* Safety railing along dam observation deck */}
        <mesh position={[0, 0.95, 0.2]}><boxGeometry args={[26, 0.06, 0.06]} /><meshToonMaterial color="#ffd43b" /></mesh>
        {[-6, -3, 0, 3, 6].map((rx) => (
          <mesh key={rx} position={[rx, 0.5, 0.2]}><boxGeometry args={[0.06, 0.9, 0.06]} /><meshToonMaterial color="#495057" /></mesh>
        ))}
        {/* Flanking green Vietnamese limestone mountains */}
        {[-16, -10.5, 11, 17].map((mx, i) => (
          <mesh key={mx} position={[mx, 4.5 + (i % 2) * 2.0, -10.5]}>
            <coneGeometry args={[6.5, 10 + (i % 2) * 4, 6]} />
            <meshToonMaterial color={i % 2 === 0 ? '#2f6f4e' : '#3d825e'} />
          </mesh>
        ))}
        {/* Massive Concrete Hydroelectric Dam (Hoa Binh style) with 4 animated white spillways */}
        <group position={[0, 0, -6.5]}>
          <mesh position={[0, 3.2, 0]} castShadow><boxGeometry args={[17, 6.4, 2.8]} /><meshToonMaterial color="#ced4da" /></mesh>
          <mesh position={[0, 6.5, 0]}><boxGeometry args={[17.4, 0.35, 3.2]} /><meshToonMaterial color="#495057" /></mesh>
          {[-4.5, -1.5, 1.5, 4.5].map((sx, si) => (
            <group key={si} position={[sx, 2.8, 1.48]}>
              <mesh><planeGeometry args={[1.6, 5.2]} /><meshBasicMaterial color="#a5d8ff" /></mesh>
              <mesh position={[0, -2.55, 0.35 + foam]}><boxGeometry args={[2.0, 0.55, 1.0]} /><meshBasicMaterial color="#e7f5ff" /></mesh>
            </group>
          ))}
          {/* High-voltage transmission towers on top of dam */}
          {[-5.5, 5.5].map((tx) => (
            <mesh key={tx} position={[tx, 8.2, 0]}><coneGeometry args={[0.55, 3.2, 4]} /><meshToonMaterial color="#e03131" /></mesh>
          ))}
        </group>
        <PolyModel file="oak-tree-50ee7c.glb" position={[-7.5, 0.16, 1.6]} height={4.0} />
        <PolyModel file="oak-tree-50ee7c.glb" position={[7.5, 0.16, 1.6]} height={3.8} />
        <PolyModel file="wooden-crate-e46521.glb" position={[3.2, 0.16, 1.8]} height={0.78} />
        <BrandMark3D position={[3.2, 0.55, 2.2]} size={0.28} style="stencil" era="modern" />
      </group>
    );
  }

  if (name === 'c5_02_grid') {
    const ceilY = 3.6;
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[16, 14]} /><meshToonMaterial color="#3c4456" /></mesh>
        <mesh position={[0, 0.02, 0.4]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[6.4, 3.8]} /><meshToonMaterial color="#2f524a" /></mesh>
        <mesh position={[0, ceilY, 2]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[16, 14]} /><meshToonMaterial color="#262e42" /></mesh>
        <mesh position={[0, ceilY / 2, -2.0]}><boxGeometry args={[12, ceilY, 0.2]} /><meshToonMaterial map={ctrlWallTex ?? undefined} color="#ffffff" /></mesh>
        <CeilingLampVN x={-2.3} z={-0.6} ceilingY={ceilY} drop={0.42} powerOn />
        <WallACUnit position={[-2.2, 3.05, -1.86]} powerOn />
        <WindowWithCurtainsVN position={[2.6, 1.95, -1.86]} width={1.6} height={1.15} nightOutside />
        <WallDecorVN clockPos={[-1.85, 2.55, -1.86]} calPos={[-3.0, 1.9, -1.86]} />
        <PolyModel file="computer-bench-run-lit-87d9cf.glb" position={[-2.5, 0, -1.25]} rotation={[0, 0.35, 0]} height={1.35} />
        <BookshelfVN position={[3.85, 0, -1.55]} rotation={[0, -0.4, 0]} />
        <PolyModel file="wooden-crate-e46521.glb" position={[-3.0, 0, 0.35]} height={0.76} />
        <PolyModel file="potted-shrub-43bd21.glb" position={[2.5, 0, 0.85]} height={0.9} />
        <MapRoute3D position={[0.5, 1.5, 0]} progress={Math.min(1, t * 1.3)} routeColor="#51cf66" title="KHỞI ĐỘNG ĐEN · NỐI LƯỚI" />
      </group>
    );
  }

  if (name === 'c5_03_lights_on') {
    return (
      <group>
        <SkyWeather3D f={f} weather="golden" z={-22} yBase={10.5} seed={153} />
        <CityBackdropVN z={-14.0} night={false} />
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#d4cab4" /></mesh>
        <mesh position={[0, 0.04, 3.3]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[60, 5.2]} /><meshToonMaterial color="#585c66" /></mesh>
        <RoadMarkingsVN zCenter={3.3} curbZ={0.95} />
        <OverheadWiresVN y={4.6} z={-1.8} span={32} />
        <TubeHouseVN position={[-14.4, 0, -4.4]} width={4.8} height={6.0} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="PHỞ BÒ GIA TRUYỀN" />
        <TubeHouseVN position={[-9.6, 0, -4.4]} width={4.8} height={6.4} wallColor="#e6cf9e" trimColor="#b8733b" shopName="TIỆM THUỐC TÂY" />
        <TubeHouseVN position={[-4.8, 0, -4.4]} width={4.8} height={6.2} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="CÀ PHÊ SỮA ĐÁ" />
        <TubeHouseVN position={[0.0, 0, -4.4]} width={4.8} height={6.8} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="TẠP HÓA MINH ANH" />
        <TubeHouseVN position={[4.8, 0, -4.4]} width={4.8} height={5.8} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="HIỆU SÁCH NHÂN DÂN" />
        <TubeHouseVN position={[9.6, 0, -4.4]} width={4.8} height={6.4} wallColor="#e6cf9e" trimColor="#b8733b" shopName="CƠM BÌNH DÂN" />
        <TubeHouseVN position={[14.4, 0, -4.4]} width={4.8} height={6.0} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="TIỆM BÁNH MÌ" />
        <TraDaStallVN position={[-4.6, 0, -0.5]} />
        <VendorCartVN position={[5.4, 0, 1.7]} rotation={[0, -0.4, 0]} />
        <ElectricPoleVN position={[-2.4, 0, -1.6]} height={5.2} />
        <ElectricPoleVN position={[2.4, 0, -1.6]} height={5.2} />
        <MovingTrafficVN f={f} zNear={2.25} zFar={3.85} span={28} />
      </group>
    );
  }

  if (name === 'c5_04_livingroom') {
    const ceilY = 3.7;
    return (
      <group>
        {/* Full-circle callback to Chapter 1 Living Room — ALL LIGHTS, TV, FAN, AC & WI-FI BACK ON! */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[12, 12]} /><meshToonMaterial color="#d9c6a3" /></mesh>
        <mesh position={[0, 0.02, -0.35]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[4.4, 2.8]} /><meshToonMaterial color="#b8563c" /></mesh>
        <mesh position={[0, ceilY, 3.5]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[12, 16]} /><meshToonMaterial color="#f6f0e4" /></mesh>
        <mesh position={[0, ceilY / 2, -2.5]}><boxGeometry args={[9.6, ceilY, 0.2]} /><meshToonMaterial color="#f4ebd4" /></mesh>
        <mesh position={[-4.6, ceilY / 2, 3.5]}><boxGeometry args={[0.2, ceilY, 16]} /><meshToonMaterial color="#eadfc6" /></mesh>
        <mesh position={[4.6, ceilY / 2, 3.5]}><boxGeometry args={[0.2, ceilY, 16]} /><meshToonMaterial color="#eadfc6" /></mesh>
        <CeilingLampVN x={0} z={-0.3} ceilingY={ceilY} drop={0.68} powerOn />
        <WallACUnit position={[0, 3.12, -2.28]} powerOn />
        <WindowWithCurtainsVN position={[2.35, 1.95, -2.38]} width={1.75} height={1.25} nightOutside={false} />
        <WallDecorVN clockPos={[-1.45, 2.55, -2.38]} calPos={[-3.35, 1.85, -2.38]} />
        <LandscapeArtVN position={[-2.25, 1.95, -2.38]} night={false} />
        <mesh position={[0, 0.34, -1.92]} castShadow><boxGeometry args={[2.4, 0.68, 0.62]} /><meshToonMaterial color="#7a4e2e" /></mesh>
        <PolyModel file="flat-screen-television-97b1f3.glb" position={[0, 0.68, -1.92]} height={0.92} />
        <mesh position={[0, 1.15, -1.78]}><planeGeometry args={[1.24, 0.66]} /><meshBasicMaterial color="#64d2ff" /></mesh>
        <mesh position={[0.62, 0.73, -1.72]}><boxGeometry args={[0.24, 0.06, 0.16]} /><meshToonMaterial color="#2c303a" /></mesh>
        <mesh position={[0.68, 0.75, -1.63]}><sphereGeometry args={[0.022, 8, 8]} /><meshBasicMaterial color="#51cf66" /></mesh>
        <PolyModel file="sofa-9c0e7e.glb" position={[-3.05, 0, -0.55]} rotation={[0, Math.PI / 2.15, 0]} height={0.96} />
        <BookshelfVN position={[3.55, 0, -1.75]} rotation={[0, -0.35, 0]} />
        <StandingFanVN position={[2.45, 0, -1.35]} rotation={[0, -0.4, 0]} f={f} powerOn />
        <CoffeeTableVN position={[0, 0, -0.35]} />
        <PlasticStoolVN position={[2.85, 0, 0.45]} color="#d03e2f" />
      </group>
    );
  }

  // c5_05_outro: Bright sunny morning street
  return (
    <group>
      <SkyWeather3D f={f} weather="sunny" z={-22} yBase={10.5} seed={155} />
      <CityBackdropVN z={-13.5} night={false} />
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#d4cab4" /></mesh>
      <mesh position={[0, 0.04, 3.3]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[60, 5.2]} /><meshToonMaterial color="#585c66" /></mesh>
      <RoadMarkingsVN zCenter={3.3} curbZ={0.95} />
      {[-1.8, -1.1, -0.4, 0.3, 1.0, 1.7].map((zx) => (
        <mesh key={zx} position={[zx, 0.055, 1.85]} rotation={[-Math.PI / 2, 0, 0]}>
          <planeGeometry args={[0.38, 1.25]} />
          <meshBasicMaterial color="#ebe7dc" />
        </mesh>
      ))}
      <OverheadWiresVN y={4.6} z={-1.8} span={32} />
      <TubeHouseVN position={[-12.0, 0, -4.2]} width={4.8} height={6.0} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="PHỞ BÒ GIA TRUYỀN" />
      <TubeHouseVN position={[-7.2, 0, -4.2]} width={4.8} height={6.2} wallColor="#e6cf9e" trimColor="#b8733b" shopName="TIỆM THUỐC TÂY" />
      <TubeHouseVN position={[-2.4, 0, -4.2]} width={4.8} height={6.4} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="HIỆU SÁCH NHÂN DÂN" />
      <TubeHouseVN position={[2.4, 0, -4.2]} width={4.8} height={5.8} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="CÀ PHÊ PHỐ CỔ" />
      <TubeHouseVN position={[7.2, 0, -4.2]} width={4.8} height={6.6} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="TẠP HÓA MINH ANH" />
      <TubeHouseVN position={[12.0, 0, -4.2]} width={4.8} height={6.0} wallColor="#e6cf9e" trimColor="#b8733b" shopName="TIỆM BÁNH MÌ" />
      <TraDaStallVN position={[-4.2, 0, -0.6]} />
      <WaterJugStackVN position={[3.6, 0, -1.1]} />
      <VendorCartVN position={[5.0, 0, 1.8]} rotation={[0, -0.4, 0]} />
      <PolyModel file="rental-scooter-031ee2.glb" position={[-3.2, 0, 1.85]} rotation={[0, 0.5, 0]} height={1.12} />
    </group>
  );
};

export const SetAfter: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = () => null;
