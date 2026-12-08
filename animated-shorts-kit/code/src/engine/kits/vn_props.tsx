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
 * Rich multi-story Vietnamese Tube House (nhà ống phố cổ/phố thị) with textured brick/plaster wall,
 * ground-floor shop sign + roller shutter + awning, 2nd-floor green louvered windows, iron balcony railing,
 * potted balcony plants, and AC outdoor condenser unit.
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
}> = ({
  position,
  width = 4.6,
  height = 5.6,
  depth = 3.0,
  wallColor = '#e6cf9e',
  trimColor = '#c8844c',
  awningColor = '#2f6f73',
  shopName = 'PHỞ BÒ GIA TRUYỀN',
  signBg = '#1f5e4b',
  signFg = '#ffd43b',
  night = false,
  litWindow = false,
}) => {
  const wallTex = React.useMemo(() => makeBrickPlasterTex(wallColor, trimColor, true), [wallColor, trimColor]);
  const signTex = React.useMemo(() => makeMiniShopSign(shopName, signBg, signFg), [shopName, signBg, signFg]);
  const fz = depth / 2 + 0.03;
  return (
    <group position={position}>
      {/* Textured brick & plaster main volume */}
      <mesh position={[0, height / 2, 0]} castShadow receiveShadow>
        <boxGeometry args={[width, height, depth]} />
        <meshToonMaterial map={wallTex ?? undefined} color={night ? '#6a789c' : '#ffffff'} />
      </mesh>
      {/* Roof parapet molding */}
      <mesh position={[0, height + 0.12, 0.05]}>
        <boxGeometry args={[width + 0.16, 0.24, depth + 0.16]} />
        <meshToonMaterial color={trimColor} />
      </mesh>
      {/* Ground-floor recessed glass-and-shutter storefront with interior shelf depth (G=2) */}
      <group position={[0, 1.15, fz]}>
        {/* Outer aluminum door frame */}
        <mesh><boxGeometry args={[width * 0.68, 2.3, 0.12]} /><meshToonMaterial color="#495057" /></mesh>
        {/* Dark recessed interior backdrop */}
        <mesh position={[0, -0.05, 0.065]}><planeGeometry args={[width * 0.58, 2.1]} /><meshBasicMaterial color={night ? '#161d30' : '#3a424d'} /></mesh>
        {/* Top rolled shutter housing box */}
        <mesh position={[0, 0.96, 0.08]}><boxGeometry args={[width * 0.64, 0.24, 0.12]} /><meshToonMaterial color="#868e96" /></mesh>
        {/* Vertical glass door mullions */}
        {[-width * 0.14, width * 0.14].map((mx, mi) => (
          <mesh key={mi} position={[mx, -0.1, 0.075]}><boxGeometry args={[0.04, 1.95, 0.04]} /><meshToonMaterial color="#adb5bd" /></mesh>
        ))}
        {/* Interior silhouette shelves visible through glass */}
        {!night && [0.35, -0.15, -0.65].map((sy, si) => (
          <mesh key={si} position={[0, sy, 0.07]}>
            <planeGeometry args={[width * 0.5, 0.16]} />
            <meshBasicMaterial color={['#e6a23c', '#74c0fc', '#ff8787'][si % 3]} />
          </mesh>
        ))}
      </group>
      {/* Ground-floor shop sign + striped awning */}
      {signTex && (
        <mesh position={[0, 2.68, fz + 0.03]}>
          <planeGeometry args={[width * 0.84, 0.72]} />
          <meshBasicMaterial map={signTex} />
        </mesh>
      )}
      <StripedAwningVN position={[0, 2.22, fz + 0.52]} width={width * 0.88} colorA={awningColor} colorB="#fbf7ee" />
      {/* 2nd-floor balcony slab + iron railing */}
      <mesh position={[0, 3.22, fz + 0.32]} castShadow>
        <boxGeometry args={[width * 0.86, 0.14, 0.68]} />
        <meshToonMaterial color={trimColor} />
      </mesh>
      <mesh position={[0, 3.92, fz + 0.62]}>
        <boxGeometry args={[width * 0.86, 0.05, 0.05]} />
        <meshToonMaterial color="#241726" />
      </mesh>
      {[-0.36, -0.18, 0, 0.18, 0.36].map((u) => (
        <mesh key={u} position={[u * width, 3.58, fz + 0.62]}>
          <boxGeometry args={[0.04, 0.66, 0.04]} />
          <meshToonMaterial color="#241726" />
        </mesh>
      ))}
      {/* 2nd-floor French-VN green louvered windows (cửa chớp xanh) */}
      {[-width * 0.22, width * 0.22].map((wx, idx) => (
        <group key={idx} position={[wx, 4.12, fz]}>
          <mesh><boxGeometry args={[0.88, 1.18, 0.08]} /><meshToonMaterial color="#2b6e4e" /></mesh>
          <mesh position={[0, 0, 0.05]}>
            <planeGeometry args={[0.68, 0.98]} />
            <meshBasicMaterial color={night ? (litWindow ? '#ffe082' : '#182038') : '#8ecae6'} />
          </mesh>
        </group>
      ))}
      {/* AC outdoor condenser unit mounted on facade */}
      <mesh position={[width * 0.34, 3.45, fz + 0.18]} castShadow>
        <boxGeometry args={[0.56, 0.42, 0.28]} />
        <meshToonMaterial color="#d8dce4" />
      </mesh>
      <mesh position={[width * 0.34, 3.45, fz + 0.33]}>
        <circleGeometry args={[0.14, 12]} />
        <meshBasicMaterial color="#2c303a" />
      </mesh>
      {/* Potted balcony plant */}
      <mesh position={[-width * 0.32, 3.45, fz + 0.36]}><cylinderGeometry args={[0.14, 0.1, 0.24, 8]} /><meshToonMaterial color="#c85a3a" /></mesh>
      <mesh position={[-width * 0.32, 3.68, fz + 0.36]}><sphereGeometry args={[0.22, 8, 8]} /><meshToonMaterial color="#37b24d" /></mesh>
    </group>
  );
};

/** Real Polyfork .glb scooters & cars driving smoothly along the street (animated by frame f). */
export const MovingTrafficVN: React.FC<{f: number; zNear?: number; zFar?: number; span?: number}> = ({
  f, zNear = 2.2, zFar = 3.85, span = 30,
}) => {
  const t = f / 30;
  const wrap = (x: number) => ((x % span) + span) % span - span / 2;
  const scooter1X = wrap(-6 + t * 3.4);
  const scooter2X = wrap(8 + t * 2.9);
  const car1X = wrap(5 - t * 3.8);
  const car2X = wrap(-10 - t * 3.2);
  return (
    <group>
      <PolyModel file="rental-scooter-031ee2.glb" position={[scooter1X, 0, zNear]} rotation={[0, Math.PI / 2, 0]} height={1.12} />
      <PolyModel file="rental-scooter-031ee2.glb" position={[scooter2X, 0, zNear + 0.45]} rotation={[0, Math.PI / 2, 0]} height={1.12} />
      <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[car1X, 0, zFar]} rotation={[0, -Math.PI / 2, 0]} height={1.45} />
      <PolyModel file="sound-recording-truck-e85459.glb" position={[car2X, 0, zFar + 0.2]} rotation={[0, -Math.PI / 2, 0]} height={2.25} />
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
 * Seamless 2nd-tier urban skyline & flanking backdrop (prevents abrupt street endings & empty side voids).
 * Spans x = -28..+28 behind the main street row with lighter/hazier atmospheric depth colors.
 */
export const CityBackdropVN: React.FC<{z?: number; night?: boolean}> = ({z = -14.5, night = false}) => {
  const paletteDay = ['#b6c4d4', '#c7c2b8', '#b8cabf', '#d4c3b4', '#aebed0'];
  const paletteNight = ['#1e2948', '#233054', '#1a2440', '#27355c', '#1c2744'];
  const pal = night ? paletteNight : paletteDay;
  const cols = [-26, -21.5, -17, -12.5, -8, -3.5, 1, 5.5, 10, 14.5, 19, 23.5, 27.5];
  return (
    <group>
      {cols.map((bx, i) => {
        const h = 7.5 + ((i * 3 + 1) % 5) * 1.9;
        const w = 4.2 + (i % 2) * 0.6;
        const bz = z - (i % 3) * 2.2;
        return (
          <group key={bx} position={[bx, 0, bz]}>
            <mesh position={[0, h / 2, 0]}>
              <boxGeometry args={[w, h, 3.0]} />
              <meshToonMaterial color={pal[i % pal.length]} />
            </mesh>
            {/* Rooftop water tank / parapet detail so skyline isn't bare boxes */}
            <mesh position={[0, h + 0.14, 0]}>
              <boxGeometry args={[w + 0.15, 0.28, 3.1]} />
              <meshToonMaterial color={night ? '#161f38' : '#8d99ae'} />
            </mesh>
            {i % 2 === 0 && (
              <mesh position={[w * 0.22, h + 0.65, 0]} rotation={[0, 0, Math.PI / 2]}>
                <cylinderGeometry args={[0.32, 0.32, 0.85, 8]} />
                <meshToonMaterial color={night ? '#2c395e' : '#ced4da'} />
              </mesh>
            )}
            {/* Subtle distant window grid */}
            {[2.5, 4.4, 6.3].filter((wy) => wy < h - 0.8).map((wy) =>
              [-w * 0.24, 0, w * 0.24].map((wx, wi) => (
                <mesh key={`${wy}_${wi}`} position={[wx, wy, 1.52]}>
                  <planeGeometry args={[0.55, 0.72]} />
                  <meshBasicMaterial color={night ? '#121a30' : '#7b93ad'} />
                </mesh>
              )),
            )}
          </group>
        );
      })}
    </group>
  );
};
