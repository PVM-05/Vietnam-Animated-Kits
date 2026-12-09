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
  type ContextShopSpec,
} from '../../engine/kits/vn_props';
import * as THREE from 'three';
import {M} from '../../engine/core/motion_helpers';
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

const PALO_ALTO_1969_SHOPS: ContextShopSpec[] = [
  {shopName: 'PALO ALTO BANK', signBg: '#1d3557', signFg: '#f1faee', awning: '#2b4c7e', vSign: 'BANK'},
  {shopName: 'STANFORD BOOKS', signBg: '#5c3317', signFg: '#ffe8a3', awning: '#7a4420', vSign: 'BOOKS'},
  {shopName: 'MAIN ST COFFEE', signBg: '#1f5e4b', signFg: '#ffd43b', awning: '#2a7860', vSign: 'COFFEE'},
  {shopName: 'CITY PHARMACY', signBg: '#7a1c1c', signFg: '#ffffff', awning: '#9e2a2b'},
];

const _crackTexCache: {tex: THREE.CanvasTexture | null} = {tex: null};
/** Canvas2D jagged dark shattered window hole + white radial spiderweb cracks. */
function getBrokenWindowTex(): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  if (_crackTexCache.tex) return _crackTexCache.tex;
  const c = document.createElement('canvas');
  c.width = 256;
  c.height = 160;
  const ctx = c.getContext('2d')!;
  ctx.clearRect(0, 0, 256, 160);
  // Jagged dark interior hole in the shattered side window
  ctx.fillStyle = '#0d111a';
  ctx.beginPath();
  ctx.moveTo(42, 34); ctx.lineTo(106, 22); ctx.lineTo(164, 38); ctx.lineTo(212, 26);
  ctx.lineTo(222, 86); ctx.lineTo(188, 134); ctx.lineTo(126, 122); ctx.lineTo(66, 138);
  ctx.lineTo(34, 92);
  ctx.closePath();
  ctx.fill();
  // Crisp white/cyan jagged glass edges & spiderweb cracks radiating outward
  ctx.strokeStyle = '#e7f5ff';
  ctx.lineWidth = 4;
  ctx.stroke();
  ctx.lineWidth = 2.5;
  const rays = [
    [128, 76, 12, 14], [128, 76, 246, 18], [128, 76, 244, 146], [128, 76, 16, 148],
    [128, 76, 124, 4], [128, 76, 138, 156], [128, 76, 4, 82], [128, 76, 252, 78],
  ];
  rays.forEach(([x1, y1, x2, y2]) => {
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo((x1 + x2) / 2 + 8, (y1 + y2) / 2 - 5);
    ctx.lineTo(x2, y2);
    ctx.stroke();
  });
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  _crackTexCache.tex = tex;
  return tex;
}

/**
 * 4-beat physical sledgehammer smash (anticipation -> fast swing -> exact-frame glass impact -> recoil)
 * plus 24 sharp flat glass shards tumbling onto the asphalt with gravity!
 */
const SledgehammerSmash3D: React.FC<{
  f: number;
  impactF: number;
  carPos: [number, number, number];
  showHammer: boolean;
}> = ({f, impactF, carPos, showHammer}) => {
  const dt = (f - impactF) / 30; // seconds relative to exact impact frame
  const smashed = f >= impactF;
  const crackTex = React.useMemo(() => getBrokenWindowTex(), []);

  // Hammer swing angle: wind-up (+0.85 rad back-left) -> fast clockwise strike (-1.18 rad right into front side window!) -> recoil
  let swingZ = 0.25;
  if (dt < -0.55) {
    swingZ = 0.25;
  } else if (dt < -0.14) {
    // Anticipation wind-up back-left
    const u = (dt + 0.55) / 0.41;
    swingZ = 0.25 + M.smooth(u) * 0.75;
  } else if (dt < 0) {
    // Fast clockwise strike straight into the car window (4 frames!)
    const u = (dt + 0.14) / 0.14;
    swingZ = 1.0 - M.easeIn(u) * 2.18;
  } else if (dt < 0.35) {
    // Impact recoil bounce back
    const u = dt / 0.35;
    swingZ = -1.18 + M.easeOut(u) * 0.42;
  } else {
    swingZ = -0.76;
  }

  // 24 deterministic sharp flat glass shards bursting outward and landing on the asphalt
  const shards = React.useMemo(
    () =>
      Array.from({length: 24}, (_, i) => {
        const ang = (i / 24) * Math.PI * 2 + (i % 3) * 0.18;
        return {
          vx: Math.cos(ang) * (0.95 + (i % 5) * 0.38),
          vy: 1.5 + (i % 4) * 0.55,
          vz: 1.0 + (i % 3) * 0.5,
          rx: 5 + (i % 6) * 2.1,
          ry: 4 + (i % 5) * 1.9,
          sz: 0.055 + (i % 4) * 0.025,
        };
      }),
    [],
  );

  const hitX = carPos[0] + 0.36;
  const hitY = 1.12;
  const hitZ = carPos[2] + 0.86;

  return (
    <group>
      {/* 3D Sledgehammer held right at Professor's right hand & swung clockwise into the side window */}
      {showHammer && (
        <group position={[carPos[0] - 0.44, 0.82, carPos[2] + 0.96]} rotation={[0.08, -0.15, swingZ]}>
          {/* Long wooden handle */}
          <mesh position={[0, 0.44, 0]} castShadow>
            <cylinderGeometry args={[0.03, 0.036, 0.92, 8]} />
            <meshToonMaterial color="#9c6234" />
          </mesh>
          {/* Heavy dark-iron sledgehammer head */}
          <mesh position={[0, 0.88, 0]} castShadow>
            <boxGeometry args={[0.36, 0.16, 0.16]} />
            <meshToonMaterial color="#343a40" />
          </mesh>
          {/* Polished steel striking faces */}
          <mesh position={[0.185, 0.88, 0]}><boxGeometry args={[0.022, 0.15, 0.15]} /><meshToonMaterial color="#dee2e6" /></mesh>
          <mesh position={[-0.185, 0.88, 0]}><boxGeometry args={[0.022, 0.15, 0.15]} /><meshToonMaterial color="#dee2e6" /></mesh>
        </group>
      )}

      {/* Visible jagged dark broken-glass hole + spiderweb cracks flush on the OUTER side window */}
      {smashed && crackTex && (
        <mesh position={[hitX, hitY, hitZ]}>
          <planeGeometry args={[0.88, 0.48]} />
          <meshBasicMaterial map={crackTex} transparent depthWrite={false} />
        </mesh>
      )}

      {/* Impact bright white star burst right at glass contact */}
      {dt >= 0 && dt < 0.12 && (
        <mesh position={[hitX, hitY, hitZ + 0.06]} scale={[1.35 - dt * 8, 1.35 - dt * 8, 1]}>
          <octahedronGeometry args={[0.26, 0]} />
          <meshBasicMaterial color="#ffffff" />
        </mesh>
      )}

      {/* 24 sharp flat glass shards flying out and landing on asphalt (y >= 0.03) */}
      {smashed && dt >= 0 && (
        <group>
          {shards.map((s, i) => {
            const simT = Math.min(dt, 1.6);
            const rawY = hitY + s.vy * simT - 4.9 * simT * simT;
            const grounded = rawY <= 0.03;
            const y = grounded ? 0.03 : rawY;
            const groundT = grounded ? Math.min(simT, (s.vy + Math.sqrt(s.vy * s.vy + 4 * 4.9 * (hitY - 0.03))) / (2 * 4.9)) : simT;
            const x = hitX + s.vx * groundT;
            const z = hitZ + 0.05 + s.vz * groundT;
            return (
              <mesh
                key={i}
                position={[x, y, z]}
                rotation={[grounded ? Math.PI / 2 : groundT * s.rx, groundT * s.ry, i]}
              >
                <boxGeometry args={[s.sz * 1.5, s.sz * 0.9, 0.014]} />
                <meshBasicMaterial color={i % 3 === 0 ? '#ffffff' : '#a5d8ff'} />
              </mesh>
            );
          })}
        </group>
      )}
    </group>
  );
};

/**
 * Literal 3D car vandalism & tire-stripping chaos for b05_crowd_loot:
 * - Multiple 3D crowbars/hammers swinging into the car body with impact sparks
 * - Detached 3D car tire rolling away across the street + 2nd tire carried off by fleeing looter
 * - Propped/bent hood + rising 3D gray smoke puffs + shattered rear & front side windows!
 */
const CarVandalismChaos3D: React.FC<{f: number; t: number; carPos: [number, number, number]}> = ({f, t, carPos}) => {
  const crackTex = React.useMemo(() => getBrokenWindowTex(), []);
  // Swinging crowbar / bat 1 (left side) & hammer 2 (right side)
  const swing1 = Math.sin(f * 0.45) * 0.95 - 0.55;
  const swing2 = Math.cos(f * 0.52) * 0.9 + 0.45;
  const swing3 = Math.sin(f * 0.38 + 1.4) * 0.85 - 0.4;

  // Detached tire 1 rolling out to the left-front
  const rollX = carPos[0] - 0.85 - t * 2.1;
  const rollZ = carPos[2] + 0.95 + t * 0.35;
  const rollRot = t * 11.0;

  // Detached tire 2 carried at waist height (y=0.52) so looter's face stays 100% visible!
  const carryX = 1.45 - t * 0.65 + (t > 0.45 ? (t - 0.45) * 2.8 : 0);
  const carryY = 0.52 + Math.abs(Math.sin(f * 0.35)) * 0.06;

  return (
    <group>
      {/* Shattered BOTH side windows (front + rear) */}
      {crackTex && (
        <>
          <mesh position={[carPos[0] + 0.36, 1.12, carPos[2] + 0.86]}>
            <planeGeometry args={[0.88, 0.48]} />
            <meshBasicMaterial map={crackTex} transparent depthWrite={false} />
          </mesh>
          <mesh position={[carPos[0] - 0.42, 1.12, carPos[2] + 0.86]}>
            <planeGeometry args={[0.76, 0.44]} />
            <meshBasicMaterial map={crackTex} transparent depthWrite={false} />
          </mesh>
        </>
      )}

      {/* 3 swinging 3D tools (crowbar, bat, sledgehammer) visibly bashing the car */}
      <group position={[carPos[0] - 0.95, 0.95, carPos[2] + 0.98]} rotation={[0.1, -0.2, swing1]}>
        <mesh position={[0, 0.42, 0]} castShadow><cylinderGeometry args={[0.026, 0.032, 0.86, 8]} /><meshToonMaterial color="#c85a3a" /></mesh>
        <mesh position={[0, 0.82, 0]}><boxGeometry args={[0.3, 0.14, 0.14]} /><meshToonMaterial color="#343a40" /></mesh>
      </group>
      <group position={[carPos[0] + 0.88, 0.92, carPos[2] + 0.96]} rotation={[0.12, 0.25, swing2]}>
        <mesh position={[0, 0.42, 0]} castShadow><cylinderGeometry args={[0.024, 0.036, 0.9, 8]} /><meshToonMaterial color="#8c5830" /></mesh>
        <mesh position={[0, 0.85, 0]}><boxGeometry args={[0.24, 0.08, 0.08]} /><meshToonMaterial color="#495057" /></mesh>
      </group>
      <group position={[carPos[0] + 0.1, 1.25, carPos[2] - 0.65]} rotation={[-0.2, 0, swing3]}>
        <mesh position={[0, 0.4, 0]}><cylinderGeometry args={[0.026, 0.026, 0.84, 8]} /><meshToonMaterial color="#495057" /></mesh>
        <mesh position={[0, 0.8, 0]}><boxGeometry args={[0.28, 0.12, 0.12]} /><meshToonMaterial color="#212529" /></mesh>
      </group>

      {/* Periodic bright impact sparks on car roof & hood */}
      {Math.sin(f * 0.45) > 0.78 && (
        <mesh position={[carPos[0] - 0.4, 1.22, carPos[2] + 0.88]}>
          <octahedronGeometry args={[0.22, 0]} />
          <meshBasicMaterial color="#ffe066" />
        </mesh>
      )}
      {Math.cos(f * 0.52) > 0.78 && (
        <mesh position={[carPos[0] + 0.65, 1.05, carPos[2] + 0.88]}>
          <octahedronGeometry args={[0.2, 0]} />
          <meshBasicMaterial color="#ffffff" />
        </mesh>
      )}

      {/* Bent/popped hood panel & rising 3D smoke puffs from wrecked engine */}
      <mesh position={[carPos[0] + 1.15, 1.18, carPos[2]]} rotation={[0, 0, 0.48]} castShadow>
        <boxGeometry args={[0.92, 0.07, 1.38]} />
        <meshToonMaterial color="#2563eb" />
      </mesh>
      {[0, 1, 2, 3, 4].map((si) => {
        const phase = ((t * 1.4 + si * 0.22) % 1);
        const sy = 1.15 + phase * 1.65;
        const sr = 0.16 + phase * 0.28;
        return (
          <mesh key={si} position={[carPos[0] + 1.1 + Math.sin(f * 0.1 + si) * 0.18, sy, carPos[2] + (si - 2) * 0.08]}>
            <dodecahedronGeometry args={[sr, 0]} />
            <meshToonMaterial color={si % 2 === 0 ? '#6c757d' : '#adb5bd'} transparent opacity={1 - phase * 0.8} />
          </mesh>
        );
      })}

      {/* Detached 3D car tire #1 rolling away across the street! */}
      <group position={[rollX, 0.36, rollZ]} rotation={[0, 0.25, rollRot]}>
        <mesh rotation={[Math.PI / 2, 0, 0]} castShadow>
          <cylinderGeometry args={[0.35, 0.35, 0.22, 16]} />
          <meshToonMaterial color="#212529" />
        </mesh>
        <mesh rotation={[Math.PI / 2, 0, 0]}>
          <cylinderGeometry args={[0.18, 0.18, 0.24, 12]} />
          <meshToonMaterial color="#dee2e6" />
        </mesh>
      </group>

      {/* Detached 3D car tire #2 being carried away by fleeing looter! */}
      <group position={[carryX, carryY, 0.98]} rotation={[0.2, 0.4, 0.15]}>
        <mesh rotation={[Math.PI / 2, 0, 0]} castShadow>
          <cylinderGeometry args={[0.33, 0.33, 0.2, 16]} />
          <meshToonMaterial color="#212529" />
        </mesh>
        <mesh rotation={[Math.PI / 2, 0, 0]}>
          <cylinderGeometry args={[0.16, 0.16, 0.22, 12]} />
          <meshToonMaterial color="#ced4da" />
        </mesh>
      </group>

      {/* Scattered car debris / broken bumper pieces on asphalt */}
      <mesh position={[carPos[0] - 0.2, 0.06, carPos[2] + 1.25]} rotation={[0, 0.4, 0]}>
        <boxGeometry args={[0.68, 0.1, 0.18]} />
        <meshToonMaterial color="#ced4da" />
      </mesh>
      <mesh position={[carPos[0] + 0.55, 0.05, carPos[2] + 1.38]} rotation={[0, -0.6, 0]}>
        <boxGeometry args={[0.34, 0.08, 0.24]} />
        <meshToonMaterial color="#ff922b" />
      </mesh>
    </group>
  );
};

/** Growing pile of black Vietnamese trash bags + animated tossed trash bag arc (b07_vn_alley). */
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
  // Animated parabolic trash bag being tossed onto the pile
  const tossU = (progress * 2.5) % 1;
  const tossX = -1.35 + tossU * 1.4;
  const tossY = 0.85 + Math.sin(tossU * Math.PI) * 1.15 - tossU * 0.4;
  return (
    <group position={[0.0, 0.06, -0.1]}>
      {bags.slice(0, shown).map(([x, y, z, r, col], i) => (
        <group key={i} position={[x, y, z]}>
          <mesh scale={[1.15, 0.92, 1.0]} castShadow>
            <dodecahedronGeometry args={[r, 0]} />
            <meshToonMaterial color={col} />
          </mesh>
          <mesh position={[0, r * 0.85, 0]}>
            <coneGeometry args={[r * 0.3, r * 0.4, 6]} />
            <meshToonMaterial color={col} />
          </mesh>
        </group>
      ))}
      {progress < 0.88 && (
        <mesh position={[tossX, tossY, 0.25]} rotation={[tossU * 4, tossU * 3, 0]} castShadow>
          <dodecahedronGeometry args={[0.22, 0]} />
          <meshToonMaterial color="#1f4e79" />
        </mesh>
      )}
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
  // Exact word-synced glass smash frames: b01_hook "đập" = 4.47s (f=134), b04_smash_turn "đập" = 22.83s (f=685)
  const impactF = name === 'b01_hook' ? 134 : name === 'b04_smash_turn' ? 685 : -999;
  const dtImpact = impactF > 0 ? (f - impactF) / 30 : 99;
  const carRecoil = dtImpact >= 0 && dtImpact < 0.45 ? Math.sin(dtImpact * 36) * Math.exp(-dtImpact * 8) * 0.09 : 0;
  const showHammer = name === 'b01_hook' || name === 'b04_smash_turn';
  const showBroken = name === 'b05_crowd_loot' || showHammer;
  const effectiveImpactF = name === 'b05_crowd_loot' ? f - 60 : impactF;

  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[70, 44]} /><meshToonMaterial color="#4f5562" /></mesh>
      <mesh position={[0, 0.06, -3.5]}><boxGeometry args={[60, 0.12, 3.2]} /><meshToonMaterial color="#d4cbb8" /></mesh>
      <mesh position={[0, 0.06, 3.2]}><boxGeometry args={[60, 0.12, 3.2]} /><meshToonMaterial color="#d4cbb8" /></mesh>
      <RoadMarkingsVN zCenter={-0.2} curbZ={-1.95} />
      <SkyWeather3D f={f} weather="sunny" z={-22} yBase={10.8} seed={19} />
      <AmbientLife3D f={f} preset="day" birds seed={19} />
      <CityBackdropVN z={-14.5} night={false} context="trung_tam" />
      <StreetRowVN
        context="trung_tam"
        seed={1969}
        z={-6.2}
        startX={-22}
        endX={22}
        night={false}
        powerOn
        customShops={PALO_ALTO_1969_SHOPS}
      />
      <TreeVN position={[-5.4, 0.12, -2.9]} species="canopy" seed={2} height={4.4} />
      <TreeVN position={[5.6, 0.12, -2.9]} species="canopy" seed={5} height={4.3} />
      <PolyModel file="street-lamp-29f365.glb" position={[-2.4, 0.12, -2.6]} height={4.2} />
      <PolyModel file="street-lamp-29f365.glb" position={[2.8, 0.12, -2.6]} height={4.2} />
      <PolyModel file="park-bench-3059dc.glb" position={[-3.2, 0.12, -2.9]} height={0.85} />
      <PolyModel file="metal-trash-can-f57043.glb" position={[3.6, 0.12, -2.8]} height={0.85} />
      {/* Hero experimental 1969 car with realistic physical recoil on hammer impact */}
      <group
        position={[0.45, 0, -0.35]}
        rotation={[carRecoil, Math.PI / 2, name === 'b05_crowd_loot' ? Math.sin(f * 0.5) * 0.08 : carRecoil * 0.8]}
      >
        <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[0, 0, 0]} height={1.48} />
      </group>
      {showHammer && (
        <SledgehammerSmash3D
          f={f}
          impactF={effectiveImpactF}
          carPos={[0.45, 0, -0.35]}
          showHammer={showHammer}
        />
      )}
      {name === 'b05_crowd_loot' && (
        <CarVandalismChaos3D f={f} t={t} carPos={[0.45, 0, -0.35]} />
      )}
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
