// Rich 3D Set for v2_l01_c4 (Chapter 4: Chợ Đổi Đồ, Bếp Củi, Radio & Bầu Trời Đầy Sao)
import React, {useMemo} from 'react';
import {shotAt} from '../../engine/core/clock';
import {PolyModel} from '../../engine/kits/PolyModel';
import {BrandMark3D} from '../../engine/fx/BrandMark3D';
import {SkyWeather3D} from '../../engine/fx/SkyWeather3D';
import {
  TubeHouseVN, CityBackdropVN, RoadMarkingsVN, ElectricPoleVN, OverheadWiresVN,
  TraDaStallVN, VendorCartVN, CeilingLampVN, WindowWithCurtainsVN, WallDecorVN,
  WallACUnit, BookshelfVN, LandscapeArtVN, CoffeeTableVN, WaterJugStackVN,
  PlasticStoolVN, makeBrickPlasterTex,
} from '../../engine/kits/vn_props';
import type {StoryHudSpec} from '../../engine/fx/StoryHUD';
import type {TransitionCue} from '../../engine/fx/Transitions';
import {SHOT_REAL as R} from './timeline';
import type {Stage} from './stage';

export const AUDIO = {voice: 'v2_l01_c4/voice.wav', bed: 'v2_l01_c4/bed.wav'};

export const HUD: StoryHudSpec = {
  kind: 'survival_clock',
  day: 14,
  startHour: 15,
  keys: [
    [R.c4_01_barter, 15.0],
    [R.c4_02_cook, 65.5],
    [R.c4_03_radio, 116.0],
    [R.c4_04_community, 160.75],
    [R.c4_05_starry, 190.0],
  ],
  label: 'MẤT ĐIỆN',
};

export const TRANSITIONS: TransitionCue[] = [
  {t: Math.max(0, R.c4_02_cook - 0.12), dur: 0.3, kind: 'wipe'},
  {t: Math.max(0, R.c4_03_radio - 0.12), dur: 0.3, kind: 'time_skip'},
  {t: Math.max(0, R.c4_04_community - 0.12), dur: 0.3, kind: 'wipe'},
  {t: Math.max(0, R.c4_05_starry - 0.12), dur: 0.3, kind: 'time_skip'},
];

export const useSetData = () => null;

export const SetBefore: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = ({f}) => {
  const {name} = shotAt(f);
  const flicker = 1.6 + 0.45 * Math.sin(f * 0.55);
  const tileTex = useMemo(() => makeBrickPlasterTex('#c4b49a', '#9c8c72', false), []);

  if (name === 'c4_01_barter') {
    return (
      <group>
        <SkyWeather3D f={f} weather="golden" z={-22} yBase={10.5} seed={141} />
        <CityBackdropVN z={-14.0} night={false} />
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#c9b898" /></mesh>
        <mesh position={[0, 0.04, 3.3]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[60, 5.2]} /><meshToonMaterial color="#585c66" /></mesh>
        <RoadMarkingsVN zCenter={3.3} curbZ={0.95} />
        <OverheadWiresVN y={4.6} z={-1.8} span={32} />
        <TubeHouseVN position={[-14.4, 0, -4.4]} width={4.8} height={6.0} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="PHỞ BÒ GIA TRUYỀN" />
        <TubeHouseVN position={[-9.6, 0, -4.4]} width={4.8} height={6.4} wallColor="#e6cf9e" trimColor="#b8733b" shopName="TIỆM THUỐC TÂY" />
        <TubeHouseVN position={[-4.8, 0, -4.4]} width={4.8} height={6.2} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="CHỢ ĐỔI ĐỒ DÂN SINH" signBg="#2b8a3e" signFg="#ffd43b" />
        <TubeHouseVN position={[0.0, 0, -4.4]} width={4.8} height={6.6} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="TẠP HÓA MINH ANH" />
        <TubeHouseVN position={[4.8, 0, -4.4]} width={4.8} height={5.8} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="CÀ PHÊ PHỐ CỔ" />
        <TubeHouseVN position={[9.6, 0, -4.4]} width={4.8} height={6.2} wallColor="#e6cf9e" trimColor="#b8733b" shopName="HIỆU SÁCH NHÂN DÂN" />
        <TubeHouseVN position={[14.4, 0, -4.4]} width={4.8} height={6.0} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="CƠM BÌNH DÂN" />
        {/* Bustling barter stalls with crates, water jugs, vendor carts */}
        <VendorCartVN position={[-3.2, 0, -1.2]} rotation={[0, 0.25, 0]} />
        <VendorCartVN position={[3.2, 0, -1.2]} rotation={[0, -0.25, 0]} />
        <TraDaStallVN position={[0.0, 0, -1.4]} />
        <WaterJugStackVN position={[-1.6, 0, -1.2]} />
        <PolyModel file="wooden-crate-e46521.glb" position={[1.8, 0, -1.1]} height={0.82} />
        <BrandMark3D position={[1.8, 0.41, -0.65]} size={0.3} style="stencil" era="modern" />
        <PolyModel file="city-bicycle-5b67d1.glb" position={[-4.8, 0, 1.65]} rotation={[0, 0.6, 0]} height={1.08} />
        <PolyModel file="rental-scooter-031ee2.glb" position={[4.6, 0, 1.75]} rotation={[0, -0.5, 0]} height={1.12} />
      </group>
    );
  }

  if (name === 'c4_02_cook') {
    return (
      <group>
        <SkyWeather3D f={f} weather="golden" z={-22} yBase={10.5} seed={142} />
        <CityBackdropVN z={-13.5} night={false} />
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial map={tileTex ?? undefined} color="#ffffff" /></mesh>
        <TubeHouseVN position={[-10.4, 0, -4.8]} width={5.0} height={6.0} wallColor="#e6cf9e" trimColor="#b8733b" shopName="KHU TẬP THỂ A1" />
        <TubeHouseVN position={[-5.2, 0, -4.8]} width={5.0} height={6.4} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="NHÀ VĂN HÓA PHƯỜNG" />
        <TubeHouseVN position={[0.0, 0, -4.8]} width={5.0} height={5.8} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="SÂN SINH HOẠT CHUNG" />
        <TubeHouseVN position={[5.2, 0, -4.8]} width={5.0} height={6.2} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="TẠP HÓA BÌNH AN" />
        <TubeHouseVN position={[10.4, 0, -4.8]} width={5.0} height={6.0} wallColor="#e6cf9e" trimColor="#b8733b" shopName="TIỆM BÁNH MÌ" />
        {/* Communal brick woodstove + cooking pot + animated warm flame */}
        <group position={[0, 0, 0.1]}>
          <mesh position={[0, 0.2, 0]} castShadow><cylinderGeometry args={[0.45, 0.52, 0.4, 8]} /><meshToonMaterial color="#a64b2a" /></mesh>
          <mesh position={[0, 0.56, 0]} castShadow><cylinderGeometry args={[0.34, 0.32, 0.34, 12]} /><meshToonMaterial color="#495057" /></mesh>
          <mesh position={[0, 0.36, 0.25]}><coneGeometry args={[0.16, 0.32, 8]} /><meshBasicMaterial color="#ff922b" /></mesh>
          <pointLight position={[0, 0.8, 0.2]} intensity={flicker} distance={6.0} color="#ffa94d" />
        </group>
        <WaterJugStackVN position={[-2.8, 0, -1.0]} />
        <PolyModel file="wooden-crate-e46521.glb" position={[2.8, 0, -0.8]} height={0.78} />
        <PlasticStoolVN position={[-2.1, 0, 1.0]} color="#d03e2f" />
        <PlasticStoolVN position={[2.1, 0, 1.0]} color="#2f6f9a" />
        <TraDaStallVN position={[3.8, 0, -1.6]} />
      </group>
    );
  }

  if (name === 'c4_03_radio') {
    const ceilY = 3.7;
    return (
      <group>
        {/* Candlelit Vietnamese Living Room listening to battery radio */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[12, 12]} /><meshToonMaterial color="#2a2d3a" /></mesh>
        <mesh position={[0, 0.02, -0.35]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[4.4, 2.8]} /><meshToonMaterial color="#4a3040" /></mesh>
        <mesh position={[0, ceilY, 3.5]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[12, 16]} /><meshToonMaterial color="#232738" /></mesh>
        <mesh position={[0, ceilY / 2, -2.5]}><boxGeometry args={[9.6, ceilY, 0.2]} /><meshToonMaterial color="#2a2e42" /></mesh>
        <mesh position={[-4.6, ceilY / 2, 3.5]}><boxGeometry args={[0.2, ceilY, 16]} /><meshToonMaterial color="#24283a" /></mesh>
        <mesh position={[4.6, ceilY / 2, 3.5]}><boxGeometry args={[0.2, ceilY, 16]} /><meshToonMaterial color="#24283a" /></mesh>
        <CeilingLampVN x={0} z={-0.3} ceilingY={ceilY} drop={0.68} powerOn={false} />
        <WallACUnit position={[0, 3.12, -2.28]} powerOn={false} />
        <WindowWithCurtainsVN position={[2.35, 1.95, -2.38]} width={1.75} height={1.25} nightOutside />
        <WallDecorVN clockPos={[-1.45, 2.55, -2.38]} calPos={[-3.35, 1.85, -2.38]} />
        <LandscapeArtVN position={[-2.25, 1.95, -2.38]} night />
        <PolyModel file="sofa-9c0e7e.glb" position={[-3.05, 0, -0.55]} rotation={[0, Math.PI / 2.15, 0]} height={0.96} />
        <BookshelfVN position={[3.55, 0, -1.75]} rotation={[0, -0.35, 0]} />
        <CoffeeTableVN position={[0, 0, -0.35]} />
        {/* Vintage battery-powered radio with warm glowing amber frequency dial on coffee table */}
        <group position={[0, 0.62, -0.35]}>
          <mesh castShadow><boxGeometry args={[0.52, 0.32, 0.22]} /><meshToonMaterial color="#7a4e2e" /></mesh>
          <mesh position={[-0.1, 0, 0.115]}><planeGeometry args={[0.22, 0.2]} /><meshBasicMaterial color="#212529" /></mesh>
          <mesh position={[0.14, 0.04, 0.115]}><planeGeometry args={[0.16, 0.08]} /><meshBasicMaterial color="#ffd43b" /></mesh>
          <mesh position={[0.2, 0.35, 0]} rotation={[0, 0, -0.25]}><cylinderGeometry args={[0.008, 0.008, 0.45, 6]} /><meshToonMaterial color="#adb5bd" /></mesh>
          <pointLight position={[0, 0.35, 0.4]} intensity={flicker * 0.9} distance={5.0} color="#ffcf70" />
        </group>
      </group>
    );
  }

  if (name === 'c4_04_community') {
    return (
      <group>
        <SkyWeather3D f={f} weather="golden" z={-22} yBase={10.5} seed={144} />
        <CityBackdropVN z={-13.5} night={false} />
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#c9b898" /></mesh>
        <RoadMarkingsVN zCenter={3.3} curbZ={1.2} />
        <OverheadWiresVN y={4.6} z={-1.8} span={32} />
        <TubeHouseVN position={[-12.0, 0, -4.4]} width={4.8} height={6.0} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="CÀ PHÊ PHỐ CỔ" />
        <TubeHouseVN position={[-7.2, 0, -4.4]} width={4.8} height={6.2} wallColor="#e6cf9e" trimColor="#b8733b" shopName="ĐIỂM CHIA SẺ NƯỚC SẠCH" signBg="#1864ab" signFg="#ffd43b" />
        <TubeHouseVN position={[-2.4, 0, -4.4]} width={4.8} height={6.4} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="NHÀ VĂN HÓA PHƯỜNG" />
        <TubeHouseVN position={[2.4, 0, -4.4]} width={4.8} height={5.8} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="TẠP HÓA MINH ANH" />
        <TubeHouseVN position={[7.2, 0, -4.4]} width={4.8} height={6.6} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="TIỆM THUỐC TÂY" />
        <TubeHouseVN position={[12.0, 0, -4.4]} width={4.8} height={6.0} wallColor="#e6cf9e" trimColor="#b8733b" shopName="PHỞ BÒ GIA TRUYỀN" />
        <WaterJugStackVN position={[0, 0, 0.1]} />
        <WaterJugStackVN position={[-2.6, 0, -0.6]} />
        <TraDaStallVN position={[3.4, 0, -0.8]} />
        <PolyModel file="park-bench-3059dc.glb" position={[-4.2, 0, -0.8]} height={0.85} />
        <PolyModel file="wooden-crate-e46521.glb" position={[2.8, 0, 1.4]} height={0.76} />
        <PolyModel file="city-bicycle-5b67d1.glb" position={[-3.6, 0, 1.7]} rotation={[0, 0.5, 0]} height={1.08} />
      </group>
    );
  }

  // c4_05_starry: Breathtaking starry night above blackout city (SkyWeather3D night!)
  return (
    <group>
      <SkyWeather3D f={f} weather="night" z={-20} yBase={8.8} seed={145} />
      <CityBackdropVN z={-13.5} night />
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#23293a" /></mesh>
      <RoadMarkingsVN zCenter={3.3} curbZ={1.1} />
      <OverheadWiresVN y={4.6} z={-1.8} span={32} />
      <TubeHouseVN position={[-12.0, 0, -4.4]} width={4.8} height={5.8} wallColor="#c4c8d4" trimColor="#546078" shopName="PHỞ BÒ GIA TRUYỀN" night />
      <TubeHouseVN position={[-7.2, 0, -4.4]} width={4.8} height={6.2} wallColor="#9db8b4" trimColor="#4a6e72" shopName="TIỆM THUỐC TÂY" night />
      <TubeHouseVN position={[-2.4, 0, -4.4]} width={4.8} height={5.6} wallColor="#d6a584" trimColor="#9c4f34" shopName="CÀ PHÊ SỮA ĐÁ" night />
      <TubeHouseVN position={[2.4, 0, -4.4]} width={4.8} height={6.0} wallColor="#dec896" trimColor="#9a6e3e" shopName="TẠP HÓA BÌNH AN" night />
      <TubeHouseVN position={[7.2, 0, -4.4]} width={4.8} height={5.8} wallColor="#c4c8d4" trimColor="#546078" shopName="HIỆU SÁCH NHÂN DÂN" night />
      <TubeHouseVN position={[12.0, 0, -4.4]} width={4.8} height={6.1} wallColor="#9db8b4" trimColor="#4a6e72" shopName="CƠM BÌNH DÂN" night />
      <pointLight position={[0, 1.1, 0.9]} intensity={1.5} distance={6.5} color="#ffcf70" />
      <TraDaStallVN position={[-4.2, 0, -0.6]} />
      <VendorCartVN position={[4.8, 0, 1.7]} rotation={[0, -0.4, 0]} />
      <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[-3.6, 0, 2.9]} rotation={[0, Math.PI / 2, 0]} height={1.42} />
      <PolyModel file="rental-scooter-031ee2.glb" position={[2.4, 0, 2.7]} rotation={[0, -1.1, 0]} height={1.12} />
    </group>
  );
};

export const SetAfter: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = () => null;
