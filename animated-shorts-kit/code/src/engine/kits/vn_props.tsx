// Shared rich Vietnamese 3D household & street props for PVM (reusable across all VN videos)
// Everything styled in flat-toon low-poly PVM aesthetic with interactive powerOn states.
import React from 'react';

/** Ceiling lamp firmly mounted to ceilingY (never floating in mid-air). */
export const CeilingLampVN: React.FC<{x?: number; z?: number; ceilingY: number; drop?: number; powerOn: boolean}> = ({
  x = 0, z = 0, ceilingY, drop = 0.72, powerOn,
}) => {
  const bulbY = ceilingY - drop;
  return (
    <group position={[x, 0, z]}>
      {/* Ceiling canopy mount flush with ceiling */}
      <mesh position={[0, ceilingY - 0.03, 0]}>
        <cylinderGeometry args={[0.14, 0.16, 0.06, 12]} />
        <meshToonMaterial color="#3b3530" />
      </mesh>
      {/* Cord flush from canopy down to shade */}
      <mesh position={[0, ceilingY - drop / 2, 0]}>
        <cylinderGeometry args={[0.018, 0.018, drop, 8]} />
        <meshBasicMaterial color="#241726" />
      </mesh>
      {/* Lampshade cone */}
      <mesh position={[0, bulbY + 0.08, 0]}>
        <coneGeometry args={[0.28, 0.2, 14, 1, true]} />
        <meshToonMaterial color={powerOn ? '#f2b234' : '#3d4254'} side={2} />
      </mesh>
      {/* Bulb */}
      <mesh position={[0, bulbY - 0.02, 0]}>
        <sphereGeometry args={[0.11, 12, 12]} />
        <meshBasicMaterial color={powerOn ? '#fff7be' : '#353848'} />
      </mesh>
      {powerOn && <pointLight position={[0, bulbY - 0.15, 0]} intensity={2.2} distance={9} color="#ffe7a8" />}
    </group>
  );
};

/** Wall-mounted Vietnamese AC unit with status LED (green ON -> off on blackout). */
export const WallACUnit: React.FC<{position: [number, number, number]; powerOn: boolean}> = ({position, powerOn}) => (
  <group position={position}>
    <mesh castShadow>
      <boxGeometry args={[1.15, 0.34, 0.24]} />
      <meshToonMaterial color={powerOn ? '#f4f2ec' : '#585e70'} />
    </mesh>
    {/* Vent louver */}
    <mesh position={[0, -0.1, 0.125]}>
      <boxGeometry args={[0.98, 0.06, 0.02]} />
      <meshToonMaterial color="#2c303a" />
    </mesh>
    {/* Power LED */}
    <mesh position={[0.42, 0.06, 0.126]}>
      <sphereGeometry args={[0.022, 8, 8]} />
      <meshBasicMaterial color={powerOn ? '#40c057' : '#1b1d26'} />
    </mesh>
  </group>
);

/** Vietnamese standing fan (quạt cây) — spins when powerOn, stops on blackout. */
export const StandingFanVN: React.FC<{position: [number, number, number]; rotation?: [number, number, number]; f: number; powerOn: boolean}> = ({
  position, rotation = [0, 0, 0], f, powerOn,
}) => (
  <group position={position} rotation={rotation}>
    {/* Base */}
    <mesh position={[0, 0.04, 0]} castShadow>
      <cylinderGeometry args={[0.22, 0.25, 0.08, 12]} />
      <meshToonMaterial color="#3b6e8c" />
    </mesh>
    {/* Pole */}
    <mesh position={[0, 0.56, 0]}>
      <cylinderGeometry args={[0.028, 0.032, 1.0, 8]} />
      <meshToonMaterial color="#d8dce4" />
    </mesh>
    {/* Motor housing */}
    <mesh position={[0, 1.08, -0.06]}>
      <cylinderGeometry args={[0.09, 0.08, 0.18, 10]} />
      <meshToonMaterial color="#3b6e8c" />
    </mesh>
    {/* Cage rim */}
    <mesh position={[0, 1.08, 0.06]}>
      <torusGeometry args={[0.26, 0.018, 8, 20]} />
      <meshToonMaterial color="#d0d4dc" />
    </mesh>
    {/* Blades */}
    <group position={[0, 1.08, 0.06]} rotation={[0, 0, powerOn ? f * 0.65 : 0.3]}>
      {[0, 2.09, 4.18].map((a) => (
        <mesh key={a} rotation={[0, 0, a]} position={[Math.cos(a) * 0.11, Math.sin(a) * 0.11, 0]}>
          <boxGeometry args={[0.2, 0.06, 0.015]} />
          <meshToonMaterial color="#4dabf7" />
        </mesh>
      ))}
    </group>
  </group>
);

/** Vietnamese wooden coffee table with tea pot, 4 cups, fruit plate & TV remote. */
export const CoffeeTableVN: React.FC<{position: [number, number, number]}> = ({position}) => (
  <group position={position}>
    {/* Top */}
    <mesh position={[0, 0.42, 0]} castShadow>
      <boxGeometry args={[1.38, 0.07, 0.72]} />
      <meshToonMaterial color="#8c5830" />
    </mesh>
    {/* Lower shelf */}
    <mesh position={[0, 0.18, 0]}>
      <boxGeometry args={[1.18, 0.04, 0.56]} />
      <meshToonMaterial color="#734522" />
    </mesh>
    {/* 4 Legs */}
    {[-0.6, 0.6].map((lx) =>
      [-0.28, 0.28].map((lz) => (
        <mesh key={`${lx}_${lz}`} position={[lx, 0.21, lz]}>
          <boxGeometry args={[0.07, 0.42, 0.07]} />
          <meshToonMaterial color="#663d1e" />
        </mesh>
      )),
    )}
    {/* Ceramic teapot */}
    <mesh position={[-0.22, 0.54, -0.04]} castShadow>
      <sphereGeometry args={[0.09, 10, 10]} />
      <meshToonMaterial color="#f4efe6" />
    </mesh>
    {/* Tea cups */}
    {[-0.04, 0.08, -0.04, 0.08].map((cx, i) => (
      <mesh key={i} position={[cx, 0.49, i < 2 ? -0.14 : 0.08]}>
        <cylinderGeometry args={[0.032, 0.026, 0.06, 8]} />
        <meshToonMaterial color="#f8f5ef" />
      </mesh>
    ))}
    {/* Fruit bowl with oranges */}
    <mesh position={[0.38, 0.49, 0.02]}>
      <cylinderGeometry args={[0.14, 0.08, 0.06, 12]} />
      <meshToonMaterial color="#2f6f73" />
    </mesh>
    <mesh position={[0.35, 0.55, 0.0]}><sphereGeometry args={[0.048, 8, 8]} /><meshToonMaterial color="#ff922b" /></mesh>
    <mesh position={[0.42, 0.55, 0.04]}><sphereGeometry args={[0.048, 8, 8]} /><meshToonMaterial color="#ff6b35" /></mesh>
    <mesh position={[0.38, 0.56, -0.05]}><sphereGeometry args={[0.045, 8, 8]} /><meshToonMaterial color="#51cf66" /></mesh>
    {/* TV Remote */}
    <mesh position={[-0.46, 0.465, 0.14]} rotation={[0, 0.3, 0]}>
      <boxGeometry args={[0.06, 0.02, 0.18]} />
      <meshToonMaterial color="#241726" />
    </mesh>
  </group>
);

/** Window with mullions, frame, and cloth curtains on both sides. */
export const WindowWithCurtainsVN: React.FC<{position: [number, number, number]; width?: number; height?: number; nightOutside?: boolean}> = ({
  position, width = 1.85, height = 1.35, nightOutside = true,
}) => (
  <group position={position}>
    {/* Outer frame */}
    <mesh>
      <boxGeometry args={[width + 0.16, height + 0.16, 0.08]} />
      <meshToonMaterial color="#7a4e2e" />
    </mesh>
    {/* Glass */}
    <mesh position={[0, 0, 0.045]}>
      <planeGeometry args={[width, height]} />
      <meshBasicMaterial color={nightOutside ? '#131a33' : '#7cc4f5'} />
    </mesh>
    {/* Mullion bars */}
    <mesh position={[0, 0, 0.06]}><boxGeometry args={[0.06, height, 0.03]} /><meshToonMaterial color="#6b4224" /></mesh>
    <mesh position={[0, 0, 0.06]}><boxGeometry args={[width, 0.06, 0.03]} /><meshToonMaterial color="#6b4224" /></mesh>
    {/* Curtain rod */}
    <mesh position={[0, height / 2 + 0.16, 0.14]} rotation={[0, 0, Math.PI / 2]}>
      <cylinderGeometry args={[0.025, 0.025, width + 0.65, 8]} />
      <meshToonMaterial color="#3b2b24" />
    </mesh>
    {/* Left & right curtains */}
    {[-1, 1].map((s) => (
      <mesh key={s} position={[s * (width / 2 + 0.14), -0.05, 0.12]} castShadow>
        <boxGeometry args={[0.34, height + 0.42, 0.08]} />
        <meshToonMaterial color="#c85a3a" />
      </mesh>
    ))}
  </group>
);

/** Vietnamese red-gold wall calendar (lịch bloc) + round wall clock. */
export const WallDecorVN: React.FC<{clockPos: [number, number, number]; calPos: [number, number, number]}> = ({clockPos, calPos}) => (
  <group>
    {/* Round wall clock */}
    <group position={clockPos}>
      <mesh rotation={[Math.PI / 2, 0, 0]}>
        <cylinderGeometry args={[0.24, 0.24, 0.05, 18]} />
        <meshToonMaterial color="#6b4224" />
      </mesh>
      <mesh position={[0, 0, 0.03]}>
        <circleGeometry args={[0.2, 18]} />
        <meshBasicMaterial color="#fdf9f6" />
      </mesh>
      <mesh position={[0, 0.05, 0.04]}><boxGeometry args={[0.02, 0.12, 0.01]} /><meshBasicMaterial color="#241726" /></mesh>
      <mesh position={[0.05, 0, 0.04]}><boxGeometry args={[0.1, 0.02, 0.01]} /><meshBasicMaterial color="#c83e2b" /></mesh>
    </group>
    {/* Red-gold Vietnamese wall calendar */}
    <group position={calPos}>
      <mesh><boxGeometry args={[0.38, 0.62, 0.04]} /><meshToonMaterial color="#c83e2b" /></mesh>
      <mesh position={[0, -0.08, 0.03]}><boxGeometry args={[0.28, 0.34, 0.03]} /><meshToonMaterial color="#fdf9f6" /></mesh>
      <mesh position={[0, 0.18, 0.03]}><boxGeometry args={[0.24, 0.1, 0.02]} /><meshToonMaterial color="#ffd43b" /></mesh>
    </group>
  </group>
);

/** Vietnamese plastic stool (ghế nhựa đỏ/xanh) — iconic sidewalk & grocery detail. */
export const PlasticStoolVN: React.FC<{position: [number, number, number]; color?: string}> = ({position, color = '#d03e2f'}) => (
  <group position={position}>
    <mesh position={[0, 0.36, 0]} castShadow>
      <boxGeometry args={[0.32, 0.05, 0.32]} />
      <meshToonMaterial color={color} />
    </mesh>
    {[-0.12, 0.12].map((lx) =>
      [-0.12, 0.12].map((lz) => (
        <mesh key={`${lx}_${lz}`} position={[lx, 0.18, lz]}>
          <boxGeometry args={[0.045, 0.36, 0.045]} />
          <meshToonMaterial color={color} />
        </mesh>
      )),
    )}
  </group>
);

/** Vietnamese electric utility pole with crossbar & transformers. */
export const ElectricPoleVN: React.FC<{position: [number, number, number]; height?: number}> = ({position, height = 5.4}) => (
  <group position={position}>
    <mesh position={[0, height / 2, 0]} castShadow>
      <cylinderGeometry args={[0.1, 0.14, height, 8]} />
      <meshToonMaterial color="#8c8a86" />
    </mesh>
    <mesh position={[0, height - 0.5, 0]}>
      <boxGeometry args={[1.35, 0.09, 0.09]} />
      <meshToonMaterial color="#50545e" />
    </mesh>
    <mesh position={[0, height - 1.1, 0]}>
      <boxGeometry args={[1.05, 0.08, 0.08]} />
      <meshToonMaterial color="#50545e" />
    </mesh>
    {/* Transformer box */}
    <mesh position={[0.28, height - 1.65, 0]}>
      <boxGeometry args={[0.42, 0.56, 0.36]} />
      <meshToonMaterial color="#6e7682" />
    </mesh>
  </group>
);

/** Striped Vietnamese shop awning (mái hiên di động). */
export const StripedAwningVN: React.FC<{position: [number, number, number]; width?: number; colorA?: string; colorB?: string}> = ({
  position, width = 5.8, colorA = '#d03e2f', colorB = '#fdf9f6',
}) => {
  const stripes = 8;
  const sw = width / stripes;
  return (
    <group position={position} rotation={[0.32, 0, 0]}>
      {Array.from({length: stripes}, (_, i) => (
        <mesh key={i} position={[(i - (stripes - 1) / 2) * sw, 0, 0]} castShadow>
          <boxGeometry args={[sw - 0.01, 0.07, 1.35]} />
          <meshToonMaterial color={i % 2 === 0 ? colorA : colorB} />
        </mesh>
      ))}
    </group>
  );
};

/** Grocery interior shelves packed with varied bottles, noodle cartons, and snack packs (G=2). */
export const GroceryShelvesVN: React.FC<{position: [number, number, number]}> = ({position}) => (
  <group position={position}>
    {/* Wooden side uprights */}
    {[-1.16, 1.16].map((ux) => (
      <mesh key={ux} position={[ux, 1.05, 0]}>
        <boxGeometry args={[0.07, 2.1, 0.42]} />
        <meshToonMaterial color="#8c5a32" />
      </mesh>
    ))}
    {[0.45, 1.05, 1.65].map((y, row) => (
      <group key={row} position={[0, y, 0]}>
        <mesh><boxGeometry args={[2.4, 0.06, 0.42]} /><meshToonMaterial color="#b4834c" /></mesh>
        {[-0.86, -0.44, 0, 0.44, 0.86].map((x, idx) => {
          const kind = (row + idx) % 3;
          const col = ['#ff922b', '#4dabf7', '#51cf66', '#ffd43b', '#ff6b6b'][(row * 2 + idx) % 5];
          if (kind === 0) {
            // Pair of drink bottles with necks and caps
            return (
              <group key={idx} position={[x, 0.03, 0.02]}>
                {[-0.08, 0.08].map((bx, bi) => (
                  <group key={bi} position={[bx, 0, 0]}>
                    <mesh position={[0, 0.12, 0]}><cylinderGeometry args={[0.055, 0.06, 0.24, 10]} /><meshToonMaterial color={col} /></mesh>
                    <mesh position={[0, 0.27, 0]}><cylinderGeometry args={[0.025, 0.035, 0.07, 8]} /><meshToonMaterial color="#f8f9fa" /></mesh>
                    <mesh position={[0, 0.31, 0]}><cylinderGeometry args={[0.028, 0.028, 0.03, 8]} /><meshToonMaterial color="#d03e2f" /></mesh>
                  </group>
                ))}
              </group>
            );
          }
          if (kind === 1) {
            // Instant noodle carton with tape stripe
            return (
              <group key={idx} position={[x, 0.16, 0.02]}>
                <mesh><boxGeometry args={[0.32, 0.24, 0.24]} /><meshToonMaterial color={col} /></mesh>
                <mesh position={[0, 0.02, 0.125]}><planeGeometry args={[0.24, 0.07]} /><meshBasicMaterial color="#fff9db" /></mesh>
              </group>
            );
          }
          // Cylindrical snack/milk tins
          return (
            <group key={idx} position={[x, 0.03, 0.02]}>
              <mesh position={[0, 0.14, 0]}><cylinderGeometry args={[0.095, 0.095, 0.28, 12]} /><meshToonMaterial color={col} /></mesh>
              <mesh position={[0, 0.29, 0]}><cylinderGeometry args={[0.1, 0.1, 0.03, 12]} /><meshToonMaterial color="#f1f3f5" /></mesh>
            </group>
          );
        })}
      </group>
    ))}
  </group>
);

/** Iconic Vietnamese sidewalk iced-tea stall (quán trà đá vỉa hè: low table, thermos, glasses, umbrella, stools). */
export const TraDaStallVN: React.FC<{position: [number, number, number]}> = ({position}) => (
  <group position={position}>
    {/* Low blue plastic table */}
    <mesh position={[0, 0.36, 0]} castShadow><boxGeometry args={[0.68, 0.05, 0.48]} /><meshToonMaterial color="#2f6f9a" /></mesh>
    {[-0.28, 0.28].map((lx) => [-0.18, 0.18].map((lz) => (
      <mesh key={`${lx}_${lz}`} position={[lx, 0.18, lz]}><boxGeometry args={[0.05, 0.36, 0.05]} /><meshToonMaterial color="#2f6f9a" /></mesh>
    )))}
    {/* Green iced-tea jug + red thermos + 3 cups */}
    <mesh position={[-0.18, 0.5, -0.05]}><cylinderGeometry args={[0.08, 0.08, 0.24, 10]} /><meshToonMaterial color="#40c057" /></mesh>
    <mesh position={[0.16, 0.52, -0.04]}><cylinderGeometry args={[0.065, 0.075, 0.28, 10]} /><meshToonMaterial color="#d03e2f" /></mesh>
    {[-0.04, 0.04, 0.12].map((cx, i) => (
      <mesh key={i} position={[cx, 0.43, 0.12]}><cylinderGeometry args={[0.028, 0.022, 0.09, 8]} /><meshToonMaterial color="#d8f5a2" /></mesh>
    ))}
    {/* Big colorful sidewalk umbrella */}
    <mesh position={[0.38, 1.15, -0.22]}><cylinderGeometry args={[0.025, 0.025, 2.3, 8]} /><meshToonMaterial color="#50545e" /></mesh>
    <mesh position={[0.38, 2.25, -0.22]} castShadow><coneGeometry args={[1.15, 0.35, 8]} /><meshToonMaterial color="#2f6f73" /></mesh>
    {/* Surrounding plastic stools */}
    <PlasticStoolVN position={[-0.58, 0, 0.18]} color="#d03e2f" />
    <PlasticStoolVN position={[0.05, 0, 0.46]} color="#2f6f9a" />
    <PlasticStoolVN position={[0.56, 0, 0.22]} color="#d03e2f" />
  </group>
);

/** Stack of iconic Vietnamese 20L blue purified water jugs (bình nước lọc 20L). */
export const WaterJugStackVN: React.FC<{position: [number, number, number]}> = ({position}) => (
  <group position={position}>
    {[[0, 0], [0.34, 0], [0.17, 0.3]].map(([x, z], i) => (
      <group key={i} position={[x, 0, z]}>
        <mesh position={[0, 0.24, 0]} castShadow><cylinderGeometry args={[0.14, 0.14, 0.46, 12]} /><meshToonMaterial color="#4dabf7" /></mesh>
        <mesh position={[0, 0.5, 0]}><cylinderGeometry args={[0.05, 0.12, 0.09, 10]} /><meshToonMaterial color="#74c0fc" /></mesh>
        <mesh position={[0, 0.56, 0]}><cylinderGeometry args={[0.052, 0.052, 0.04, 10]} /><meshToonMaterial color="#1c7ed6" /></mesh>
      </group>
    ))}
  </group>
);

/** Vietnamese road markings: white dashed centerline, yellow/black painted curb, crosswalk stripes & manhole cover. */
export const RoadMarkingsVN: React.FC<{zCenter: number; curbZ: number; length?: number}> = ({zCenter, curbZ, length = 44}) => (
  <group>
    {/* Dashed white center line */}
    {Array.from({length: 11}, (_, i) => {
      const x = (i - 5) * (length / 11);
      return (
        <mesh key={i} position={[x, 0.055, zCenter]} rotation={[-Math.PI / 2, 0, 0]}>
          <planeGeometry args={[2.2, 0.16]} />
          <meshBasicMaterial color="#f1ede4" />
        </mesh>
      );
    })}
    {/* Yellow-black alternating Vietnamese curb blocks */}
    {Array.from({length: 28}, (_, i) => {
      const x = (i - 13.5) * 1.1;
      return (
        <mesh key={i} position={[x, 0.07, curbZ]}>
          <boxGeometry args={[1.08, 0.14, 0.18]} />
          <meshToonMaterial color={i % 2 === 0 ? '#f2b234' : '#2c2c34'} />
        </mesh>
      );
    })}
    {/* Storm drain grate */}
    <mesh position={[-2.2, 0.055, curbZ + 0.45]} rotation={[-Math.PI / 2, 0, 0]}>
      <planeGeometry args={[0.68, 0.44]} />
      <meshToonMaterial color="#363a42" />
    </mesh>
    {/* Green public sidewalk trash bin */}
    <group position={[5.1, 0, curbZ - 0.35]}>
      <mesh position={[0, 0.38, 0]} castShadow><boxGeometry args={[0.38, 0.72, 0.36]} /><meshToonMaterial color="#2b8a3e" /></mesh>
      <mesh position={[0, 0.78, 0]}><boxGeometry args={[0.42, 0.12, 0.4]} /><meshToonMaterial color="#37b24d" /></mesh>
    </group>
  </group>
);

/** Overhead black Vietnamese street power cables spanning between poles. */
export const OverheadWiresVN: React.FC<{y?: number; z?: number; span?: number}> = ({y = 4.5, z = -1.4, span = 22}) => (
  <group position={[0, y, z]}>
    {[-0.25, 0, 0.22].map((dy, i) => (
      <mesh key={i} position={[0, dy, i * 0.08]} rotation={[0, 0, Math.PI / 2]}>
        <cylinderGeometry args={[0.014, 0.014, span, 6]} />
        <meshBasicMaterial color="#1f1c24" />
      </mesh>
    ))}
  </group>
);

/** Vietnamese street-food / fruit pushcart (xe đẩy hàng rong) with glass case & wheels. */
export const VendorCartVN: React.FC<{position: [number, number, number]; rotation?: [number, number, number]}> = ({
  position, rotation = [0, 0, 0],
}) => (
  <group position={position} rotation={rotation}>
    {/* Lower metal body */}
    <mesh position={[0, 0.56, 0]} castShadow><boxGeometry args={[1.15, 0.62, 0.64]} /><meshToonMaterial color="#e8590c" /></mesh>
    {/* Upper display box */}
    <mesh position={[0, 1.12, 0]}><boxGeometry args={[1.1, 0.48, 0.58]} /><meshToonMaterial color="#d0ebff" /></mesh>
    {/* Roof canopy */}
    <mesh position={[0, 1.72, 0]} castShadow><boxGeometry args={[1.35, 0.08, 0.82]} /><meshToonMaterial color="#c83e2b" /></mesh>
    {[-0.54, 0.54].map((x) => [-0.28, 0.28].map((z) => (
      <mesh key={`${x}_${z}`} position={[x, 1.45, z]}><cylinderGeometry args={[0.02, 0.02, 0.55, 6]} /><meshToonMaterial color="#50545e" /></mesh>
    )))}
    {/* 2 big wheels */}
    {[-0.36, 0.36].map((x) => (
      <mesh key={x} position={[x, 0.22, 0.34]} rotation={[Math.PI / 2, 0, 0]}>
        <cylinderGeometry args={[0.22, 0.22, 0.06, 12]} />
        <meshBasicMaterial color="#241726" />
      </mesh>
    ))}
  </group>
);

import * as THREE from 'three';
import {PolyModel} from './PolyModel';
import {
  AlleyGapVN,
  FacadeStyle,
  HouseVariant,
  InteriorWallStyle,
  SchoolGateWallVN,
  StreetContext,
  TreeSpecies,
  TreeVN,
  makeFacadeTex,
  makeInteriorWallTex,
  makeVerticalSignTex,
  seededRand,
} from './vn_architecture';

export {
  AlleyGapVN,
  SchoolGateWallVN,
  TreeVN,
  makeFacadeTex,
  makeInteriorWallTex,
  makeVerticalSignTex,
  seededRand,
};
export type {FacadeStyle, HouseVariant, InteriorWallStyle, StreetContext, TreeSpecies};

const _wallTexCache = new Map<string, THREE.CanvasTexture>();
/** Cached Canvas2D weathered Vietnamese brick + plaster facade texture (never a flat 1-color box!). */
export function makeBrickPlasterTex(baseCol: string, accentCol: string, brickBand = true): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const key = `${baseCol}|${accentCol}|${brickBand}`;
  if (_wallTexCache.has(key)) return _wallTexCache.get(key)!;
  const c = document.createElement('canvas');
  c.width = 512;
  c.height = 512;
  const ctx = c.getContext('2d')!;
  // Base painted plaster
  ctx.fillStyle = baseCol;
  ctx.fillRect(0, 0, 512, 512);
  // Subtle horizontal plaster weathering bands
  ctx.fillStyle = 'rgba(0,0,0,0.045)';
  for (let y = 0; y < 512; y += 32) ctx.fillRect(0, y, 512, 6);
  // Decorative cornice & vertical trim strips
  ctx.fillStyle = accentCol;
  ctx.fillRect(0, 0, 512, 26);
  ctx.fillRect(0, 236, 512, 18);
  ctx.fillRect(0, 0, 18, 512);
  ctx.fillRect(494, 0, 18, 512);
  // Brick masonry band on lower / upper courses
  if (brickBand) {
    const bw = 42, bh = 20;
    for (let row = 0; row < 10; row++) {
      const y = 312 + row * bh;
      const off = (row % 2) * (bw / 2);
      for (let x = -bw; x < 512 + bw; x += bw) {
        ctx.fillStyle = (row + Math.floor(x / bw)) % 3 === 0 ? 'rgba(130,55,35,0.22)' : 'rgba(165,72,44,0.16)';
        ctx.fillRect(x + off + 2, y + 2, bw - 4, bh - 4);
      }
    }
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  _wallTexCache.set(key, tex);
  return tex;
}

const _signCache = new Map<string, THREE.CanvasTexture>();
function makeMiniShopSign(title: string, bg: string, fg: string): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const key = `${title}|${bg}|${fg}`;
  if (_signCache.has(key)) return _signCache.get(key)!;
  const c = document.createElement('canvas');
  c.width = 512;
  c.height = 128;
  const ctx = c.getContext('2d')!;
  ctx.fillStyle = bg;
  ctx.fillRect(0, 0, 512, 128);
  ctx.strokeStyle = fg;
  ctx.lineWidth = 7;
  ctx.strokeRect(8, 8, 496, 112);
  ctx.fillStyle = fg;
  ctx.font = '900 44px "Be Vietnam Pro", sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(title, 256, 66);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  _signCache.set(key, tex);
  return tex;
}

/**
 * Rich multi-variant Vietnamese building (`TubeHouseVN`) supporting 5 authentic architectural styles:
 * - `modern_tube`: 2-3 story Vietnamese tube house with parapet, stainless rooftop water tank, balcony & AC
 * - `old_tile`: Hanoi Old Quarter / historic street house with pitched red terracotta tile roof & wooden shutters
 * - `collective`: old Vietnamese apartment/tube house with iron "chuồng cọp" cage & hanging laundry
 * - `low_shop`: compact 1-story street eatery/shop with sloped corrugated metal roof & vertical sign
 * - `glass_office`: modern downtown glass-curtain office/bank with vertical lightbox & stone pilasters
 * 100% backward-compatible with legacy calls; pass `variant` + `seed` for story-coherent diversity.
 */
export const TubeHouseVN: React.FC<{
  position: [number, number, number];
  width?: number;
  height?: number;
  depth?: number;
  wallColor?: string;
  trimColor?: string;
  awningColor?: string;
  shopName?: string;
  signBg?: string;
  signFg?: string;
  night?: boolean;
  litWindow?: boolean;
  variant?: HouseVariant;
  facadeStyle?: FacadeStyle;
  seed?: number;
  verticalSign?: string;
  shutterClosed?: boolean;
}> = ({
  position,
  width = 4.6,
  height,
  depth = 3.0,
  wallColor = '#e6cf9e',
  trimColor = '#c8844c',
  awningColor = '#2f6f73',
  shopName = 'PHỞ BÒ GIA TRUYỀN',
  signBg = '#1f5e4b',
  signFg = '#ffd43b',
  night = false,
  litWindow = false,
  variant = 'modern_tube',
  facadeStyle,
  seed = 1,
  verticalSign,
  shutterClosed = false,
}) => {
  const defaultH = variant === 'low_shop' ? 3.55 : variant === 'glass_office' ? 7.6 : variant === 'old_tile' ? 5.2 : 5.6;
  const h = height ?? defaultH;
  const resolvedStyle: FacadeStyle =
    facadeStyle ??
    (variant === 'old_tile'
      ? 'old_yellow_weathered'
      : variant === 'glass_office'
        ? 'glass_curtain'
        : variant === 'low_shop'
          ? 'corrugated_metal'
          : variant === 'collective'
            ? 'plaster_brick'
            : seed % 2 === 0
              ? 'tiled_ground'
              : 'plaster_brick');

  const wallTex = React.useMemo(() => makeFacadeTex(resolvedStyle, wallColor, trimColor), [resolvedStyle, wallColor, trimColor]);
  const signTex = React.useMemo(() => makeMiniShopSign(shopName, signBg, signFg), [shopName, signBg, signFg]);
  const vSignTex = React.useMemo(
    () => (verticalSign ? makeVerticalSignTex(verticalSign, signBg, signFg) : null),
    [verticalSign, signBg, signFg],
  );
  const fz = depth / 2 + 0.03;
  const flip = seed % 2 === 0 ? 1 : -1;
  const hasAwning = variant !== 'glass_office' && (variant === 'low_shop' || seed % 3 !== 0);
  const hasThirdFloor = h >= 7.0 && variant !== 'low_shop';
  const showWaterTank = variant === 'modern_tube' && seed % 2 === 1;

  return (
    <group position={position}>
      {/* Main architectural volume */}
      <mesh position={[0, h / 2, 0]} castShadow receiveShadow>
        <boxGeometry args={[width, h, depth]} />
        <meshToonMaterial map={wallTex ?? undefined} color={night ? '#68769b' : '#ffffff'} />
      </mesh>

      {/* Variant-specific roofline */}
      {variant === 'old_tile' ? (
        <group position={[0, h, 0]}>
          {/* Pitched terracotta tile roof (mái ngói đỏ) */}
          <mesh position={[0, 0.56, 0.15]} rotation={[0.42, 0, 0]} castShadow>
            <boxGeometry args={[width + 0.24, 0.14, depth * 0.68]} />
            <meshToonMaterial color={night ? '#5a2c2a' : '#b8422b'} />
          </mesh>
          <mesh position={[0, 0.56, -0.35]} rotation={[-0.42, 0, 0]} castShadow>
            <boxGeometry args={[width + 0.24, 0.14, depth * 0.68]} />
            <meshToonMaterial color={night ? '#4f2624' : '#a33824'} />
          </mesh>
          {/* Ridge beam */}
          <mesh position={[0, 0.96, -0.1]}>
            <boxGeometry args={[width + 0.28, 0.14, 0.18]} />
            <meshToonMaterial color={night ? '#3d1f1e' : '#8a2d1b'} />
          </mesh>
        </group>
      ) : variant === 'low_shop' ? (
        <group position={[0, h, 0]}>
          {/* Sloped corrugated metal roof (mái tôn xanh/đỏ) */}
          <mesh position={[0, 0.24, 0.25]} rotation={[0.18, 0, 0]} castShadow>
            <boxGeometry args={[width + 0.3, 0.1, depth + 0.9]} />
            <meshToonMaterial color={night ? '#243c54' : awningColor} />
          </mesh>
        </group>
      ) : (
        <group>
          {/* Roof parapet molding */}
          <mesh position={[0, h + 0.12, 0.05]}>
            <boxGeometry args={[width + 0.16, 0.24, depth + 0.16]} />
            <meshToonMaterial color={trimColor} />
          </mesh>
          {/* Optional stainless steel rooftop water tank (bồn nước inox) */}
          {showWaterTank && (
            <group position={[flip * width * 0.22, h + 0.24, -0.1]}>
              <mesh position={[0, 0.2, 0]}><boxGeometry args={[0.7, 0.4, 0.5]} /><meshToonMaterial color="#495057" /></mesh>
              <mesh position={[0, 0.65, 0]} rotation={[0, 0, Math.PI / 2]}>
                <cylinderGeometry args={[0.32, 0.32, 0.95, 10]} />
                <meshToonMaterial color={night ? '#5a667a' : '#dce3eb'} />
              </mesh>
            </group>
          )}
        </group>
      )}

      {/* Ground-floor storefront */}
      <group position={[0, 1.15, fz]}>
        <mesh><boxGeometry args={[width * 0.72, 2.3, 0.12]} /><meshToonMaterial color={variant === 'old_tile' ? '#5c3a21' : '#495057'} /></mesh>
        {shutterClosed ? (
          <group position={[0, -0.05, 0.075]}>
            {/* Closed Vietnamese corrugated iron roller shutter (cửa cuốn đóng) */}
            <mesh><planeGeometry args={[width * 0.62, 2.12]} /><meshToonMaterial color={night ? '#3b4254' : '#8b95a2'} /></mesh>
            {[-0.7, -0.35, 0, 0.35, 0.7].map((sy, si) => (
              <mesh key={si} position={[0, sy, 0.01]}><boxGeometry args={[width * 0.6, 0.03, 0.02]} /><meshToonMaterial color="#495057" /></mesh>
            ))}
          </group>
        ) : (
          <group>
            <mesh position={[0, -0.05, 0.065]}>
              <planeGeometry args={[width * 0.6, 2.1]} />
              <meshBasicMaterial color={night ? (litWindow ? '#3b3220' : '#161d30') : variant === 'glass_office' ? '#4f7b96' : '#3a424d'} />
            </mesh>
            <mesh position={[0, 0.96, 0.08]}><boxGeometry args={[width * 0.66, 0.22, 0.12]} /><meshToonMaterial color="#868e96" /></mesh>
            {[-width * 0.16, width * 0.16].map((mx, mi) => (
              <mesh key={mi} position={[mx, -0.1, 0.075]}><boxGeometry args={[0.04, 1.95, 0.04]} /><meshToonMaterial color="#adb5bd" /></mesh>
            ))}
            {!night && variant !== 'glass_office' && [0.35, -0.15, -0.65].map((sy, si) => (
              <mesh key={si} position={[0, sy, 0.07]}>
                <planeGeometry args={[width * 0.52, 0.15]} />
                <meshBasicMaterial color={['#e6a23c', '#74c0fc', '#ff8787'][si % 3]} />
              </mesh>
            ))}
          </group>
        )}
      </group>

      {/* Horizontal shop signboard */}
      {signTex && (
        <mesh position={[0, variant === 'low_shop' ? 2.58 : 2.68, fz + 0.04]}>
          <planeGeometry args={[width * 0.84, 0.68]} />
          <meshBasicMaterial map={signTex} />
        </mesh>
      )}

      {/* Optional vertical protruding signboard (biển vẫy) */}
      {vSignTex && (
        <group position={[flip * (width * 0.46), Math.min(h - 1.1, 3.4), fz + 0.42]}>
          <mesh position={[0, 0, -0.22]}><boxGeometry args={[0.06, 0.06, 0.44]} /><meshToonMaterial color="#343a40" /></mesh>
          <mesh><boxGeometry args={[0.1, 1.55, 0.58]} /><meshToonMaterial color={signBg} /></mesh>
          <mesh position={[0.055, 0, 0]} rotation={[0, Math.PI / 2, 0]}>
            <planeGeometry args={[0.56, 1.52]} />
            <meshBasicMaterial map={vSignTex} />
          </mesh>
          <mesh position={[-0.055, 0, 0]} rotation={[0, -Math.PI / 2, 0]}>
            <planeGeometry args={[0.56, 1.52]} />
            <meshBasicMaterial map={vSignTex} />
          </mesh>
        </group>
      )}

      {/* Striped awning (only on appropriate variants/seeds) */}
      {hasAwning && (
        <StripedAwningVN position={[0, 2.22, fz + 0.52]} width={width * 0.88} colorA={awningColor} colorB="#fbf7ee" />
      )}

      {/* 2nd-floor architectural details (skipped on 1-story low_shop) */}
      {variant !== 'low_shop' && (
        <group>
          {variant === 'glass_office' ? (
            /* Sleek modern glass lobby canopy + horizontal glass window bands */
            <group>
              <mesh position={[0, 2.42, fz + 0.45]}><boxGeometry args={[width * 0.9, 0.1, 0.9]} /><meshToonMaterial color="#343a40" /></mesh>
              {[3.95, 5.75].filter((wy) => wy < h - 0.6).map((wy) => (
                <mesh key={wy} position={[0, wy, fz + 0.02]}>
                  <planeGeometry args={[width * 0.86, 1.25]} />
                  <meshBasicMaterial color={night ? (litWindow ? '#ffe8a3' : '#1b2c47') : '#74b8d8'} />
                </mesh>
              ))}
            </group>
          ) : variant === 'collective' ? (
            /* Old Vietnamese apartment iron "chuồng cọp" cage + recessed windows + hanging laundry */
            <group position={[0, 3.22, fz]}>
              <mesh position={[0, 0, 0.4]} castShadow><boxGeometry args={[width * 0.82, 0.14, 0.82]} /><meshToonMaterial color={trimColor} /></mesh>
              <mesh position={[0, 1.45, 0.4]}><boxGeometry args={[width * 0.82, 0.08, 0.84]} /><meshToonMaterial color="#495057" /></mesh>
              {/* Recessed 2nd-floor windows behind the iron cage */}
              {[-width * 0.2, width * 0.2].map((wx, idx) => (
                <group key={idx} position={[wx, 0.82, 0.01]}>
                  <mesh><boxGeometry args={[0.82, 1.05, 0.06]} /><meshToonMaterial color="#2b6e4e" /></mesh>
                  <mesh position={[0, 0, 0.04]}>
                    <planeGeometry args={[0.64, 0.86]} />
                    <meshBasicMaterial color={night ? (litWindow ? '#ffe082' : '#182038') : '#74b8d8'} />
                  </mesh>
                </group>
              ))}
              {[-0.38, -0.22, -0.06, 0.1, 0.26, 0.38].map((u) => (
                <mesh key={u} position={[u * width, 0.72, 0.8]}>
                  <boxGeometry args={[0.035, 1.42, 0.035]} />
                  <meshToonMaterial color="#2b303a" />
                </mesh>
              ))}
              {/* Laundry shirts hanging inside cage */}
              {['#ff6b6b', '#4dabf7', '#ffd43b'].map((c, ci) => (
                <mesh key={ci} position={[(-0.22 + ci * 0.22) * width, 0.85, 0.56]}>
                  <boxGeometry args={[0.26, 0.38, 0.04]} />
                  <meshToonMaterial color={c} />
                </mesh>
              ))}
            </group>
          ) : (
            /* Standard modern_tube or old_tile balcony + mirrored AC/plant */
            <group>
              <mesh position={[0, 3.22, fz + 0.32]} castShadow>
                <boxGeometry args={[width * 0.86, 0.14, 0.68]} />
                <meshToonMaterial color={trimColor} />
              </mesh>
              <mesh position={[0, 3.92, fz + 0.62]}>
                <boxGeometry args={[width * 0.86, 0.05, 0.05]} />
                <meshToonMaterial color={variant === 'old_tile' ? '#5c3a21' : '#241726'} />
              </mesh>
              {[-0.36, -0.18, 0, 0.18, 0.36].map((u) => (
                <mesh key={u} position={[u * width, 3.58, fz + 0.62]}>
                  <boxGeometry args={[0.04, 0.66, 0.04]} />
                  <meshToonMaterial color={variant === 'old_tile' ? '#5c3a21' : '#241726'} />
                </mesh>
              ))}
              {[-width * 0.22, width * 0.22].map((wx, idx) => (
                <group key={idx} position={[wx, 4.12, fz]}>
                  <mesh><boxGeometry args={[0.88, 1.18, 0.08]} /><meshToonMaterial color={variant === 'old_tile' ? '#1f5e3e' : '#3a4a5e'} /></mesh>
                  <mesh position={[0, 0, 0.05]}>
                    <planeGeometry args={[0.68, 0.98]} />
                    <meshBasicMaterial color={night ? (litWindow ? '#ffe082' : '#182038') : '#8ecae6'} />
                  </mesh>
                </group>
              ))}
              {/* AC outdoor condenser mirrored by seed */}
              <mesh position={[flip * width * 0.34, 3.45, fz + 0.18]} castShadow>
                <boxGeometry args={[0.56, 0.42, 0.28]} />
                <meshToonMaterial color="#d8dce4" />
              </mesh>
              <mesh position={[flip * width * 0.34, 3.45, fz + 0.33]}>
                <circleGeometry args={[0.14, 12]} />
                <meshBasicMaterial color="#2c303a" />
              </mesh>
              {/* Potted balcony plant on opposite side */}
              <mesh position={[-flip * width * 0.32, 3.45, fz + 0.36]}><cylinderGeometry args={[0.14, 0.1, 0.24, 8]} /><meshToonMaterial color="#c85a3a" /></mesh>
              <mesh position={[-flip * width * 0.32, 3.68, fz + 0.36]}><sphereGeometry args={[0.22, 8, 8]} /><meshToonMaterial color="#37b24d" /></mesh>
            </group>
          )}
        </group>
      )}

      {/* Optional 3rd-floor windows for taller 3-story buildings */}
      {hasThirdFloor && variant !== 'glass_office' && (
        <group position={[0, 6.25, fz]}>
          {[-width * 0.22, width * 0.22].map((wx, idx) => (
            <group key={idx} position={[wx, 0, 0]}>
              <mesh><boxGeometry args={[0.82, 1.05, 0.08]} /><meshToonMaterial color="#2b6e4e" /></mesh>
              <mesh position={[0, 0, 0.05]}>
                <planeGeometry args={[0.64, 0.86]} />
                <meshBasicMaterial color={night ? (litWindow && idx === 0 ? '#ffe082' : '#182038') : '#8ecae6'} />
              </mesh>
            </group>
          ))}
        </group>
      )}
    </group>
  );
};

export interface ContextShopSpec {
  shopName: string;
  signBg: string;
  signFg: string;
  awning: string;
  vSign?: string;
}

const CONTEXT_CONFIG: Record<
  StreetContext,
  {
    variants: HouseVariant[];
    wallCols: string[];
    trimCols: string[];
    shops: ContextShopSpec[];
    alleyChance: number;
    treeSpecies: TreeSpecies;
  }
> = {
  pho_co: {
    variants: ['old_tile', 'old_tile', 'collective', 'low_shop'],
    wallCols: ['#e8cf8e', '#dfb874', '#d8c59e', '#e2c288'],
    trimCols: ['#9c5a32', '#7a482a', '#b56e3a'],
    shops: [
      {shopName: 'PHỞ BÒ GIA TRUYỀN', signBg: '#1f5e4b', signFg: '#ffd43b', awning: '#2f6f73', vSign: 'PHỞ BÒ'},
      {shopName: 'CÀ PHÊ PHỐ CỔ', signBg: '#5c3317', signFg: '#ffe8a3', awning: '#8c4a27'},
      {shopName: 'TIỆM MAY ÁO DÀI', signBg: '#8c2828', signFg: '#ffd43b', awning: '#b8382c', vSign: 'TIỆM MAY'},
      {shopName: 'BÚN CHẢ HÀ NỘI', signBg: '#1c5438', signFg: '#fff3bf', awning: '#2b7a4b'},
      {shopName: 'HIỆU THUỐC BẮC', signBg: '#7a2220', signFg: '#ffd43b', awning: '#9e3226'},
    ],
    alleyChance: 0.22,
    treeSpecies: 'bang',
  },
  khu_dan_cu: {
    variants: ['modern_tube', 'modern_tube', 'low_shop', 'collective'],
    wallCols: ['#ece2cc', '#dbe4e8', '#e8d5c0', '#d8e2d5', '#f0dec4'],
    trimCols: ['#c8844c', '#5b768c', '#b86e48', '#4f7a65'],
    shops: [
      {shopName: 'TẠP HÓA CÔ LAN', signBg: '#1f5e8c', signFg: '#ffd43b', awning: '#2b78ad', vSign: 'TẠP HÓA'},
      {shopName: 'CẮT TÓC NAM NỮ', signBg: '#c83e2b', signFg: '#ffffff', awning: '#d03e2f', vSign: 'CẮT TÓC'},
      {shopName: 'SỬA XE MÁY TUẤN', signBg: '#2b4c7e', signFg: '#ffd43b', awning: '#365f99'},
      {shopName: 'NHÀ THUỐC AN KHANG', signBg: '#1d7a46', signFg: '#ffffff', awning: '#249456', vSign: 'NHÀ THUỐC'},
      {shopName: 'CƠM BÌNH DÂN', signBg: '#b84222', signFg: '#fff3bf', awning: '#d45a2a'},
    ],
    alleyChance: 0.2,
    treeSpecies: 'canopy',
  },
  trung_tam: {
    variants: ['glass_office', 'glass_office', 'modern_tube'],
    wallCols: ['#7da5bd', '#92b4c8', '#dce4ec', '#b8c8d8'],
    trimCols: ['#2c3e50', '#3d5066', '#4a5d73'],
    shops: [
      {shopName: 'NGÂN HÀNG TMCP', signBg: '#164273', signFg: '#ffffff', awning: '#1b508c', vSign: 'ATM 24/7'},
      {shopName: 'HIGHLAND COFFEE', signBg: '#7a1c1c', signFg: '#fff3bf', awning: '#8c2424', vSign: 'COFFEE'},
      {shopName: 'CÔNG TY CÔNG NGHỆ', signBg: '#1e3a5f', signFg: '#74c0fc', awning: '#244775'},
      {shopName: 'SIÊU THỊ MINI 24H', signBg: '#1b6e4a', signFg: '#ffd43b', awning: '#228a5c', vSign: 'MINI 24H'},
    ],
    alleyChance: 0.0,
    treeSpecies: 'canopy',
  },
  ven_do_cho: {
    variants: ['low_shop', 'low_shop', 'modern_tube', 'old_tile'],
    wallCols: ['#e5d8bc', '#d9d4c7', '#e6c9a8', '#cfd9d2'],
    trimCols: ['#a66338', '#4f6d7a', '#8c5a3c'],
    shops: [
      {shopName: 'ĐẠI LÝ GẠO - MÌ', signBg: '#b83824', signFg: '#ffd43b', awning: '#c8422a', vSign: 'ĐẠI LÝ'},
      {shopName: 'VẬT LIỆU XÂY DỰNG', signBg: '#1e4e79', signFg: '#ffffff', awning: '#276396'},
      {shopName: 'QUÁN BÚN RIÊU', signBg: '#226644', signFg: '#fff3bf', awning: '#2d8257'},
      {shopName: 'CỬA HÀNG ĐIỆN NƯỚC', signBg: '#8c3b1e', signFg: '#ffd43b', awning: '#a64826'},
    ],
    alleyChance: 0.25,
    treeSpecies: 'bang',
  },
  cong_truong: {
    variants: ['low_shop', 'modern_tube', 'old_tile'],
    wallCols: ['#f0dfb2', '#e8d8c0', '#dfe8e2'],
    trimCols: ['#c8844c', '#2f6f4e', '#b85a3a'],
    shops: [
      {shopName: 'PHOTOCOPY - IN ẤN', signBg: '#1b4f9c', signFg: '#ffd43b', awning: '#2462bd', vSign: 'PHOTO'},
      {shopName: 'NHÀ SÁCH HỌC SINH', signBg: '#c83e2b', signFg: '#ffffff', awning: '#d94834', vSign: 'NHÀ SÁCH'},
      {shopName: 'TRÀ SỮA - ĂN VẶT', signBg: '#b53471', signFg: '#fff3bf', awning: '#cc4284', vSign: 'TRÀ SỮA'},
      {shopName: 'BÁNH MÌ SÁNG', signBg: '#d96b1f', signFg: '#ffffff', awning: '#e87c2e'},
    ],
    alleyChance: 0.12,
    treeSpecies: 'phuong',
  },
};

/**
 * Story-coherent Vietnamese street row generator.
 * Generates edge-to-edge diverse buildings, natural alley gaps, school walls, and Z-depth setbacks
 * tailored strictly to `context` (`pho_co`, `khu_dan_cu`, `trung_tam`, `ven_do_cho`, `cong_truong`).
 * Use `excludeXRange` to leave an exact slot for a custom hero storefront in the center.
 */
export const StreetRowVN: React.FC<{
  context: StreetContext;
  seed?: number;
  z?: number;
  startX?: number;
  endX?: number;
  excludeXRange?: [number, number];
  night?: boolean;
  powerOn?: boolean;
  customShops?: ContextShopSpec[];
}> = ({
  context,
  seed = 101,
  z = -5.6,
  startX = -24,
  endX = 24,
  excludeXRange,
  night = false,
  powerOn = true,
  customShops,
}) => {
  const items = React.useMemo(() => {
    const cfg = CONTEXT_CONFIG[context];
    const shopPool = customShops && customShops.length > 0 ? customShops : cfg.shops;
    const rng = seededRand(seed * 997 + context.length * 31);
    const list: Array<
      | {kind: 'house'; x: number; zOff: number; w: number; h: number; variant: HouseVariant; wall: string; trim: string; shop: ContextShopSpec; itemSeed: number; closed: boolean}
      | {kind: 'alley'; x: number; w: number; name: string}
      | {kind: 'school'; x: number; w: number}
    > = [];

    let cursor = startX;
    let idx = 0;
    let schoolPlaced = false;
    let housesSinceAlley = 0;
    let lastShopName = '';
    let lastVariant: HouseVariant | '' = '';
    while (cursor < endX) {
      idx++;
      const wantSchool = context === 'cong_truong' && !schoolPlaced && cursor > -6;
      const wantAlley = !wantSchool && housesSinceAlley >= 2 && rng() < cfg.alleyChance;
      const w = wantSchool ? 6.4 : wantAlley ? 2.6 : Number((3.8 + rng() * 1.6).toFixed(2));
      const cx = cursor + w / 2;

      if (excludeXRange && cx + w / 2 > excludeXRange[0] && cx - w / 2 < excludeXRange[1]) {
        cursor = Math.max(cursor + 0.5, excludeXRange[1] + 0.15);
        continue;
      }

      if (wantSchool) {
        schoolPlaced = true;
        housesSinceAlley = 0;
        list.push({kind: 'school', x: cx, w});
      } else if (wantAlley) {
        housesSinceAlley = 0;
        const alleyNum = 12 + Math.floor(rng() * 78);
        list.push({kind: 'alley', x: cx, w, name: `NGÕ ${alleyNum}`});
      } else {
        housesSinceAlley++;
        // Pick a variant different from immediate neighbor whenever pool has >1 distinct variant
        const distinctVariants = Array.from(new Set(cfg.variants));
        let variant = cfg.variants[Math.floor(rng() * cfg.variants.length)];
        if (distinctVariants.length > 1 && variant === lastVariant) {
          const alt = distinctVariants.filter((v) => v !== lastVariant);
          variant = alt[Math.floor(rng() * alt.length)];
        }
        lastVariant = variant;

        const baseH =
          variant === 'low_shop'
            ? 3.4 + rng() * 0.45
            : variant === 'glass_office'
              ? 6.8 + rng() * 2.4
              : variant === 'old_tile'
                ? 4.7 + rng() * 1.1
                : variant === 'collective'
                  ? 5.2 + rng() * 0.9
                  : 5.2 + rng() * 2.4;
        const wall = cfg.wallCols[Math.floor(rng() * cfg.wallCols.length)];
        const trim = cfg.trimCols[Math.floor(rng() * cfg.trimCols.length)];
        // Never repeat the exact same shop name on two adjacent houses
        let shop = shopPool[(idx + Math.floor(rng() * shopPool.length)) % shopPool.length];
        if (shopPool.length > 1 && shop.shopName === lastShopName) {
          shop = shopPool[(shopPool.indexOf(shop) + 1) % shopPool.length];
        }
        lastShopName = shop.shopName;
        const zOff = (rng() - 0.5) * 0.72; // natural facade setback depth
        list.push({
          kind: 'house',
          x: cx,
          zOff,
          w,
          h: Number(baseH.toFixed(2)),
          variant,
          wall,
          trim,
          shop,
          itemSeed: seed + idx * 13,
          closed: night && rng() < 0.55,
        });
      }
      cursor += w + 0.18;
    }
    return list;
  }, [context, seed, startX, endX, excludeXRange?.[0], excludeXRange?.[1], night]);

  return (
    <group>
      {items.map((it, i) => {
        if (it.kind === 'alley') {
          return <AlleyGapVN key={`a_${i}`} position={[it.x, 0, z]} width={it.w} alleyName={it.name} night={night} />;
        }
        if (it.kind === 'school') {
          return <SchoolGateWallVN key={`s_${i}`} position={[it.x, 0, z]} width={it.w} night={night} />;
        }
        return (
          <TubeHouseVN
            key={`h_${i}`}
            position={[it.x, 0, z + it.zOff]}
            width={it.w}
            height={it.h}
            variant={it.variant}
            wallColor={it.wall}
            trimColor={it.trim}
            awningColor={it.shop.awning}
            shopName={it.shop.shopName}
            signBg={it.shop.signBg}
            signFg={it.shop.signFg}
            verticalSign={i % 2 === 0 ? it.shop.vSign : undefined}
            seed={it.itemSeed}
            night={night}
            litWindow={powerOn && (i % 2 === 0)}
            shutterClosed={it.closed}
          />
        );
      })}
    </group>
  );
};

/** Context-aware Polyfork .glb scooters, cars & trucks moving smoothly along the street. */
export const MovingTrafficVN: React.FC<{
  f: number;
  zNear?: number;
  zFar?: number;
  span?: number;
  context?: StreetContext;
  density?: 'low' | 'normal' | 'busy';
}> = ({
  f, zNear = 2.2, zFar = 3.85, span = 30, context = 'khu_dan_cu', density = 'normal',
}) => {
  const t = f / 30;
  const wrap = (x: number) => ((x % span) + span) % span - span / 2;
  const speedScale = context === 'pho_co' || context === 'cong_truong' ? 0.72 : 1.0;
  const scooter1X = wrap(-6 + t * 3.4 * speedScale);
  const scooter2X = wrap(8 + t * 2.9 * speedScale);
  const scooter3X = wrap(-14 + t * 3.1 * speedScale);
  const car1X = wrap(5 - t * 3.8 * speedScale);
  const car2X = wrap(-10 - t * 3.2 * speedScale);
  const showTruck = context === 'ven_do_cho' || (context === 'khu_dan_cu' && density !== 'low');
  const showCar = context !== 'pho_co' || density === 'busy';

  return (
    <group>
      <PolyModel file="rental-scooter-031ee2.glb" position={[scooter1X, 0, zNear]} rotation={[0, Math.PI / 2, 0]} height={1.12} />
      {density !== 'low' && (
        <PolyModel file="rental-scooter-031ee2.glb" position={[scooter2X, 0, zNear + 0.45]} rotation={[0, Math.PI / 2, 0]} height={1.12} />
      )}
      {(context === 'pho_co' || context === 'cong_truong' || density === 'busy') && (
        <PolyModel file="rental-scooter-031ee2.glb" position={[scooter3X, 0, zNear - 0.35]} rotation={[0, Math.PI / 2, 0]} height={1.12} />
      )}
      {showCar && (
        <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[car1X, 0, zFar]} rotation={[0, -Math.PI / 2, 0]} height={1.45} />
      )}
      {showTruck && (
        <PolyModel file="sound-recording-truck-e85459.glb" position={[car2X, 0, zFar + 0.2]} rotation={[0, -Math.PI / 2, 0]} height={2.25} />
      )}
    </group>
  );
};

/** Realistic 4-tier Vietnamese wooden bookshelf with small, properly-scaled varied books & decor (G=2). */
export const BookshelfVN: React.FC<{position: [number, number, number]; rotation?: [number, number, number]}> = ({
  position, rotation = [0, 0, 0],
}) => {
  const bookColors = ['#c93b2b', '#2f6f9a', '#e6a23c', '#3b8c5c', '#7c4d8c', '#d46b34', '#4a6484', '#b84b5c'];
  const shelves = [0.22, 0.68, 1.14, 1.6];
  return (
    <group position={position} rotation={rotation}>
      {/* Back panel & wooden frame */}
      <mesh position={[0, 1.0, -0.17]}><boxGeometry args={[1.42, 2.0, 0.04]} /><meshToonMaterial color="#6e4426" /></mesh>
      {[-0.71, 0.71].map((sx) => (
        <mesh key={sx} position={[sx, 1.0, 0]} castShadow><boxGeometry args={[0.07, 2.0, 0.36]} /><meshToonMaterial color="#8c5832" /></mesh>
      ))}
      {[0.04, ...shelves, 1.98].map((sy, i) => (
        <mesh key={i} position={[0, sy, 0]} castShadow><boxGeometry args={[1.48, 0.055, 0.36]} /><meshToonMaterial color="#9c6438" /></mesh>
      ))}
      {/* Small realistic books (0.18-0.28m tall) + ceramic vase & storage box */}
      {shelves.map((sy, row) => (
        <group key={row} position={[0, sy + 0.028, 0.02]}>
          {Array.from({length: 9}, (_, bi) => {
            if (row === 3 && bi >= 6) return null; // leave space for ceramic vase on top shelf
            if (row === 0 && bi <= 2) return null; // leave space for woven storage box on bottom shelf
            const bx = -0.56 + bi * 0.138;
            const bh = 0.2 + ((row * 5 + bi * 3) % 4) * 0.026;
            const bw = 0.05 + ((row + bi) % 3) * 0.014;
            const tilt = (bi === 8 && row === 1) ? -0.22 : 0;
            return (
              <mesh key={bi} position={[bx, bh / 2, 0]} rotation={[0, 0, tilt]}>
                <boxGeometry args={[bw, bh, 0.22]} />
                <meshToonMaterial color={bookColors[(row * 3 + bi) % bookColors.length]} />
              </mesh>
            );
          })}
          {row === 0 && (
            <mesh position={[-0.42, 0.14, 0]}>
              <boxGeometry args={[0.38, 0.28, 0.26]} />
              <meshToonMaterial color="#c9a87c" />
            </mesh>
          )}
          {row === 3 && (
            <group position={[0.42, 0, 0]}>
              <mesh position={[0, 0.11, 0]}><cylinderGeometry args={[0.06, 0.08, 0.22, 10]} /><meshToonMaterial color="#4dabf7" /></mesh>
              <mesh position={[0, 0.24, 0]}><cylinderGeometry args={[0.04, 0.06, 0.06, 10]} /><meshToonMaterial color="#e7f5ff" /></mesh>
            </group>
          )}
        </group>
      ))}
    </group>
  );
};

/** Authentic Vietnamese glass-door grocery beverage cooler ("NƯỚC GIẢI KHÁT") replacing English SODA machines (G=2). */
export const BeverageCoolerVN: React.FC<{position: [number, number, number]; rotation?: [number, number, number]; powerOn?: boolean}> = ({
  position, rotation = [0, 0, 0], powerOn = true,
}) => {
  const headerTex = React.useMemo(() => makeMiniShopSign('NƯỚC GIẢI KHÁT', powerOn ? '#d03e2f' : '#6c2420', powerOn ? '#ffd43b' : '#b8a878'), [powerOn]);
  return (
    <group position={position} rotation={rotation}>
      {/* White metal fridge body */}
      <mesh position={[0, 0.96, 0]} castShadow><boxGeometry args={[0.92, 1.92, 0.66]} /><meshToonMaterial color={powerOn ? '#f1f3f5' : '#adb5bd'} /></mesh>
      {/* Top red branded lightbox */}
      <mesh position={[0, 1.76, 0.34]}>
        <planeGeometry args={[0.84, 0.28]} />
        {headerTex ? <meshBasicMaterial map={headerTex} /> : <meshBasicMaterial color={powerOn ? '#d03e2f' : '#6c2420'} />}
      </mesh>
      {/* Glass door frame + interior chilled backdrop (dark when powerOn=false) */}
      <mesh position={[0, 0.88, 0.335]}><boxGeometry args={[0.82, 1.38, 0.02]} /><meshToonMaterial color="#2b303a" /></mesh>
      <mesh position={[0, 0.88, 0.348]}><planeGeometry args={[0.74, 1.3]} /><meshBasicMaterial color={powerOn ? '#d0ebff' : '#343a40'} /></mesh>
      {/* 4 interior rows of colorful drink bottles */}
      {[0.38, 0.68, 0.98, 1.28].map((ry, r) => (
        <group key={r} position={[0, ry, 0.36]}>
          <mesh position={[0, -0.06, 0]}><boxGeometry args={[0.72, 0.02, 0.03]} /><meshToonMaterial color="#adb5bd" /></mesh>
          {[-0.25, -0.12, 0.01, 0.14, 0.26].map((bx, i) => (
            <mesh key={i} position={[bx, 0.04, 0]}>
              <cylinderGeometry args={[0.032, 0.036, 0.16, 8]} />
              <meshToonMaterial color={['#e03131', '#2f9e44', '#f08c00', '#1c7ed6', '#fcc419'][(r + i) % 5]} />
            </mesh>
          ))}
        </group>
      ))}
      {/* Door handle */}
      <mesh position={[-0.36, 0.95, 0.37]}><boxGeometry args={[0.03, 0.36, 0.04]} /><meshToonMaterial color="#495057" /></mesh>
    </group>
  );
};

/** Framed Vietnamese landscape painting (Ha Long bay mountains + sun + water) for living rooms (D=2, G=2). */
export const LandscapeArtVN: React.FC<{position: [number, number, number]; night?: boolean}> = ({position, night = false}) => {
  const artTex = React.useMemo(() => {
    if (typeof document === 'undefined') return null;
    const c = document.createElement('canvas');
    c.width = 256;
    c.height = 160;
    const ctx = c.getContext('2d');
    if (!ctx) return null;
    const grad = ctx.createLinearGradient(0, 0, 0, 160);
    grad.addColorStop(0, night ? '#243456' : '#8ecae6');
    grad.addColorStop(0.55, night ? '#384e74' : '#f4d39c');
    grad.addColorStop(1, night ? '#1b2b48' : '#2a6f97');
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, 256, 160);
    // Warm sun / moon
    ctx.fillStyle = night ? '#f8e6a0' : '#ff922b';
    ctx.beginPath();
    ctx.arc(192, 44, 20, 0, Math.PI * 2);
    ctx.fill();
    // Distant limestone mountains
    ctx.fillStyle = night ? '#1d2d44' : '#3a6b6e';
    ctx.beginPath();
    ctx.moveTo(0, 106); ctx.lineTo(42, 54); ctx.lineTo(86, 102); ctx.lineTo(136, 46); ctx.lineTo(188, 98); ctx.lineTo(256, 62); ctx.lineTo(256, 112); ctx.lineTo(0, 112);
    ctx.closePath();
    ctx.fill();
    // Water ripples
    ctx.fillStyle = night ? '#48608a' : '#e0fbfc';
    ctx.fillRect(36, 124, 52, 4);
    ctx.fillRect(148, 134, 64, 4);
    ctx.fillRect(82, 144, 46, 3);
    const tex = new THREE.CanvasTexture(c);
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  }, [night]);
  return (
    <group position={position}>
      <mesh><boxGeometry args={[1.18, 0.8, 0.05]} /><meshToonMaterial color="#6b4224" /></mesh>
      <mesh position={[0, 0, 0.035]}>
        <planeGeometry args={[1.02, 0.64]} />
        {artTex ? <meshBasicMaterial map={artTex} /> : <meshBasicMaterial color="#4f94c4" />}
      </mesh>
    </group>
  );
};

/**
 * Seamless 2nd-tier skyline & flanking backdrop tailored to story context
 * (`trung_tam` high-rises, `pho_co`/`khu_dan_cu` stepped roofs & water tanks, `ven_do_cho`/`village_hills` hills & low roofs).
 * Spans x = -28..+28 behind the main street row with lighter/hazier atmospheric depth colors.
 */
export const CityBackdropVN: React.FC<{
  z?: number;
  night?: boolean;
  context?: StreetContext | 'village_hills';
  powerOn?: boolean;
}> = ({z = -14.5, night = false, context = 'khu_dan_cu', powerOn = true}) => {
  const paletteDay =
    context === 'trung_tam'
      ? ['#9cb8cf', '#a8c0d4', '#8eaac4', '#b4c6d8', '#98b4cc']
      : context === 'pho_co'
        ? ['#d6c3a1', '#cbb899', '#c9b392', '#d2c0a4', '#bfb096']
        : ['#b6c4d4', '#c7c2b8', '#b8cabf', '#d4c3b4', '#aebed0'];
  const paletteNight = ['#1e2948', '#233054', '#1a2440', '#27355c', '#1c2744'];
  const pal = night ? paletteNight : paletteDay;
  const cols = [-26, -21.5, -17, -12.5, -8, -3.5, 1, 5.5, 10, 14.5, 19, 23.5, 27.5];

  if (context === 'village_hills') {
    // Distant rolling green hills + sparse low countryside roofs
    return (
      <group>
        {[-22, -10, 2, 14, 25].map((hx, i) => (
          <mesh key={hx} position={[hx, 1.2 + (i % 2) * 0.8, z - 4 - (i % 2) * 3]} scale={[2.4, 0.75, 1.2]}>
            <dodecahedronGeometry args={[5.5 + (i % 3) * 1.1, 1]} />
            <meshToonMaterial color={night ? '#1a2c38' : i % 2 === 0 ? '#7fa88e' : '#6c9980'} />
          </mesh>
        ))}
      </group>
    );
  }

  return (
    <group>
      {cols.map((bx, i) => {
        const isTower = context === 'trung_tam';
        const isSuburban = context === 'ven_do_cho';
        const h = isTower
          ? 10.5 + ((i * 5 + 2) % 6) * 2.4
          : isSuburban
            ? 4.8 + ((i * 3 + 1) % 4) * 1.3
            : 7.5 + ((i * 3 + 1) % 5) * 1.9;
        const w = isTower ? 4.4 + (i % 2) * 0.9 : 4.0 + (i % 2) * 0.7;
        const bz = z - (i % 3) * 2.2;
        const pitched = (context === 'pho_co' || context === 'ven_do_cho') && i % 3 === 0;

        return (
          <group key={bx} position={[bx, 0, bz]}>
            <mesh position={[0, h / 2, 0]}>
              <boxGeometry args={[w, h, 3.0]} />
              <meshToonMaterial color={pal[i % pal.length]} />
            </mesh>
            {pitched ? (
              <mesh position={[0, h + 0.7, 0]} rotation={[0, Math.PI / 4, 0]}>
                <coneGeometry args={[w * 0.72, 1.45, 4]} />
                <meshToonMaterial color={night ? '#3d2226' : '#a65848'} />
              </mesh>
            ) : (
              <mesh position={[0, h + 0.14, 0]}>
                <boxGeometry args={[w + 0.15, 0.28, 3.1]} />
                <meshToonMaterial color={night ? '#161f38' : '#8d99ae'} />
              </mesh>
            )}
            {isTower && i % 3 === 1 && (
              /* High-rise rooftop spire / antenna */
              <mesh position={[0, h + 1.4, 0]}>
                <cylinderGeometry args={[0.06, 0.12, 2.6, 6]} />
                <meshToonMaterial color={night ? '#2c3a5e' : '#7b8fa6'} />
              </mesh>
            )}
            {!isTower && !pitched && i % 2 === 0 && (
              <mesh position={[w * 0.22, h + 0.65, 0]} rotation={[0, 0, Math.PI / 2]}>
                <cylinderGeometry args={[0.32, 0.32, 0.85, 8]} />
                <meshToonMaterial color={night ? '#2c395e' : '#ced4da'} />
              </mesh>
            )}
            {/* Subtle distant window grid (some warm lit at night when powerOn) */}
            {[2.5, 4.4, 6.3, 8.2, 10.1].filter((wy) => wy < h - 0.8).map((wy, ri) =>
              [-w * 0.24, 0, w * 0.24].map((wx, wi) => {
                const lit = night && powerOn && ((i + ri * 2 + wi) % 5 === 0);
                return (
                  <mesh key={`${wy}_${wi}`} position={[wx, wy, 1.52]}>
                    <planeGeometry args={[isTower ? 0.85 : 0.55, 0.72]} />
                    <meshBasicMaterial color={lit ? '#ffd98a' : night ? '#121a30' : '#7b93ad'} />
                  </mesh>
                );
              }),
            )}
          </group>
        );
      })}
    </group>
  );
};
