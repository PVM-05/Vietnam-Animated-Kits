// Rich 3D Set for v2_s01_bystander (Short 9:16 — SkyWeather3D, CityBackdropVN, 1968 Smoke Lab, 75% vs 10% Studio)
import React, {useMemo} from 'react';
import {shotAt} from '../../engine/core/clock';
import {PolyModel} from '../../engine/kits/PolyModel';
import {CompareScale3D, MapRoute3D} from '../../engine/fx/Explainers3D';
import {BrandMark3D} from '../../engine/fx/BrandMark3D';
import {SkyWeather3D} from '../../engine/fx/SkyWeather3D';
import {
  TubeHouseVN, CityBackdropVN, RoadMarkingsVN, ElectricPoleVN, OverheadWiresVN,
  TraDaStallVN, VendorCartVN, CeilingLampVN, WindowWithCurtainsVN, WallDecorVN,
  WallACUnit, BookshelfVN, LandscapeArtVN, MovingTrafficVN, WaterJugStackVN,
  makeBrickPlasterTex,
} from '../../engine/kits/vn_props';
import type {StoryHudSpec} from '../../engine/fx/StoryHUD';
import type {TransitionCue} from '../../engine/fx/Transitions';
import {SHOT_REAL as R} from './timeline';
import type {Stage} from './stage';

export const AUDIO = {
  voice: 'v2_s01_bystander/voice.wav',
  bed: 'v2_s01_bystander/bed.wav',
};

export const HUD: StoryHudSpec = {
  kind: 'mystery_case',
  code: 'TÂM LÝ #01',
  subtitle: 'NGƯỜI NGOÀI CUỘC',
};

export const TRANSITIONS: TransitionCue[] = [
  {t: Math.max(0, R.s02_lab - 0.12), dur: 0.25, kind: 'wipe'},
  {t: Math.max(0, R.s03_chart - 0.12), dur: 0.25, kind: 'wipe'},
  {t: Math.max(0, R.s05_street_tip - 0.12), dur: 0.3, kind: 'time_skip'},
];

export const useSetData = () => null;

const SmokeVent1968: React.FC<{f: number; position: [number, number, number]}> = ({f, position}) => {
  const t = f / 30;
  return (
    <group position={position}>
      {/* Metal wall vent grille */}
      <mesh><boxGeometry args={[0.72, 0.42, 0.08]} /><meshToonMaterial color="#495057" /></mesh>
      {[-0.12, 0, 0.12].map((vy) => (
        <mesh key={vy} position={[0, vy, 0.05]}><boxGeometry args={[0.62, 0.03, 0.02]} /><meshToonMaterial color="#212529" /></mesh>
      ))}
      {/* Animated billowing 3D white smoke puffs pouring into the 1968 room */}
      {Array.from({length: 8}, (_, i) => {
        const cyc = ((t * 0.55 + i * 0.14) % 1);
        const sx = cyc * 1.15 + Math.sin(t * 2 + i) * 0.18;
        const sy = cyc * 0.95 - 0.1;
        const sz = 0.2 + cyc * 1.1;
        const rad = 0.16 + cyc * 0.34;
        return (
          <mesh key={i} position={[sx, sy, sz]}>
            <icosahedronGeometry args={[rad, 1]} />
            <meshBasicMaterial color="#e9ecef" transparent opacity={0.62 * (1 - cyc * 0.65)} />
          </mesh>
        );
      })}
    </group>
  );
};

export const SetBefore: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = ({f}) => {
  const {name, t} = shotAt(f);
  const labWallTex = useMemo(() => makeBrickPlasterTex('#d6c6a8', '#b09c78', false), []);
  const studioWallTex = useMemo(() => makeBrickPlasterTex('#d4dfec', '#90a6c2', false), []);
  const psychWallTex = useMemo(() => makeBrickPlasterTex('#3a4864', '#242e44', false), []);

  if (name === 's01_hook') {
    return (
      <group>
        <SkyWeather3D f={f} weather="sunny" z={-22} yBase={10.5} seed={19} />
        <CityBackdropVN z={-14.0} night={false} />
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#585c66" /></mesh>
        <mesh position={[0, 0.06, -2.5]}><boxGeometry args={[50, 0.12, 3.6]} /><meshToonMaterial color="#cfc4ae" /></mesh>
        <mesh position={[0, 0.06, 2.8]}><boxGeometry args={[50, 0.12, 3.2]} /><meshToonMaterial color="#cfc4ae" /></mesh>
        <RoadMarkingsVN zCenter={0.3} curbZ={1.05} />
        {[-1.5, -0.8, -0.1, 0.6, 1.3].map((zx) => (
          <mesh key={zx} position={[zx, 0.055, 2.55]} rotation={[-Math.PI / 2, 0, 0]}>
            <planeGeometry args={[0.35, 1.1]} />
            <meshBasicMaterial color="#ebe7dc" />
          </mesh>
        ))}
        <OverheadWiresVN y={4.6} z={-2.8} span={28} />
        <TubeHouseVN position={[-10.4, 0, -6.2]} width={5.0} height={6.2} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="HIỆU SÁCH NHÂN DÂN" />
        <TubeHouseVN position={[-5.2, 0, -6.2]} width={5.0} height={6.0} wallColor="#e6cf9e" trimColor="#b8733b" shopName="PHỞ BÒ GIA TRUYỀN" />
        <TubeHouseVN position={[0.0, 0, -6.2]} width={5.0} height={6.8} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="TIỆM THUỐC TÂY" />
        <TubeHouseVN position={[5.2, 0, -6.2]} width={5.0} height={5.8} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="CÀ PHÊ SỮA ĐÁ" />
        <TubeHouseVN position={[10.4, 0, -6.2]} width={5.0} height={6.4} wallColor="#e6cf9e" trimColor="#b8733b" shopName="TẠP HÓA BÌNH AN" />
        <ElectricPoleVN position={[-3.2, 0.12, -2.6]} height={5.2} />
        <ElectricPoleVN position={[3.8, 0.12, -2.6]} height={5.2} />
        <TraDaStallVN position={[-2.6, 0.12, -2.5]} />
        <VendorCartVN position={[3.2, 0.12, 2.3]} rotation={[0, -0.35, 0]} />
        <PolyModel file="street-lamp-29f365.glb" position={[2.6, 0.12, -2.5]} height={4.2} />
        {/* Traffic runs strictly in the middle street lane BEHIND Hung so truck never blocks Hung (F=2, H=2) */}
        <MovingTrafficVN f={f} zNear={-0.35} zFar={-1.15} span={26} />
      </group>
    );
  }

  if (name === 's02_lab') {
    const ceilY = 3.7;
    return (
      <group>
        {/* 1968 Vintage Psychology Waiting Room with real animated smoke vent */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[16, 14]} /><meshToonMaterial color="#b49e7c" /></mesh>
        <mesh position={[0, 0.02, 0.35]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[4.6, 3.2]} /><meshToonMaterial color="#6e4b3a" /></mesh>
        <mesh position={[0, ceilY, 2]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[16, 14]} /><meshToonMaterial color="#dfd4be" /></mesh>
        <mesh position={[0, ceilY / 2, -2.2]}><boxGeometry args={[12, ceilY, 0.2]} /><meshToonMaterial map={labWallTex ?? undefined} color="#ffffff" /></mesh>
        <mesh position={[0, 0.55, -2.08]}><boxGeometry args={[11.8, 1.1, 0.06]} /><meshToonMaterial color="#6b4224" /></mesh>
        <CeilingLampVN x={0.2} z={-0.3} ceilingY={ceilY} drop={0.55} powerOn />
        <SmokeVent1968 f={f} position={[-0.95, 1.95, -2.06]} />
        <WindowWithCurtainsVN position={[1.7, 2.05, -2.06]} width={1.55} height={1.15} nightOutside={false} />
        <WallDecorVN clockPos={[0.85, 2.65, -2.06]} calPos={[-2.1, 1.85, -2.06]} />
        <BookshelfVN position={[2.45, 0, -1.65]} rotation={[0, -0.3, 0]} />
        <PolyModel file="office-desk-021eb3.glb" position={[0, 0, -1.05]} height={0.82} />
        <PolyModel file="office-chair-7c9874.glb" position={[-0.7, 0, -0.45]} rotation={[0, 0.4, 0]} height={0.95} />
        <PolyModel file="office-chair-7c9874.glb" position={[0.75, 0, -0.45]} rotation={[0, -0.4, 0]} height={0.95} />
        <PolyModel file="wooden-crate-e46521.glb" position={[-1.95, 0, 1.1]} height={0.74} />
        <PolyModel file="potted-shrub-43bd21.glb" position={[1.85, 0, 1.05]} height={0.88} />
      </group>
    );
  }

  if (name === 's03_chart') {
    const ceilY = 3.8;
    // Accurate 75% vs 10% proportion (10% bar is ~1/6 height of 75% bar!)
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[18, 16]} /><meshToonMaterial color="#c9b496" /></mesh>
        <mesh position={[0.2, 0.02, 0.5]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[4.4, 3.4]} /><meshToonMaterial color="#3c5a78" /></mesh>
        <mesh position={[0.2, 0.03, 0.5]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[3.6, 2.6]} /><meshToonMaterial color="#527494" /></mesh>
        <mesh position={[0, ceilY, 1]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[18, 16]} /><meshToonMaterial color="#e4e8ee" /></mesh>
        <mesh position={[0, ceilY / 2, -2.4]}><boxGeometry args={[14, ceilY, 0.2]} /><meshToonMaterial map={studioWallTex ?? undefined} color="#ffffff" /></mesh>
        <mesh position={[0, 0.55, -2.26]}><boxGeometry args={[12, 1.1, 0.06]} /><meshToonMaterial color="#7a5438" /></mesh>
        <CeilingLampVN x={-1.6} z={-0.3} ceilingY={ceilY} drop={0.48} powerOn />
        <WallACUnit position={[-1.5, 3.18, -2.26]} powerOn />
        <WindowWithCurtainsVN position={[1.85, 2.05, -2.26]} width={1.65} height={1.2} nightOutside={false} />
        {/* Clock & calendar placed far left so green 75% bar NEVER overlaps them (H=2) */}
        <WallDecorVN clockPos={[-1.65, 2.6, -2.26]} calPos={[-2.35, 1.95, -2.26]} />
        <BookshelfVN position={[-2.4, 0, -1.85]} rotation={[0, 0.28, 0]} />
        <PolyModel file="computer-bench-run-lit-87d9cf.glb" position={[2.2, 0, -1.65]} rotation={[0, -0.35, 0]} height={1.35} />
        <PolyModel file="potted-shrub-43bd21.glb" position={[1.45, 0, -1.8]} height={0.92} />
        {/* Crate moved to far left background so pvm_host stands 100% unobstructed (H=2) */}
        <PolyModel file="wooden-crate-e46521.glb" position={[-2.35, 0, -0.55]} height={0.72} />
        <BrandMark3D position={[-2.35, 0.36, -0.18]} size={0.28} style="stencil" era="modern" />
        <CompareScale3D
          position={[0.35, 0, 0]}
          leftLabel="1 MÌNH: 75%"
          rightLabel="3 NGƯỜI: 10%"
          leftVal={0.78}
          rightVal={0.13}
          progress={Math.min(1, t * 2.5)}
          leftColor="#2f9e44"
          rightColor="#e03131"
        />
      </group>
    );
  }

  if (name === 's04_brain') {
    const ceilY = 3.6;
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[16, 14]} /><meshToonMaterial color="#3c4456" /></mesh>
        <mesh position={[0, 0.02, 0.4]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[5.4, 3.6]} /><meshToonMaterial color="#583c48" /></mesh>
        <mesh position={[0, ceilY, 2]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[16, 14]} /><meshToonMaterial color="#262e42" /></mesh>
        <mesh position={[0, ceilY / 2, -2.0]}><boxGeometry args={[12, ceilY, 0.2]} /><meshToonMaterial map={psychWallTex ?? undefined} color="#ffffff" /></mesh>
        <mesh position={[0, 0.52, -1.88]}><boxGeometry args={[11.6, 1.04, 0.06]} /><meshToonMaterial color="#5a4232" /></mesh>
        <CeilingLampVN x={-1.8} z={-0.5} ceilingY={ceilY} drop={0.42} powerOn />
        <LandscapeArtVN position={[1.9, 2.05, -1.86]} night />
        <WallDecorVN clockPos={[-1.55, 2.5, -1.86]} calPos={[-2.5, 1.85, -1.86]} />
        <BookshelfVN position={[2.25, 0, -1.55]} rotation={[0, -0.35, 0]} />
        <PolyModel file="computer-bench-run-lit-87d9cf.glb" position={[-2.2, 0, -1.25]} rotation={[0, 0.35, 0]} height={1.35} />
        <PolyModel file="wooden-crate-e46521.glb" position={[-1.6, 0, 1.15]} height={0.74} />
        <PolyModel file="potted-shrub-43bd21.glb" position={[1.7, 0, 1.1]} height={0.9} />
        <MapRoute3D position={[0.25, 1.55, 0]} progress={Math.min(1, t * 1.4)} routeColor="#ffd43b" title="PHÂN TÁN TRÁCH NHIỆM" />
      </group>
    );
  }

  // s05_street_tip & s06_outro
  return (
    <group>
      <SkyWeather3D f={f} weather="golden" z={-22} yBase={10.5} seed={55} />
      <CityBackdropVN z={-14.0} night={false} />
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#c9b898" /></mesh>
      <RoadMarkingsVN zCenter={3.4} curbZ={1.7} />
      <OverheadWiresVN y={4.6} z={-2.8} span={28} />
      <TubeHouseVN position={[-10.4, 0, -5.5]} width={5.0} height={6.0} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="TIỆM THUỐC TÂY" />
      <TubeHouseVN position={[-5.4, 0, -5.5]} width={5.0} height={5.8} wallColor="#e6cf9e" trimColor="#b8733b" shopName="CÀ PHÊ PHỐ CỔ" />
      <TubeHouseVN position={[0.0, 0, -5.5]} width={5.0} height={6.4} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="HIỆU SÁCH NHÂN DÂN" />
      <TubeHouseVN position={[5.4, 0, -5.5]} width={5.0} height={5.6} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="TIỆM BÁNH MÌ" />
      <TubeHouseVN position={[10.4, 0, -5.5]} width={5.0} height={6.2} wallColor="#e6cf9e" trimColor="#b8733b" shopName="PHỞ BÒ GIA TRUYỀN" />
      <TraDaStallVN position={[-3.2, 0, -2.2]} />
      <WaterJugStackVN position={[2.8, 0, -2.2]} />
      <VendorCartVN position={[2.9, 0, 2.2]} rotation={[0, -0.4, 0]} />
      <PolyModel file="rental-scooter-031ee2.glb" position={[-2.4, 0, 2.3]} rotation={[0, 0.5, 0]} height={1.12} />
      <PolyModel file="street-lamp-29f365.glb" position={[-2.2, 0, -3.0]} height={4.2} />
    </group>
  );
};

export const SetAfter: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = () => null;
