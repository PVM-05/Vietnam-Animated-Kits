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
            {/* Lower chassis + bumpers */}
            <mesh position={[0, 0.42, 0]} castShadow>
              <boxGeometry args={[2.2, 0.44, 1.08]} />
              <meshToonMaterial color={col} />
            </mesh>
            <mesh position={[1.12, 0.3, 0]}><boxGeometry args={[0.08, 0.16, 1.06]} /><meshToonMaterial color="#343844" /></mesh>
            <mesh position={[-1.12, 0.3, 0]}><boxGeometry args={[0.08, 0.16, 1.06]} /><meshToonMaterial color="#343844" /></mesh>
            {/* Cabin body + recessed dark-tinted windshield & side windows */}
            <mesh position={[-0.12, 0.84, 0]} castShadow>
              <boxGeometry args={[1.18, 0.42, 0.94]} />
              <meshToonMaterial color={col} />
            </mesh>
            <mesh position={[0.48, 0.82, 0]} rotation={[0, 0, -0.22]}>
              <boxGeometry args={[0.06, 0.36, 0.84]} />
              <meshToonMaterial color="#9ad0ec" />
            </mesh>
            <mesh position={[-0.72, 0.82, 0]} rotation={[0, 0, 0.18]}>
              <boxGeometry args={[0.06, 0.34, 0.84]} />
              <meshToonMaterial color="#8bc2df" />
            </mesh>
            {[-0.48, 0.48].map((wz) => (
              <mesh key={wz} position={[-0.12, 0.84, wz]}>
                <boxGeometry args={[0.96, 0.28, 0.03]} />
                <meshToonMaterial color="#9ad0ec" />
              </mesh>
            ))}
            {/* Headlights (front) & Taillights (rear) */}
            {[-0.34, 0.34].map((lz) => (
              <React.Fragment key={lz}>
                <mesh position={[1.11, 0.46, lz]}><boxGeometry args={[0.04, 0.12, 0.18]} /><meshBasicMaterial color="#fff3a8" /></mesh>
                <mesh position={[-1.11, 0.46, lz]}><boxGeometry args={[0.04, 0.12, 0.18]} /><meshBasicMaterial color="#e03131" /></mesh>
              </React.Fragment>
            ))}
            {/* Wheels with silver hubcaps */}
            {[-0.68, 0.68].map((wx) =>
              [-0.54, 0.54].map((wz) => (
                <group key={`${wx}_${wz}`} position={[wx, 0.22, wz]} rotation={[Math.PI / 2, 0, 0]}>
                  <mesh><cylinderGeometry args={[0.22, 0.22, 0.16, 12]} /><meshBasicMaterial color="#241726" /></mesh>
                  <mesh><cylinderGeometry args={[0.11, 0.11, 0.17, 10]} /><meshToonMaterial color="#d8dce4" /></mesh>
                </group>
              )),
            )}
          </group>
        );
      })}
    </group>
  );
};
