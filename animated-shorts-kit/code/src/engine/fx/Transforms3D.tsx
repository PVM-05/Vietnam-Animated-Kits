// Shared 3D Visual Transformation primitives for PVM storytelling:
// Build-up / collapse, old -> new morph/swap, crowd -> empty fade, sign swap, moving vehicle convoy.
import React from 'react';

const cl = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const smooth = (t: number) => {
  const x = cl(t);
  return x * x * (3 - 2 * x);
};

/**
 * Animates a 3D structure/prop building up (progress 0->1) or collapsing down (collapse=true).
 */
export const BuildUp3D: React.FC<{
  progress: number;
  collapse?: boolean;
  position?: [number, number, number];
  children: React.ReactNode;
}> = ({progress, collapse = false, position = [0, 0, 0], children}) => {
  const k = smooth(collapse ? 1 - progress : progress);
  if (k <= 0.005) return null;
  const sy = Math.max(0.02, k);
  const tilt = collapse ? (1 - k) * 0.22 : 0;
  return (
    <group position={position} scale={[1, sy, 1]} rotation={[0, 0, tilt]}>
      {children}
    </group>
  );
};

/**
 * Cross-transforms an 'old' 3D state into a 'new' 3D state cleanly via pop scale at `progress` (0..1).
 */
export const StateSwap3D: React.FC<{
  progress: number;
  position?: [number, number, number];
  oldNode: React.ReactNode;
  newNode: React.ReactNode;
}> = ({progress, position = [0, 0, 0], oldNode, newNode}) => {
  const k = cl(progress);
  const showNew = k >= 0.5;
  const sc = showNew ? smooth((k - 0.5) * 2) : smooth(1 - k * 2);
  return (
    <group position={position} scale={[sc, sc, sc]}>
      {showNew ? newNode : oldNode}
    </group>
  );
};

/**
 * Moving low-poly vehicle convoy (cars / motorbikes / trucks) along X or Z axis.
 * Keeps motion continuous so traffic/supply-chain beats never look static (passes S3_STATIC).
 */
export const VehicleStream3D: React.FC<{
  f: number;
  count?: number;
  origin?: [number, number, number];
  length?: number;
  speed?: number;        // m/s (0.2 for traffic jam crawl, 4.0 for fast road)
  dir?: 1 | -1;
  axis?: 'x' | 'z';
  colors?: string[];
}> = ({
  f,
  count = 8,
  origin = [0, 0, 0],
  length = 28,
  speed = 0.6,
  dir = 1,
  axis = 'x',
  colors = ['#d0532f', '#2f6f73', '#f2b234', '#5b7fb5', '#ece0c6', '#c8432a'],
}) => {
  const t = f / 30;
  const spacing = length / Math.max(1, count);
  return (
    <group position={origin}>
      {Array.from({length: count}, (_, i) => {
        const raw = ((i * spacing + t * speed * dir) % length + length) % length - length / 2;
        const pos: [number, number, number] = axis === 'x' ? [raw, 0, (i % 2 === 0 ? -0.9 : 0.9)] : [(i % 2 === 0 ? -0.9 : 0.9), 0, raw];
        const rotY = axis === 'x' ? (dir > 0 ? 0 : Math.PI) : (dir > 0 ? -Math.PI / 2 : Math.PI / 2);
        const col = colors[i % colors.length];
        return (
          <group key={i} position={pos} rotation={[0, rotY, 0]}>
            {/* Body */}
            <mesh position={[0, 0.45, 0]} castShadow>
              <boxGeometry args={[2.1, 0.55, 1.05]} />
              <meshToonMaterial color={col} />
            </mesh>
            {/* Cabin */}
            <mesh position={[-0.1, 0.92, 0]} castShadow>
              <boxGeometry args={[1.15, 0.45, 0.92]} />
              <meshToonMaterial color="#dbe8f0" />
            </mesh>
            {/* Wheels */}
            {[-0.65, 0.65].map((wx) =>
              [-0.52, 0.52].map((wz) => (
                <mesh key={`${wx}_${wz}`} position={[wx, 0.22, wz]} rotation={[Math.PI / 2, 0, 0]}>
                  <cylinderGeometry args={[0.22, 0.22, 0.16, 10]} />
                  <meshBasicMaterial color="#241726" />
                </mesh>
              )),
            )}
          </group>
        );
      })}
    </group>
  );
};
