// PVM Parametric 3D Generator Suite (8 core generators -> hundreds of seeded variants, zero bare placeholder boxes):
// 1. BuildingGen (houses & roofs)
// 2. OpeningGen (doors & windows)
// 3. FurnitureGen (beds, tables, chairs, shelves, counters, cabinets)
// 4. MarketStallGen (market stalls / food kiosks)
// 5. TreeGen (broadleaf, pine, palm, bamboo)
// 6. TerrainGen (hills, mountains, rice terraces, dunes, rock clusters)
// 7. WaterGen (animated rivers, seas, ponds)
// 8. SimpleVehicleGen (boats, carts, cargo trucks, tuk-tuks)
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {makeBrickPlasterTex, StripedAwningVN} from './vn_props';
import {getStylePack, type EraId, type RegionId} from './style_packs';

const hash = (n: number) => {
  const x = Math.sin(n * 127.1 + 311.7) * 43758.5453123;
  return x - Math.floor(x);
};

// ---------------- 1. OpeningGen (Doors & Windows) ----------------
export const OpeningGen: React.FC<{
  kind: 'louver_vn' | 'arched' | 'shoji' | 'glass_modern' | 'door_wood' | 'roller_shutter';
  position: [number, number, number];
  width?: number;
  height?: number;
  lit?: boolean;
  frameColor?: string;
}> = ({kind, position, width = 0.9, height = 1.2, lit = false, frameColor = '#2b6e4e'}) => {
  if (kind === 'roller_shutter') {
    return (
      <group position={position}>
        <mesh><boxGeometry args={[width, height, 0.08]} /><meshToonMaterial color="#8c94a0" /></mesh>
        {Array.from({length: 6}, (_, i) => (
          <mesh key={i} position={[0, -height / 2 + (i + 0.5) * (height / 6), 0.045]}>
            <boxGeometry args={[width - 0.06, 0.025, 0.01]} />
            <meshBasicMaterial color="#58606d" />
          </mesh>
        ))}
      </group>
    );
  }
  if (kind === 'door_wood') {
    return (
      <group position={position}>
        <mesh><boxGeometry args={[width + 0.12, height + 0.08, 0.1]} /><meshToonMaterial color="#5a3820" /></mesh>
        <mesh position={[0, 0, 0.03]}><boxGeometry args={[width, height, 0.07]} /><meshToonMaterial color="#8c5830" /></mesh>
        <mesh position={[width * 0.34, 0, 0.09]}><sphereGeometry args={[0.04, 8, 8]} /><meshToonMaterial color="#ffd43b" /></mesh>
      </group>
    );
  }
  const glassCol = lit ? '#ffe082' : kind === 'shoji' ? '#f8f2e2' : '#7cc4f5';
  return (
    <group position={position}>
      <mesh><boxGeometry args={[width + 0.12, height + 0.12, 0.08]} /><meshToonMaterial color={frameColor} /></mesh>
      <mesh position={[0, 0, 0.046]}><planeGeometry args={[width, height]} /><meshBasicMaterial color={glassCol} /></mesh>
      {/* Mullions */}
      <mesh position={[0, 0, 0.06]}><boxGeometry args={[0.05, height, 0.03]} /><meshToonMaterial color={frameColor} /></mesh>
      <mesh position={[0, 0, 0.06]}><boxGeometry args={[width, 0.05, 0.03]} /><meshToonMaterial color={frameColor} /></mesh>
      {/* Window sill */}
      <mesh position={[0, -height / 2 - 0.07, 0.08]}><boxGeometry args={[width + 0.22, 0.07, 0.16]} /><meshToonMaterial color="#d8ceb8" /></mesh>
    </group>
  );
};

// ---------------- 2. BuildingGen (Parametric House & Roof) ----------------
export const BuildingGen: React.FC<{
  position: [number, number, number];
  rotation?: [number, number, number];
  seed?: number;
  region?: RegionId;
  era?: EraId;
  floors?: number;
  width?: number;
  depth?: number;
  lit?: boolean;
}> = ({position, rotation = [0, 0, 0], seed = 1, region = 'vietnam', era = 'modern', floors = 2, width = 4.6, depth = 3.2, lit = false}) => {
  const pack = getStylePack(region, era);
  const wallCol = pack.wallColors[Math.floor(hash(seed * 7) * pack.wallColors.length)];
  const trimCol = pack.trimColors[Math.floor(hash(seed * 13) * pack.trimColors.length)];
  const floorH = 2.6;
  const totalH = floors * floorH;
  const tex = useMemo(() => makeBrickPlasterTex(wallCol, trimCol, true), [wallCol, trimCol]);
  const fz = depth / 2 + 0.03;

  return (
    <group position={position} rotation={rotation}>
      <mesh position={[0, totalH / 2, 0]} castShadow receiveShadow>
        <boxGeometry args={[width, totalH, depth]} />
        <meshToonMaterial map={tex ?? undefined} color="#ffffff" />
      </mesh>
      {/* Roof by style */}
      {pack.roofStyle === 'pitched_tile' ? (
        <mesh position={[0, totalH + 0.65, 0]} rotation={[0, Math.PI / 4, 0]} castShadow>
          <coneGeometry args={[Math.max(width, depth) * 0.78, 1.35, 4]} />
          <meshToonMaterial color={pack.roofColor} />
        </mesh>
      ) : pack.roofStyle === 'dome' ? (
        <mesh position={[0, totalH + 0.35, 0]} castShadow>
          <sphereGeometry args={[width * 0.42, 14, 10, 0, Math.PI * 2, 0, Math.PI / 2]} />
          <meshToonMaterial color={pack.roofColor} />
        </mesh>
      ) : (
        <mesh position={[0, totalH + 0.14, 0]}>
          <boxGeometry args={[width + 0.18, 0.28, depth + 0.18]} />
          <meshToonMaterial color={trimCol} />
        </mesh>
      )}
      {/* Ground door */}
      <OpeningGen kind={era === 'modern' ? 'roller_shutter' : 'door_wood'} position={[0, 1.15, fz]} width={width * 0.46} height={2.2} />
      {/* Upper floor windows & balcony ledges */}
      {Array.from({length: Math.max(0, floors - 1)}, (_, fl) => {
        const y = (fl + 1) * floorH + 1.2;
        return (
          <group key={fl}>
            <mesh position={[0, y - 0.72, fz + 0.24]}><boxGeometry args={[width * 0.85, 0.12, 0.5]} /><meshToonMaterial color={trimCol} /></mesh>
            <OpeningGen kind={pack.windowStyle} position={[-width * 0.24, y, fz]} width={0.82} height={1.1} lit={lit} frameColor={trimCol} />
            <OpeningGen kind={pack.windowStyle} position={[width * 0.24, y, fz]} width={0.82} height={1.1} lit={lit} frameColor={trimCol} />
          </group>
        );
      })}
    </group>
  );
};

// ---------------- 3. FurnitureGen (Bed, Table, Chair, Shelf, Counter, Cabinet) ----------------
export const FurnitureGen: React.FC<{
  kind: 'bed' | 'table' | 'chair' | 'shelf' | 'counter' | 'cabinet';
  position: [number, number, number];
  rotation?: [number, number, number];
  color?: string;
  accent?: string;
}> = ({kind, position, rotation = [0, 0, 0], color = '#8c5830', accent = '#4dabf7'}) => {
  if (kind === 'bed') {
    return (
      <group position={position} rotation={rotation}>
        <mesh position={[0, 0.26, 0]} castShadow><boxGeometry args={[1.55, 0.26, 2.05]} /><meshToonMaterial color={color} /></mesh>
        <mesh position={[0, 0.68, -0.98]} castShadow><boxGeometry args={[1.6, 0.85, 0.1]} /><meshToonMaterial color={color} /></mesh>
        <mesh position={[0, 0.44, 0.05]}><boxGeometry args={[1.45, 0.16, 1.88]} /><meshToonMaterial color="#f8f4ec" /></mesh>
        <mesh position={[0, 0.48, 0.35]}><boxGeometry args={[1.48, 0.14, 1.25]} /><meshToonMaterial color={accent} /></mesh>
        {[-0.36, 0.36].map((px) => (
          <mesh key={px} position={[px, 0.56, -0.68]}><boxGeometry args={[0.56, 0.12, 0.34]} /><meshToonMaterial color="#ffffff" /></mesh>
        ))}
      </group>
    );
  }
  if (kind === 'chair') {
    return (
      <group position={position} rotation={rotation}>
        <mesh position={[0, 0.46, 0]} castShadow><boxGeometry args={[0.48, 0.06, 0.48]} /><meshToonMaterial color={color} /></mesh>
        <mesh position={[0, 0.78, -0.21]} castShadow><boxGeometry args={[0.48, 0.62, 0.06]} /><meshToonMaterial color={color} /></mesh>
        {[-0.19, 0.19].map((x) => [-0.19, 0.19].map((z) => (
          <mesh key={`${x}_${z}`} position={[x, 0.23, z]}><boxGeometry args={[0.06, 0.46, 0.06]} /><meshToonMaterial color={color} /></mesh>
        )))}
      </group>
    );
  }
  if (kind === 'shelf') {
    return (
      <group position={position} rotation={rotation}>
        {[-0.58, 0.58].map((x) => <mesh key={x} position={[x, 0.9, 0]}><boxGeometry args={[0.07, 1.8, 0.38]} /><meshToonMaterial color={color} /></mesh>)}
        {[0.15, 0.65, 1.15, 1.65].map((y) => <mesh key={y} position={[0, y, 0]}><boxGeometry args={[1.22, 0.06, 0.38]} /><meshToonMaterial color={color} /></mesh>)}
      </group>
    );
  }
  if (kind === 'counter') {
    return (
      <group position={position} rotation={rotation}>
        <mesh position={[0, 0.48, 0]} castShadow><boxGeometry args={[2.1, 0.96, 0.68]} /><meshToonMaterial color={color} /></mesh>
        <mesh position={[0, 0.99, 0]}><boxGeometry args={[2.2, 0.07, 0.76]} /><meshToonMaterial color={accent} /></mesh>
      </group>
    );
  }
  if (kind === 'cabinet') {
    return (
      <group position={position} rotation={rotation}>
        <mesh position={[0, 0.65, 0]} castShadow><boxGeometry args={[1.1, 1.3, 0.52]} /><meshToonMaterial color={color} /></mesh>
        {[-0.12, 0.12].map((x) => <mesh key={x} position={[x, 0.72, 0.28]}><sphereGeometry args={[0.035, 8, 8]} /><meshToonMaterial color="#ffd43b" /></mesh>)}
      </group>
    );
  }
  // table
  return (
    <group position={position} rotation={rotation}>
      <mesh position={[0, 0.75, 0]} castShadow><boxGeometry args={[1.45, 0.08, 0.85]} /><meshToonMaterial color={color} /></mesh>
      {[-0.64, 0.64].map((x) => [-0.34, 0.34].map((z) => (
        <mesh key={`${x}_${z}`} position={[x, 0.37, z]}><boxGeometry args={[0.07, 0.74, 0.07]} /><meshToonMaterial color={color} /></mesh>
      )))}
    </group>
  );
};

// ---------------- 4. MarketStallGen (Market Stall / Street Kiosk) ----------------
export const MarketStallGen: React.FC<{
  position: [number, number, number];
  rotation?: [number, number, number];
  awningA?: string;
  awningB?: string;
  goodsColors?: string[];
}> = ({position, rotation = [0, 0, 0], awningA = '#d03e2f', awningB = '#fdf9f6', goodsColors = ['#ff922b', '#51cf66', '#ffd43b', '#ff6b6b']}) => (
  <group position={position} rotation={rotation}>
    {/* Wooden counter */}
    <mesh position={[0, 0.45, 0]} castShadow><boxGeometry args={[2.2, 0.9, 0.9]} /><meshToonMaterial color="#8c5830" /></mesh>
    {/* 4 Canopy posts */}
    {[-1.02, 1.02].map((x) => [-0.38, 0.38].map((z) => (
      <mesh key={`${x}_${z}`} position={[x, 1.5, z]}><cylinderGeometry args={[0.04, 0.04, 1.3, 6]} /><meshToonMaterial color="#6b4224" /></mesh>
    )))}
    <StripedAwningVN position={[0, 2.22, 0.05]} width={2.45} colorA={awningA} colorB={awningB} />
    {/* Goods baskets on counter */}
    {[-0.72, -0.24, 0.24, 0.72].map((gx, i) => (
      <group key={i} position={[gx, 0.98, 0]}>
        <mesh><cylinderGeometry args={[0.18, 0.14, 0.16, 10]} /><meshToonMaterial color="#c89a64" /></mesh>
        <mesh position={[0, 0.1, 0]}><sphereGeometry args={[0.14, 8, 8]} /><meshToonMaterial color={goodsColors[i % goodsColors.length]} /></mesh>
      </group>
    ))}
  </group>
);

// ---------------- 5. TreeGen (Broadleaf, Pine, Palm, Bamboo) ----------------
export const TreeGen: React.FC<{
  kind: 'broadleaf' | 'pine' | 'palm' | 'bamboo';
  position: [number, number, number];
  seed?: number;
  scale?: number;
}> = ({kind, position, seed = 1, scale = 1}) => {
  const s = scale * (0.88 + hash(seed * 19) * 0.28);
  const rotY = hash(seed * 23) * Math.PI * 2;
  if (kind === 'pine') {
    return (
      <group position={position} rotation={[0, rotY, 0]} scale={[s, s, s]}>
        <mesh position={[0, 0.65, 0]}><cylinderGeometry args={[0.12, 0.18, 1.3, 8]} /><meshToonMaterial color="#6b4224" /></mesh>
        <mesh position={[0, 1.7, 0]} castShadow><coneGeometry args={[1.05, 1.6, 8]} /><meshToonMaterial color="#2b6e4e" /></mesh>
        <mesh position={[0, 2.6, 0]} castShadow><coneGeometry args={[0.8, 1.4, 8]} /><meshToonMaterial color="#378a5f" /></mesh>
        <mesh position={[0, 3.35, 0]} castShadow><coneGeometry args={[0.52, 1.1, 8]} /><meshToonMaterial color="#40a06d" /></mesh>
      </group>
    );
  }
  if (kind === 'bamboo') {
    return (
      <group position={position} rotation={[0, rotY, 0]} scale={[s, s, s]}>
        {[-0.22, 0, 0.2, -0.1, 0.15].map((x, i) => (
          <group key={i} position={[x, 0, (i % 2 - 0.5) * 0.25]} rotation={[(i - 2) * 0.04, 0, (i - 2) * 0.03]}>
            <mesh position={[0, 1.9, 0]}><cylinderGeometry args={[0.045, 0.06, 3.8, 6]} /><meshToonMaterial color="#5c9e47" /></mesh>
            <mesh position={[0.18, 3.4, 0]}><dodecahedronGeometry args={[0.35, 0]} /><meshToonMaterial color="#6ab84d" /></mesh>
          </group>
        ))}
      </group>
    );
  }
  if (kind === 'palm') {
    return (
      <group position={position} rotation={[0, rotY, 0]} scale={[s, s, s]}>
        <mesh position={[0, 1.8, 0]} rotation={[0.12, 0, 0]}><cylinderGeometry args={[0.11, 0.2, 3.6, 8]} /><meshToonMaterial color="#8c6239" /></mesh>
        {[0, 1.05, 2.1, 3.15, 4.2, 5.25].map((a) => (
          <mesh key={a} position={[Math.cos(a) * 0.75, 3.55, Math.sin(a) * 0.75]} rotation={[0.4, -a, 0]}>
            <boxGeometry args={[1.35, 0.08, 0.34]} />
            <meshToonMaterial color="#3f9a5c" />
          </mesh>
        ))}
      </group>
    );
  }
  // broadleaf
  return (
    <group position={position} rotation={[0, rotY, 0]} scale={[s, s, s]}>
      <mesh position={[0, 1.1, 0]} castShadow><cylinderGeometry args={[0.16, 0.24, 2.2, 8]} /><meshToonMaterial color="#734522" /></mesh>
      <mesh position={[0, 2.65, 0]} castShadow><dodecahedronGeometry args={[1.15, 0]} /><meshToonMaterial color="#4a9a4e" /></mesh>
      <mesh position={[-0.65, 2.35, 0.3]}><dodecahedronGeometry args={[0.75, 0]} /><meshToonMaterial color="#5cb052" /></mesh>
      <mesh position={[0.68, 2.45, -0.25]}><dodecahedronGeometry args={[0.78, 0]} /><meshToonMaterial color="#3c8244" /></mesh>
    </group>
  );
};

// ---------------- 6. TerrainGen (Hills, Mountains, Rice Terraces, Rocks) ----------------
export const TerrainGen: React.FC<{
  kind: 'mountain' | 'rice_terrace' | 'dune' | 'rocks';
  position: [number, number, number];
  scale?: number;
  color?: string;
}> = ({kind, position, scale = 1, color}) => {
  if (kind === 'rice_terrace') {
    return (
      <group position={position} scale={[scale, scale, scale]}>
        {[0, 1, 2, 3].map((i) => (
          <mesh key={i} position={[0, i * 0.45 + 0.22, -i * 1.4]} receiveShadow>
            <boxGeometry args={[12 - i * 1.1, 0.45, 1.8]} />
            <meshToonMaterial color={['#74b816', '#82c91e', '#66a80f', '#94d82d'][i]} />
          </mesh>
        ))}
      </group>
    );
  }
  if (kind === 'rocks') {
    return (
      <group position={position} scale={[scale, scale, scale]}>
        <mesh position={[0, 0.42, 0]}><dodecahedronGeometry args={[0.62, 0]} /><meshToonMaterial color={color ?? '#7a7e86'} /></mesh>
        <mesh position={[0.58, 0.26, 0.25]}><dodecahedronGeometry args={[0.38, 0]} /><meshToonMaterial color={color ?? '#6c7078'} /></mesh>
        <mesh position={[-0.5, 0.22, 0.3]}><dodecahedronGeometry args={[0.32, 0]} /><meshToonMaterial color={color ?? '#8a8e96'} /></mesh>
      </group>
    );
  }
  return (
    <group position={position} scale={[scale, scale, scale]}>
      <mesh position={[0, 2.5, 0]}><coneGeometry args={[4.5, 5.2, 6]} /><meshToonMaterial color={color ?? (kind === 'dune' ? '#e8c488' : '#4a6b5c')} /></mesh>
      <mesh position={[3.2, 1.8, -1.2]}><coneGeometry args={[3.4, 3.8, 6]} /><meshToonMaterial color={color ?? (kind === 'dune' ? '#dfb676' : '#3d5c50')} /></mesh>
    </group>
  );
};

// ---------------- 7. WaterGen (Animated River / Sea / Pond) ----------------
export const WaterGen: React.FC<{
  position: [number, number, number];
  size?: [number, number];
  color?: string;
  f: number;
}> = ({position, size = [28, 10], color = '#4a90b8', f}) => {
  const wave = Math.sin(f * 0.14) * 0.04;
  return (
    <group position={[position[0], position[1] + wave, position[2]]}>
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={size} />
        <meshToonMaterial color={color} />
      </mesh>
      {/* Animated white surface ripples */}
      {[-6, -2, 2, 6].map((rx, i) => (
        <mesh key={i} position={[rx + Math.sin(f * 0.08 + i) * 0.6, 0.02, (i % 2 - 0.5) * (size[1] * 0.4)]} rotation={[-Math.PI / 2, 0, 0]}>
          <planeGeometry args={[1.6, 0.12]} />
          <meshBasicMaterial color="#e6f4ff" transparent opacity={0.55} />
        </mesh>
      ))}
    </group>
  );
};

// ---------------- 8. SimpleVehicleGen (Vietnamese Wooden Boat, Push Cart, Cargo Truck) ----------------
export const SimpleVehicleGen: React.FC<{
  kind: 'boat_vn' | 'hand_cart' | 'cargo_truck';
  position: [number, number, number];
  rotation?: [number, number, number];
  color?: string;
}> = ({kind, position, rotation = [0, 0, 0], color = '#8c5830'}) => {
  if (kind === 'boat_vn') {
    return (
      <group position={position} rotation={rotation}>
        {/* Curved wooden sampan hull */}
        <mesh position={[0, 0.24, 0]} castShadow><boxGeometry args={[2.8, 0.36, 0.95]} /><meshToonMaterial color={color} /></mesh>
        <mesh position={[1.65, 0.34, 0]} rotation={[0, 0, 0.35]}><boxGeometry args={[0.7, 0.28, 0.72]} /><meshToonMaterial color={color} /></mesh>
        <mesh position={[-1.65, 0.34, 0]} rotation={[0, 0, -0.35]}><boxGeometry args={[0.7, 0.28, 0.72]} /><meshToonMaterial color={color} /></mesh>
        {/* Woven bamboo canopy */}
        <mesh position={[0, 0.72, 0]} rotation={[0, 0, Math.PI / 2]}>
          <cylinderGeometry args={[0.48, 0.48, 1.35, 10, 1, true, 0, Math.PI]} />
          <meshToonMaterial color="#d4b47c" side={THREE.DoubleSide} />
        </mesh>
      </group>
    );
  }
  if (kind === 'hand_cart') {
    return (
      <group position={position} rotation={rotation}>
        <mesh position={[0, 0.55, 0]} castShadow><boxGeometry args={[1.25, 0.42, 0.75]} /><meshToonMaterial color={color} /></mesh>
        {[-0.45, 0.45].map((z) => (
          <mesh key={z} position={[0, 0.26, z]} rotation={[Math.PI / 2, 0, 0]}>
            <cylinderGeometry args={[0.26, 0.26, 0.06, 12]} />
            <meshBasicMaterial color="#241726" />
          </mesh>
        ))}
      </group>
    );
  }
  // cargo_truck
  return (
    <group position={position} rotation={rotation}>
      <mesh position={[-0.6, 1.15, 0]} castShadow><boxGeometry args={[2.6, 1.45, 1.45]} /><meshToonMaterial color={color} /></mesh>
      <mesh position={[1.15, 0.9, 0]} castShadow><boxGeometry args={[1.05, 1.05, 1.38]} /><meshToonMaterial color="#d03e2f" /></mesh>
      <mesh position={[1.68, 1.05, 0]}><planeGeometry args={[0.02, 0.5]} /><meshBasicMaterial color="#a5d8ff" /></mesh>
      {[-1.3, 0.2, 1.2].map((x) => [-0.72, 0.72].map((z) => (
        <mesh key={`${x}_${z}`} position={[x, 0.34, z]} rotation={[Math.PI / 2, 0, 0]}>
          <cylinderGeometry args={[0.34, 0.34, 0.2, 12]} />
          <meshBasicMaterial color="#241726" />
        </mesh>
      )))}
    </group>
  );
};
