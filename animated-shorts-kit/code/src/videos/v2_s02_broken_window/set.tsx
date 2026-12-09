// Rich 3D Set for v2_s02_broken_window — showcases StreetRowVN (trung_tam & khu_dan_cu), AlleyGapVN,
// SkyWeather3D, AmbientLife3D, Newspaper3D, CrowdStat3D & DominoChain3D!
import React from 'react';
import {shotAt} from '../../engine/core/clock';
import {PolyModel} from '../../engine/kits/PolyModel';
import {
  StreetRowVN,
  AlleyGapVN,
  CityBackdropVN,
  TreeVN,
  RoadMarkingsVN,
  ElectricPoleVN,
  OverheadWiresVN,
  TraDaStallVN,
  VendorCartVN,
  MovingTrafficVN,
  CeilingLampVN,
  BookshelfVN,
  WallDecorVN,
  WindowWithCurtainsVN,
  WallACUnit,
  LandscapeArtVN,
  makeFacadeTex,
  makeInteriorWallTex,
} from '../../engine/kits/vn_props';
import {Newspaper3D, CrowdStat3D, DominoChain3D} from '../../engine/kits/story_cards';
import {SkyWeather3D} from '../../engine/fx/SkyWeather3D';
import {AmbientLife3D} from '../../engine/fx/AmbientLife3D';
import {BrandMark3D} from '../../engine/fx/BrandMark3D';
import type {StoryHudSpec} from '../../engine/fx/StoryHUD';
import type {TransitionCue} from '../../engine/fx/Transitions';
import {SHOT_REAL as R} from './timeline';
import type {Stage} from './stage';

export const AUDIO = {
  voice: 'v2_s02_broken_window/voice.wav',
  bed: 'v2_s02_broken_window/bed.wav',
};

export const HUD: StoryHudSpec = {
  kind: 'history_year',
  year: '1969',
  place: 'PALO ALTO · STANFORD',
};

export const TRANSITIONS: TransitionCue[] = [
  {t: Math.max(0.1, (R.b03_newspaper ?? 10) - 0.15), dur: 0.25, kind: 'wipe'},
  {t: Math.max(0.1, (R.b06_domino ?? 22) - 0.15), dur: 0.25, kind: 'wipe'},
  {t: Math.max(0.1, (R.b07_vn_alley ?? 28) - 0.15), dur: 0.3, kind: 'time_skip'},
];

export const useSetData = () => null;

/** Shattered glass shards bursting from the car window on smash beats. */
const GlassBurst: React.FC<{t: number; active: boolean}> = ({t, active}) => {
  if (!active) return null;
  const burst = Math.min(1, Math.max(0, t * 2.2));
  const shards = [
    [-0.25, 0.35, 0.2], [0.18, 0.42, 0.32], [-0.1, 0.55, 0.15],
    [0.32, 0.22, 0.28], [-0.36, 0.18, 0.36], [0.08, 0.3, 0.42],
  ];
  return (
    <group position={[0.15, 0.98, 0.55]}>
      {shards.map(([vx, vy, vz], i) => (
        <mesh
          key={i}
          position={[vx * burst * 1.4, vy * burst * 1.1 - burst * burst * 0.45, vz * burst * 1.3]}
          rotation={[burst * 4 + i, burst * 3, i]}
        >
          <octahedronGeometry args={[0.075, 0]} />
          <meshBasicMaterial color="#c5ebff" />
        </mesh>
      ))}
    </group>
  );
};

/** Growing pile of black Vietnamese trash bags at the alley entrance (b07_vn_alley). */
const TrashBagPile: React.FC<{progress: number}> = ({progress}) => {
  const bags: Array<[number, number, number, number, string]> = [
    [0.0, 0.22, 0.0, 0.28, '#212529'],
    [-0.36, 0.2, 0.12, 0.25, '#2b303a'],
    [0.35, 0.21, 0.08, 0.26, '#1f4e79'],
    [-0.18, 0.48, -0.05, 0.24, '#212529'],
    [0.2, 0.46, 0.04, 0.23, '#c83e2b'],
    [0.02, 0.72, -0.02, 0.22, '#2b303a'],
    [-0.58, 0.18, -0.1, 0.22, '#343a40'],
    [0.58, 0.19, -0.08, 0.23, '#212529'],
  ];
  const shown = Math.max(1, Math.min(bags.length, Math.ceil(progress * bags.length)));
  return (
    <group position={[0.0, 0.06, -0.1]}>
      {bags.slice(0, shown).map(([x, y, z, r, col], i) => (
        <group key={i} position={[x, y, z]}>
          <mesh scale={[1.15, 0.92, 1.0]} castShadow>
            <dodecahedronGeometry args={[r, 0]} />
            <meshToonMaterial color={col} />
          </mesh>
          {/* Tied top knot */}
          <mesh position={[0, r * 0.85, 0]}>
            <coneGeometry args={[r * 0.3, r * 0.4, 6]} />
            <meshToonMaterial color={col} />
          </mesh>
        </group>
      ))}
    </group>
  );
};

export const SetBefore: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = ({f}) => {
  const {name, t} = shotAt(f);
  const deskWallTex = React.useMemo(() => makeInteriorWallTex('old_yellow_plaster', '#3d332a'), []);
  const psychWallTex = React.useMemo(() => makeInteriorWallTex('office_panel', '#2b3952'), []);
  const floorTileTex = React.useMemo(() => makeFacadeTex('tiled_ground', '#8c6a4e', '#634732'), []);

  // 1. Archive desk for Newspaper3D (b03_newspaper)
  if (name === 'b03_newspaper') {
    const ceilY = 3.8;
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[16, 14]} /><meshToonMaterial color="#4a392c" /></mesh>
        <mesh position={[0, ceilY, 0]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[16, 14]} /><meshToonMaterial color="#2e261f" /></mesh>
        <mesh position={[0, ceilY / 2, -2.6]}><boxGeometry args={[14, ceilY, 0.2]} /><meshToonMaterial map={deskWallTex ?? undefined} color="#ffffff" /></mesh>
        <CeilingLampVN x={0.2} z={0.1} ceilingY={ceilY} drop={0.62} powerOn />
        <BookshelfVN position={[2.2, 0, -2.0]} rotation={[0, -0.25, 0]} />
        <WallDecorVN clockPos={[-1.4, 2.55, -2.45]} calPos={[1.3, 2.1, -2.45]} />
        <AmbientLife3D f={f} preset="indoor_warm" birds={false} dustMotes seed={33} />
        <Newspaper3D
          position={[0.2, 1.15, 0.1]}
          rotation={[0.42, -0.06, 0]}
          masthead="NHẬT BÁO STANFORD · 1969"
          date="THÍ NGHIỆM TÂM LÝ XÃ HỘI"
          headline="7 NGÀY NGUYÊN VẸN"
          subhead="Xe ở khu giàu không vết xước — xe ở Bronx tan hoang sau 24 giờ"
          progress={t}
          scale={0.78}
        />
      </group>
    );
  }

  // 2. Psychology studio for DominoChain3D (b06_domino — rich wall & textured floor so flat_patch <= 12%)
  if (name === 'b06_domino') {
    const ceilY = 3.8;
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
          <planeGeometry args={[18, 16]} />
          <meshToonMaterial map={floorTileTex ?? undefined} color="#d8c8b4" />
        </mesh>
        {/* Layered warm studio rug breaking up lower floor */}
        <mesh position={[0.1, 0.02, 1.5]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[5.8, 4.8]} /><meshToonMaterial color="#7a4e3e" /></mesh>
        <mesh position={[0.1, 0.03, 1.5]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[4.6, 3.6]} /><meshToonMaterial color="#9c6850" /></mesh>
        <mesh position={[0.1, 0.035, 1.5]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[3.4, 2.2]} /><meshToonMaterial color="#c48a62" /></mesh>
        <mesh position={[0, ceilY, 0]} rotation={[Math.PI / 2, 0, 0]}><planeGeometry args={[18, 16]} /><meshToonMaterial color="#252e40" /></mesh>
        <mesh position={[0, ceilY / 2, -2.5]}><boxGeometry args={[16, ceilY, 0.2]} /><meshToonMaterial map={psychWallTex ?? undefined} color="#ffffff" /></mesh>
        {/* Wooden wainscot dado rail */}
        <mesh position={[0, 0.58, -2.36]}><boxGeometry args={[14, 1.16, 0.06]} /><meshToonMaterial color="#6e4a32" /></mesh>
        <CeilingLampVN x={0} z={-0.3} ceilingY={ceilY} drop={0.55} powerOn />
        <WallACUnit position={[0.1, 3.12, -2.34]} powerOn />
        <WindowWithCurtainsVN position={[1.45, 2.05, -2.34]} width={1.55} height={1.15} nightOutside={false} />
        <LandscapeArtVN position={[-0.25, 2.1, -2.34]} />
        <WallDecorVN clockPos={[-1.4, 2.6, -2.34]} calPos={[-2.1, 1.95, -2.34]} />
        <BookshelfVN position={[-2.4, 0, -1.95]} rotation={[0, 0.2, 0]} />
        <PolyModel file="potted-shrub-43bd21.glb" position={[2.2, 0, -1.7]} height={0.95} />
        <PolyModel file="wooden-crate-e46521.glb" position={[1.95, 0, 1.2]} height={0.78} />
        <PolyModel file="office-chair-7c9874.glb" position={[-1.45, 0, 1.45]} rotation={[0, 0.7, 0]} height={0.92} />
        <BrandMark3D position={[1.95, 0.4, 1.62]} size={0.3} style="stencil" era="modern" />
        {/* Wooden display table supporting DominoChain3D */}
        <mesh position={[0.35, 0.48, 0.1]} castShadow><boxGeometry args={[4.2, 0.1, 0.92]} /><meshToonMaterial color="#7a4e2e" /></mesh>
        <mesh position={[-1.45, 0.24, 0.1]}><boxGeometry args={[0.12, 0.48, 0.76]} /><meshToonMaterial color="#5c3a21" /></mesh>
        <mesh position={[2.15, 0.24, 0.1]}><boxGeometry args={[0.12, 0.48, 0.76]} /><meshToonMaterial color="#5c3a21" /></mesh>
        <AmbientLife3D f={f} preset="indoor_cool" birds={false} dustMotes seed={66} />
        <DominoChain3D position={[0.35, 0.55, 0.1]} count={11} spacing={0.34} progress={t} scale={0.95} />
      </group>
    );
  }

  // 3. Vietnamese neighborhood alley (b07_vn_alley & b08_outro)
  if (name === 'b07_vn_alley' || name === 'b08_outro') {
    const isDirty = name === 'b07_vn_alley';
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[70, 44]} /><meshToonMaterial color="#585d68" /></mesh>
        <mesh position={[0, 0.06, -3.5]}><boxGeometry args={[60, 0.12, 3.2]} /><meshToonMaterial color="#cfc4ae" /></mesh>
        <mesh position={[0, 0.06, 3.2]}><boxGeometry args={[60, 0.12, 3.2]} /><meshToonMaterial color="#cfc4ae" /></mesh>
        <RoadMarkingsVN zCenter={-0.2} curbZ={-1.95} />
        <OverheadWiresVN y={4.6} z={-2.8} span={28} />
        <SkyWeather3D f={f} weather={isDirty ? 'golden' : 'sunny'} z={-22} yBase={10.5} seed={72} />
        <AmbientLife3D f={f} preset={isDirty ? 'golden' : 'day'} birds seed={72} />
        <CityBackdropVN z={-14.5} night={false} context="khu_dan_cu" />
        {/* Hero Vietnamese Alley NGO 42 centered behind characters, flanked edge-to-edge by StreetRowVN */}
        <AlleyGapVN position={[0, 0, -5.8]} width={3.0} alleyName="NGÕ 42" night={false} />
        <StreetRowVN
          context="khu_dan_cu"
          seed={420}
          z={-6.0}
          startX={-22}
          endX={22}
          excludeXRange={[-1.65, 1.65]}
          night={false}
          powerOn
        />
        <ElectricPoleVN position={[-3.4, 0.12, -2.7]} height={5.2} />
        <ElectricPoleVN position={[3.8, 0.12, -2.7]} height={5.2} />
        <TreeVN position={[-5.2, 0.12, -2.9]} species="bang" seed={4} height={4.3} />
        <TreeVN position={[5.6, 0.12, -2.9]} species="canopy" seed={8} height={4.2} />
        <TraDaStallVN position={[-2.6, 0.12, -2.6]} />
        <VendorCartVN position={[2.8, 0.12, -2.5]} rotation={[0, -0.35, 0]} />
        <PolyModel file="metal-trash-can-f57043.glb" position={[1.55, 0.12, -2.5]} height={0.85} />
        <PolyModel file="rental-scooter-031ee2.glb" position={[-1.9, 0.12, -2.4]} rotation={[0, 0.4, 0]} height={1.12} />
        <MovingTrafficVN f={f} context="khu_dan_cu" zNear={1.8} zFar={3.6} density="low" />
        {isDirty && <TrashBagPile progress={t} />}
      </group>
    );
  }

  // 4. Affluent Palo Alto 1969 avenue (b01_hook, b02_experiment, b04_smash_turn, b05_crowd_loot)
  const isBroken = name === 'b01_hook' || name === 'b04_smash_turn' || name === 'b05_crowd_loot';
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[70, 44]} /><meshToonMaterial color="#4f5562" /></mesh>
      <mesh position={[0, 0.06, -3.5]}><boxGeometry args={[60, 0.12, 3.2]} /><meshToonMaterial color="#d4cbb8" /></mesh>
      <mesh position={[0, 0.06, 3.2]}><boxGeometry args={[60, 0.12, 3.2]} /><meshToonMaterial color="#d4cbb8" /></mesh>
      <RoadMarkingsVN zCenter={-0.2} curbZ={-1.95} />
      <SkyWeather3D f={f} weather="sunny" z={-22} yBase={10.8} seed={19} />
      <AmbientLife3D f={f} preset="day" birds seed={19} />
      <CityBackdropVN z={-14.5} night={false} context="trung_tam" />
      <StreetRowVN context="trung_tam" seed={1969} z={-6.2} startX={-22} endX={22} night={false} powerOn />
      <TreeVN position={[-5.4, 0.12, -2.9]} species="canopy" seed={2} height={4.4} />
      <TreeVN position={[5.6, 0.12, -2.9]} species="canopy" seed={5} height={4.3} />
      <PolyModel file="street-lamp-29f365.glb" position={[-2.4, 0.12, -2.6]} height={4.2} />
      <PolyModel file="street-lamp-29f365.glb" position={[2.8, 0.12, -2.6]} height={4.2} />
      <PolyModel file="park-bench-3059dc.glb" position={[-3.2, 0.12, -2.9]} height={0.85} />
      <PolyModel file="metal-trash-can-f57043.glb" position={[3.6, 0.12, -2.8]} height={0.85} />
      {/* Hero experimental 1969 car placed cleanly behind foreground professor */}
      <group
        position={[0.45, 0, -0.35]}
        rotation={[0, Math.PI / 2, name === 'b05_crowd_loot' ? Math.sin(f * 0.5) * 0.08 : 0]}
      >
        <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[0, 0, 0]} height={1.48} />
      </group>
      <GlassBurst t={t} active={isBroken} />
      {name === 'b02_experiment' && <MovingTrafficVN f={f} context="trung_tam" zNear={2.0} zFar={3.8} density="low" />}
      {name === 'b05_crowd_loot' && (
        <CrowdStat3D
          position={[0, 2.25, -1.6]}
          rows={3}
          cols={10}
          highlightRatio={0.83}
          header="24 GIỜ · TAN HOANG"
          sublabel="NGƯỜI QUA ĐƯỜNG HÙA THEO"
          progress={t}
          scale={0.78}
        />
      )}
    </group>
  );
};

export const SetAfter: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = () => null;
