// Rich 3D Set for _template_short (P1.2: ZERO empty sky/ground — full VN street, office, studio & plaza)
import React from 'react';
import {shotAt} from '../../engine/core/clock';
import {PolyModel} from '../../engine/kits/PolyModel';
import {VehicleStream3D} from '../../engine/fx/Transforms3D';
import {CompareScale3D} from '../../engine/fx/Explainers3D';
import {BrandMark3D} from '../../engine/fx/BrandMark3D';
import {
  TubeHouseVN, RoadMarkingsVN, ElectricPoleVN, OverheadWiresVN, TraDaStallVN,
  VendorCartVN, CeilingLampVN, WindowWithCurtainsVN, WallDecorVN, WaterJugStackVN,
  WallACUnit, CityBackdropVN, BookshelfVN, makeBrickPlasterTex,
} from '../../engine/kits/vn_props';
import {SkyWeather3D} from '../../engine/fx/SkyWeather3D';
import type {StoryHudSpec} from '../../engine/fx/StoryHUD';
import type {TransitionCue} from '../../engine/fx/Transitions';
import type {Stage} from './stage';

export const AUDIO = {voice: '', bed: 'bgm/warm_life.wav'};

export const HUD: StoryHudSpec = {
  kind: 'life_clock',
  timeText: '08:00',
  sub: 'NGÀY 01',
};

export const TRANSITIONS: TransitionCue[] = [
  {t: 2.9, dur: 0.3, kind: 'wipe'},
  {t: 5.9, dur: 0.35, kind: 'time_skip'},
  {t: 8.7, dur: 0.3, kind: 'wipe'},
];

export const useSetData = () => null;

export const SetBefore: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = ({f}) => {
  const {name, t} = shotAt(f);
  const studioWallTex = React.useMemo(() => makeBrickPlasterTex('#d4dfec', '#90a6c2', false), []);
  const officeWallTex = React.useMemo(() => makeBrickPlasterTex('#eef2f6', '#d4dce6', false), []);

  if (name === 'street') {
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#585c66" /></mesh>
        <mesh position={[0, 0.06, -3.5]}><boxGeometry args={[50, 0.12, 3.0]} /><meshToonMaterial color="#cfc4ae" /></mesh>
        <mesh position={[0, 0.06, 3.0]}><boxGeometry args={[50, 0.12, 3.0]} /><meshToonMaterial color="#cfc4ae" /></mesh>
        <RoadMarkingsVN zCenter={-0.3} curbZ={-2.05} />
        <OverheadWiresVN y={4.6} z={-2.8} span={24} />
        <SkyWeather3D f={f} weather="sunny" z={-22} yBase={10.5} seed={11} />
        <CityBackdropVN z={-14.5} night={false} />
        <TubeHouseVN position={[-10.4, 0, -6.2]} width={5.0} height={6.2} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="HIỆU SÁCH NHÂN DÂN" />
        <TubeHouseVN position={[-5.2, 0, -6.2]} width={5.0} height={6.0} wallColor="#e6cf9e" trimColor="#b8733b" shopName="PHỞ BÒ GIA TRUYỀN" />
        <TubeHouseVN position={[0.0, 0, -6.2]} width={5.0} height={6.8} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="TIỆM THUỐC TÂY" />
        <TubeHouseVN position={[5.2, 0, -6.2]} width={5.0} height={5.8} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="CÀ PHÊ SỮA ĐÁ" />
        <TubeHouseVN position={[10.4, 0, -6.2]} width={5.0} height={6.4} wallColor="#e6cf9e" trimColor="#b8733b" shopName="TẠP HÓA BÌNH AN" />
        <ElectricPoleVN position={[-3.2, 0.12, -2.8]} height={5.2} />
        <ElectricPoleVN position={[3.8, 0.12, -2.8]} height={5.2} />
        <TraDaStallVN position={[-2.2, 0.12, -2.9]} />
        <VendorCartVN position={[2.6, 0.12, 2.1]} rotation={[0, -0.35, 0]} />
        <PolyModel file="oak-tree-50ee7c.glb" position={[-6.2, 0.12, -2.9]} height={4.3} />
        <PolyModel file="street-lamp-29f365.glb" position={[1.2, 0.12, -2.6]} height={4.2} />
        <PolyModel file="rental-scooter-031ee2.glb" position={[2.4, 0.12, -2.5]} rotation={[0, -0.5, 0]} height={1.12} />
        <VehicleStream3D f={f} count={8} origin={[0, 0, -0.6]} length={24} speed={1.2} />
      </group>
    );
  }

  if (name === 'office') {
    const ceilY = 3.7;
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[14, 12]} /><meshToonMaterial color="#dcd4c0" /></mesh>
        <mesh position={[0, 0.02, 0.5]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[4.4, 3.2]} /><meshToonMaterial color="#9e5a44" /></mesh>
        <mesh position={[0, ceilY, 2]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[14, 14]} /><meshToonMaterial color="#f4f0e6" /></mesh>
        <mesh position={[0, ceilY / 2, -2.6]}><boxGeometry args={[10, ceilY, 0.2]} /><meshToonMaterial map={officeWallTex ?? undefined} color="#ffffff" /></mesh>
        <mesh position={[-4.8, ceilY / 2, 2]}><boxGeometry args={[0.2, ceilY, 12]} /><meshToonMaterial color="#e4eaf0" /></mesh>
        <mesh position={[4.8, ceilY / 2, 2]}><boxGeometry args={[0.2, ceilY, 12]} /><meshToonMaterial color="#e4eaf0" /></mesh>
        <CeilingLampVN x={0} z={-0.6} ceilingY={ceilY} drop={0.6} powerOn />
        <WallACUnit position={[0, 3.15, -2.46]} powerOn />
        <WindowWithCurtainsVN position={[2.2, 1.95, -2.46]} width={1.8} height={1.25} nightOutside={false} />
        <WallDecorVN clockPos={[-1.4, 2.55, -2.46]} calPos={[-2.9, 1.95, -2.46]} />
        <PolyModel file="office-desk-021eb3.glb" position={[0, 0, -1.6]} height={0.8} />
        <PolyModel file="office-chair-7c9874.glb" position={[0.2, 0, -0.8]} rotation={[0, 0.3, 0]} height={0.95} />
        <PolyModel file="computer-bench-run-lit-87d9cf.glb" position={[-2.6, 0, -1.7]} rotation={[0, 0.25, 0]} height={1.35} />
        <PolyModel file="bookshelf-5e881a.glb" position={[3.6, 0, -1.9]} rotation={[0, -0.3, 0]} height={1.95} />
        <PolyModel file="potted-shrub-43bd21.glb" position={[-3.6, 0, -1.6]} height={0.9} />
        <PolyModel file="wooden-crate-e46521.glb" position={[2.2, 0, -1.4]} height={0.82} />
        <BrandMark3D position={[2.2, 0.42, -0.96]} size={0.32} style="stencil" era="modern" />
      </group>
    );
  }

  if (name === 'studio') {
    const ceilY = 3.8;
    return (
      <group>
        {/* Warm textured studio/briefing room — zero flat empty blue patches in 9:16 */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[18, 16]} /><meshToonMaterial color="#c9b496" /></mesh>
        <mesh position={[0.2, 0.02, 0.5]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[4.4, 3.4]} /><meshToonMaterial color="#3c5a78" /></mesh>
        <mesh position={[0.2, 0.03, 0.5]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[3.6, 2.6]} /><meshToonMaterial color="#527494" /></mesh>
        <mesh position={[0, ceilY, 1]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[18, 16]} /><meshToonMaterial color="#e4e8ee" /></mesh>
        <mesh position={[0, ceilY / 2, -2.4]}><boxGeometry args={[14, ceilY, 0.2]} /><meshToonMaterial map={studioWallTex ?? undefined} color="#ffffff" /></mesh>
        <mesh position={[0, 0.55, -2.26]}><boxGeometry args={[12, 1.1, 0.06]} /><meshToonMaterial color="#7a5438" /></mesh>
        <CeilingLampVN x={0.2} z={-0.3} ceilingY={ceilY} drop={0.58} powerOn />
        <WallACUnit position={[0.2, 3.18, -2.26]} powerOn />
        <WindowWithCurtainsVN position={[1.8, 2.05, -2.26]} width={1.65} height={1.2} nightOutside={false} />
        <WallDecorVN clockPos={[-0.75, 2.55, -2.26]} calPos={[-1.75, 1.95, -2.26]} />
        <BookshelfVN position={[-2.2, 0, -1.85]} rotation={[0, 0.28, 0]} />
        <PolyModel file="floor-lamp-f0ba3f.glb" position={[-1.35, 0, -1.75]} height={1.75} />
        <PolyModel file="computer-bench-run-lit-87d9cf.glb" position={[2.25, 0, -1.65]} rotation={[0, -0.35, 0]} height={1.35} />
        <PolyModel file="potted-shrub-43bd21.glb" position={[1.45, 0, -1.8]} height={0.92} />
        <PolyModel file="wooden-crate-e46521.glb" position={[-1.25, 0, 1.35]} height={0.72} />
        <PolyModel file="office-chair-7c9874.glb" position={[1.45, 0, 1.15]} rotation={[0, -0.8, 0]} height={0.92} />
        <CompareScale3D
          position={[0.3, 0, 0]}
          leftLabel="TRƯỚC"
          rightLabel="SAU x3"
          leftVal={0.32}
          rightVal={0.95}
          progress={Math.min(1, t * 1.4)}
        />
      </group>
    );
  }

  // plaza & outro
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#c9b898" /></mesh>
      <RoadMarkingsVN zCenter={3.4} curbZ={1.8} />
      <SkyWeather3D f={f} weather="golden" z={-22} yBase={10.5} seed={22} />
      <CityBackdropVN z={-14.0} night={false} />
      <TubeHouseVN position={[-10.4, 0, -5.5]} width={5.0} height={6.0} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="TIỆM THUỐC TÂY" />
      <TubeHouseVN position={[-5.4, 0, -5.5]} width={5.0} height={5.8} wallColor="#e6cf9e" trimColor="#b8733b" shopName="CÀ PHÊ PHỐ CỔ" />
      <TubeHouseVN position={[0.0, 0, -5.5]} width={5.0} height={6.4} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="HIỆU SÁCH NHÂN DÂN" />
      <TubeHouseVN position={[5.4, 0, -5.5]} width={5.0} height={5.6} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="TIỆM BÁNH MÌ" />
      <TubeHouseVN position={[10.4, 0, -5.5]} width={5.0} height={6.2} wallColor="#e6cf9e" trimColor="#b8733b" shopName="PHỞ BÒ GIA TRUYỀN" />
      <TraDaStallVN position={[-4.2, 0, -2.4]} />
      <WaterJugStackVN position={[3.6, 0, -2.5]} />
      <PolyModel file="park-bench-3059dc.glb" position={[2.8, 0, -3.1]} height={0.85} />
      <PolyModel file="street-lamp-29f365.glb" position={[-2.6, 0, -3.2]} height={4.2} />
      <PolyModel file="oak-tree-50ee7c.glb" position={[-6.4, 0, -2.8]} height={4.4} />
      <PolyModel file="oak-tree-50ee7c.glb" position={[6.2, 0, -2.8]} height={4.2} />
    </group>
  );
};

export const SetAfter: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = () => null;
