// Rich 3D Set for _template_long (P1.2: 16:9 horizontal rich sets — ZERO bare planes or boxy cars)
import React from 'react';
import {shotAt} from '../../engine/core/clock';
import {PolyModel} from '../../engine/kits/PolyModel';
import {VehicleStream3D} from '../../engine/fx/Transforms3D';
import {MapRoute3D, GrowingStack3D} from '../../engine/fx/Explainers3D';
import {BrandMark3D} from '../../engine/fx/BrandMark3D';
import {
  TubeHouseVN, RoadMarkingsVN, ElectricPoleVN, OverheadWiresVN, TraDaStallVN,
  CeilingLampVN, WaterJugStackVN, GroceryShelvesVN, WindowWithCurtainsVN,
  WallDecorVN, WallACUnit, VendorCartVN, CityBackdropVN, BookshelfVN, makeBrickPlasterTex,
} from '../../engine/kits/vn_props';
import {SkyWeather3D} from '../../engine/fx/SkyWeather3D';
import type {StoryHudSpec} from '../../engine/fx/StoryHUD';
import type {TransitionCue} from '../../engine/fx/Transitions';
import type {Stage} from './stage';

export const AUDIO = {voice: '', bed: 'bgm/tense_survival.wav'};

export const HUD: StoryHudSpec = {
  kind: 'survival_clock',
  day: 1,
  startHour: 1,
  hoursSpan: 71,
  label: 'MẤT ĐIỆN',
};

export const TRANSITIONS: TransitionCue[] = [
  {t: 2.9, dur: 0.3, kind: 'wipe'},
  {t: 5.9, dur: 0.35, kind: 'time_skip'},
  {t: 8.9, dur: 0.3, kind: 'wipe'},
];

export const useSetData = () => null;

export const SetBefore: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = ({f}) => {
  const {name, t} = shotAt(f);
  const mapWallTex = React.useMemo(() => makeBrickPlasterTex('#3a4864', '#242e44', false), []);
  const whWallTex = React.useMemo(() => makeBrickPlasterTex('#a49682', '#7e705c', true), []);
  const tileTex = React.useMemo(() => makeBrickPlasterTex('#c4b69c', '#9e9078', false), []);

  if (name === 'avenue') {
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[80, 40]} /><meshToonMaterial color="#484d59" /></mesh>
        {/* Near & far sidewalks */}
        <mesh position={[0, 0.08, 2.8]} receiveShadow><boxGeometry args={[70, 0.16, 3.0]} /><meshToonMaterial color="#a89e8c" /></mesh>
        <mesh position={[0, 0.08, -4.6]} receiveShadow><boxGeometry args={[70, 0.16, 3.2]} /><meshToonMaterial color="#a89e8c" /></mesh>
        <RoadMarkingsVN zCenter={-0.6} curbZ={1.3} length={46} />
        <OverheadWiresVN y={4.8} z={-3.8} span={38} />
        <SkyWeather3D f={f} weather="sunny" z={-24} yBase={11.0} seed={31} />
        <CityBackdropVN z={-14.5} night={false} />
        <TubeHouseVN position={[-17.5, 0, -6.8]} width={4.9} height={6.3} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="BÁNH MÌ HÀ NỘI" />
        <TubeHouseVN position={[-12.5, 0, -6.8]} width={4.9} height={6.0} wallColor="#d6a584" trimColor="#9c4f34" shopName="SỬA XE MÁY" />
        <TubeHouseVN position={[-7.5, 0, -6.8]} width={4.9} height={6.2} wallColor="#e6cf9e" trimColor="#b8733b" shopName="PHỞ BÒ GIA TRUYỀN" />
        <TubeHouseVN position={[-2.5, 0, -6.8]} width={4.9} height={7.0} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="TIỆM THUỐC TÂY" />
        <TubeHouseVN position={[2.5, 0, -6.8]} width={4.9} height={6.0} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="CÀ PHÊ SỮA ĐÁ" />
        <TubeHouseVN position={[7.5, 0, -6.8]} width={4.9} height={6.6} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="TẠP HÓA MINH ANH" />
        <TubeHouseVN position={[12.5, 0, -6.8]} width={4.9} height={6.2} wallColor="#dec896" trimColor="#9a6e3e" shopName="CƠM BÌNH DÂN" />
        <TubeHouseVN position={[17.5, 0, -6.8]} width={4.9} height={6.5} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="GIẶT LÀ 24H" />
        <PolyModel file="traffic-light-b217a2.glb" position={[3.2, 0.16, -3.4]} height={4.2} />
        <ElectricPoleVN position={[-5.2, 0.16, -3.8]} height={5.2} />
        <ElectricPoleVN position={[5.6, 0.16, -3.8]} height={5.2} />
        <PolyModel file="oak-tree-50ee7c.glb" position={[-8.2, 0.16, -3.8]} height={4.4} />
        <PolyModel file="oak-tree-50ee7c.glb" position={[9.4, 0.16, -3.8]} height={4.2} />
        <PolyModel file="street-lamp-29f365.glb" position={[-1.0, 0.16, -3.4]} height={4.2} />
        <TraDaStallVN position={[-4.8, 0.16, 2.3]} />
        <VendorCartVN position={[4.6, 0.16, 2.2]} rotation={[0, -0.4, 0]} />
        <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[-1.2, 0, 0.45]} rotation={[0, Math.PI / 2, 0]} height={1.45} />
        <PolyModel file="rental-scooter-031ee2.glb" position={[2.6, 0, 0.5]} rotation={[0, Math.PI / 2, 0]} height={1.15} />
        <PolyModel file="park-bench-3059dc.glb" position={[1.2, 0.16, 2.5]} height={0.85} />
        <PolyModel file="wooden-crate-e46521.glb" position={[-2.2, 0.16, 2.6]} height={0.78} />
        <VehicleStream3D f={f} count={10} origin={[0, 0, -1.6]} length={32} speed={0.25} />
      </group>
    );
  }

  if (name === 'map_room') {
    const ceilY = 3.6;
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[18, 16]} /><meshToonMaterial color="#3c4456" /></mesh>
        <mesh position={[0, 0.02, 0.4]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[6.4, 3.8]} /><meshToonMaterial color="#583c48" /></mesh>
        <mesh position={[0, 0.03, 0.4]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[5.4, 2.9]} /><meshToonMaterial color="#6e4b58" /></mesh>
        <mesh position={[0, ceilY, 2]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[18, 16]} /><meshToonMaterial color="#262e42" /></mesh>
        <mesh position={[0, ceilY / 2, -2.1]}><boxGeometry args={[14, ceilY, 0.2]} /><meshToonMaterial map={mapWallTex ?? undefined} color="#ffffff" /></mesh>
        <mesh position={[-5.6, ceilY / 2, 2]}><boxGeometry args={[0.2, ceilY, 12]} /><meshToonMaterial color="#232c40" /></mesh>
        <mesh position={[5.6, ceilY / 2, 2]}><boxGeometry args={[0.2, ceilY, 12]} /><meshToonMaterial color="#232c40" /></mesh>
        <mesh position={[0, 0.52, -1.98]}><boxGeometry args={[12, 1.04, 0.06]} /><meshToonMaterial color="#5a4232" /></mesh>
        <CeilingLampVN x={0.2} z={-0.5} ceilingY={ceilY} drop={0.52} powerOn />
        <WallACUnit position={[0.4, 3.02, -1.96]} powerOn />
        <WindowWithCurtainsVN position={[2.6, 1.95, -1.96]} width={1.6} height={1.15} nightOutside />
        <WallDecorVN clockPos={[-1.8, 2.55, -1.96]} calPos={[-3.0, 1.9, -1.96]} />
        <PolyModel file="computer-bench-run-lit-87d9cf.glb" position={[-2.6, 0, -1.3]} rotation={[0, 0.35, 0]} height={1.35} />
        <PolyModel file="office-desk-021eb3.glb" position={[2.7, 0, -1.2]} rotation={[0, -0.35, 0]} height={0.82} />
        <PolyModel file="office-chair-7c9874.glb" position={[2.6, 0, -0.4]} rotation={[0, -0.6, 0]} height={0.95} />
        <BookshelfVN position={[3.9, 0, -1.6]} rotation={[0, -0.35, 0]} />
        <PolyModel file="potted-shrub-43bd21.glb" position={[-3.7, 0, -1.1]} height={0.9} />
        <PolyModel file="wooden-crate-e46521.glb" position={[-2.9, 0, 1.0]} height={0.76} />
        <MapRoute3D position={[0.6, 1.5, 0]} progress={Math.min(1, t * 1.2)} title="TUYẾN VẬN CHUYỂN" />
      </group>
    );
  }

  if (name === 'warehouse') {
    const ceilY = 3.8;
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[22, 18]} /><meshToonMaterial color="#8c7e6a" /></mesh>
        <mesh position={[0, 0.02, 0.3]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[7.2, 4.2]} /><meshToonMaterial color="#6e6456" /></mesh>
        <mesh position={[0, 0.03, 0.3]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[6.4, 0.16]} /><meshToonMaterial color="#e6b830" /></mesh>
        <mesh position={[0, ceilY, 1]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[22, 18]} /><meshToonMaterial color="#62584a" /></mesh>
        <mesh position={[0, ceilY / 2, -2.6]}><boxGeometry args={[16, ceilY, 0.2]} /><meshToonMaterial map={whWallTex ?? undefined} color="#ffffff" /></mesh>
        <CeilingLampVN x={0} z={-0.6} ceilingY={ceilY} drop={0.55} powerOn />
        <WallDecorVN clockPos={[-1.4, 2.7, -2.46]} calPos={[1.8, 2.2, -2.46]} />
        <GroceryShelvesVN position={[-2.9, 0, -2.1]} />
        <GroceryShelvesVN position={[2.9, 0, -2.1]} />
        <WaterJugStackVN position={[2.2, 0, -0.7]} />
        <PolyModel file="barrel-8d63c4.glb" position={[-2.5, 0, -0.9]} height={0.95} />
        <PolyModel file="barrel-8d63c4.glb" position={[3.1, 0, 0.7]} height={0.92} />
        <GrowingStack3D position={[0.1, 0, -0.3]} maxItems={12} progress={Math.max(0.15, 1 - t * 0.8)} color="#4DABF7" />
        <PolyModel file="wooden-crate-e46521.glb" position={[-1.4, 0, -0.9]} height={0.86} />
        <PolyModel file="wooden-crate-e46521.glb" position={[-2.6, 0, 0.9]} height={0.78} />
        <BrandMark3D position={[-1.4, 0.45, -0.45]} size={0.34} style="stencil" era="modern" />
      </group>
    );
  }

  // station_yard & hook_next
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial map={tileTex ?? undefined} color="#ffffff" /></mesh>
      <RoadMarkingsVN zCenter={3.5} curbZ={1.8} />
      <SkyWeather3D f={f} weather="golden" z={-22} yBase={10.5} seed={44} />
      <CityBackdropVN z={-13.5} night={false} />
      <TubeHouseVN position={[-15.6, 0, -5.2]} width={5.0} height={6.2} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="CÀ PHÊ PHỐ CỔ" />
      <TubeHouseVN position={[-10.6, 0, -5.2]} width={5.0} height={6.0} wallColor="#d6a584" trimColor="#9c4f34" shopName="PHỞ BÒ GIA TRUYỀN" />
      <TubeHouseVN position={[-5.4, 0, -5.2]} width={5.0} height={5.8} wallColor="#e6cf9e" trimColor="#b8733b" shopName="TRẠM TIẾP TẾ NƯỚC" />
      <TubeHouseVN position={[0.0, 0, -5.2]} width={5.0} height={6.2} wallColor="#c2d6dc" trimColor="#4a6e7a" shopName="NHÀ VĂN HÓA PHƯỜNG" />
      <TubeHouseVN position={[5.4, 0, -5.2]} width={5.0} height={5.6} wallColor="#e8ccb8" trimColor="#c86b3c" shopName="TẠP HÓA BÌNH AN" />
      <TubeHouseVN position={[10.6, 0, -5.2]} width={5.0} height={6.1} wallColor="#d8e2d0" trimColor="#2f6f73" shopName="TIỆM THUỐC TÂY" />
      <TubeHouseVN position={[15.6, 0, -5.2]} width={5.0} height={5.9} wallColor="#e6cf9e" trimColor="#b8733b" shopName="TIỆM BÁNH MÌ" />
      <WaterJugStackVN position={[2.6, 0, -2.0]} />
      <TraDaStallVN position={[-3.8, 0, -2.0]} />
      <VendorCartVN position={[5.2, 0, 2.4]} rotation={[0, -0.4, 0]} />
      <PolyModel file="rental-scooter-031ee2.glb" position={[-2.8, 0, 2.3]} rotation={[0, 0.5, 0]} height={1.12} />
      <PolyModel file="wooden-crate-e46521.glb" position={[-1.8, 0, -1.5]} height={0.78} />
      <PolyModel file="potted-shrub-43bd21.glb" position={[1.9, 0, -1.6]} height={0.92} />
      <PolyModel file="park-bench-3059dc.glb" position={[4.5, 0, -2.4]} height={0.85} />
      <PolyModel file="street-lamp-29f365.glb" position={[-2.2, 0, -2.8]} height={4.2} />
      <PolyModel file="oak-tree-50ee7c.glb" position={[-6.8, 0, -2.6]} height={4.3} />
      <PolyModel file="oak-tree-50ee7c.glb" position={[7.4, 0, -2.6]} height={4.2} />
    </group>
  );
};

export const SetAfter: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = () => null;
