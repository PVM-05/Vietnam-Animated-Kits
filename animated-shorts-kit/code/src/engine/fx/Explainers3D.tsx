// Shared 3D Explainers & Quantity Visualizers for PVM (abstract, quantity, history, psychology beats):
// 1. GrowingStack3D (money/crates/bars that grow or shrink with progress)
// 2. CompareScale3D (side-by-side 3D comparison columns with labels)
// 3. MapRoute3D (3D stylized map slab with animated route line & pins)
// 4. TimelineBar3D (in-world 3D milestone bar)
// 5. CutawayBox3D (transparent-front cutaway container showing inner mechanism/contents)
import React, {useMemo} from 'react';
import * as THREE from 'three';

const cl = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));

function makeLabelTex(text: string, bg = '#241726', fg = '#fdf9f6'): THREE.CanvasTexture | null {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas');
  c.width = 512;
  c.height = 96;
  const ctx = c.getContext('2d')!;
  ctx.fillStyle = bg;
  ctx.beginPath();
  ctx.roundRect(6, 6, 500, 84, 16);
  ctx.fill();
  ctx.fillStyle = fg;
  ctx.font = '900 38px "Be Vietnam Pro", sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(text, 256, 50, 476);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.needsUpdate = true;
  return tex;
}

/** Growing or shrinking stack of 3D blocks (money bundles, boxes, units). */
export const GrowingStack3D: React.FC<{
  position?: [number, number, number];
  maxItems?: number;
  progress: number;
  color?: string;
  itemSize?: [number, number, number];
}> = ({position = [0, 0, 0], maxItems = 12, progress, color = '#f2b234', itemSize = [0.65, 0.16, 0.42]}) => {
  const shown = Math.max(1, Math.round(cl(progress) * maxItems));
  return (
    <group position={position}>
      {Array.from({length: shown}, (_, i) => (
        <mesh key={i} position={[((i % 2) - 0.5) * 0.03, itemSize[1] * (i + 0.5), 0]} castShadow>
          <boxGeometry args={itemSize} />
          <meshToonMaterial color={color} />
        </mesh>
      ))}
    </group>
  );
};

/** Side-by-side 3D bar comparison (great for 'quantity' and 'abstract' beats). */
export const CompareScale3D: React.FC<{
  position?: [number, number, number];
  leftLabel: string;
  rightLabel: string;
  leftVal: number;    // 0..1 normalized height
  rightVal: number;   // 0..1 normalized height
  progress: number;   // 0..1 reveal
  maxH?: number;
  leftColor?: string;
  rightColor?: string;
}> = ({
  position = [0, 0, 0],
  leftLabel,
  rightLabel,
  leftVal,
  rightVal,
  progress,
  maxH = 2.6,
  leftColor = '#4DABF7',
  rightColor = '#FF922B',
}) => {
  const k = cl(progress);
  const hL = Math.max(0.12, leftVal * maxH * k);
  const hR = Math.max(0.12, rightVal * maxH * k);
  const texL = useMemo(() => makeLabelTex(leftLabel, '#1f2b3a', '#fdf9f6'), [leftLabel]);
  const texR = useMemo(() => makeLabelTex(rightLabel, '#3b2016', '#fdf9f6'), [rightLabel]);
  const isBattery = /PIN|BATTERY/i.test(leftLabel + rightLabel);
  return (
    <group position={position}>
      {/* Base plinth */}
      <mesh position={[0, 0.08, 0]}>
        <boxGeometry args={[3.2, 0.16, 1.1]} />
        <meshToonMaterial color="#2b2920" />
      </mesh>
      {/* Left bar */}
      <mesh position={[-0.75, 0.16 + hL / 2, 0]} castShadow>
        <boxGeometry args={[0.85, hL, 0.72]} />
        <meshToonMaterial color={leftColor} />
      </mesh>
      {isBattery && (
        <group position={[-0.75, 0.16, 0]}>
          <mesh position={[0, hL + 0.07, 0]}><boxGeometry args={[0.38, 0.14, 0.36]} /><meshToonMaterial color="#adb5bd" /></mesh>
          {[0.25, 0.5, 0.75].map((frac) => (
            <mesh key={frac} position={[0, hL * frac, 0.365]}>
              <planeGeometry args={[0.78, 0.04]} />
              <meshBasicMaterial color="#1f2532" />
            </mesh>
          ))}
        </group>
      )}
      {texL && (
        <mesh position={[-0.75, 0.16 + hL + (isBattery ? 0.44 : 0.34), 0.05]}>
          <planeGeometry args={[1.25, 0.38]} />
          <meshBasicMaterial map={texL} transparent />
        </mesh>
      )}
      {/* Right bar */}
      <mesh position={[0.75, 0.16 + hR / 2, 0]} castShadow>
        <boxGeometry args={[0.85, hR, 0.72]} />
        <meshToonMaterial color={rightColor} />
      </mesh>
      {isBattery && (
        <mesh position={[0.75, 0.16 + hR + 0.06, 0]}><boxGeometry args={[0.38, 0.12, 0.36]} /><meshToonMaterial color="#adb5bd" /></mesh>
      )}
      {texR && (
        <mesh position={[0.75, 0.16 + hR + (isBattery ? 0.44 : 0.34), 0.05]}>
          <planeGeometry args={[1.25, 0.38]} />
          <meshBasicMaterial map={texR} transparent />
        </mesh>
      )}
    </group>
  );
};

/** Stylized 3D map board with animated route dots from point A -> B and optional header title. */
export const MapRoute3D: React.FC<{
  position?: [number, number, number];
  rotation?: [number, number, number];
  progress: number;
  width?: number;
  height?: number;
  routeColor?: string;
  title?: string;
}> = ({position = [0, 1.5, 0], rotation = [0, 0, 0], progress, width = 3.2, height = 2.0, routeColor = '#ff6b35', title}) => {
  const steps = 14;
  const active = Math.max(1, Math.round(cl(progress) * steps));
  const titleTex = useMemo(() => (title ? makeLabelTex(title, '#241726', '#ffd43b') : null), [title]);
  const isTelecom = Boolean(title && /SÓNG|SIGNAL|QUÁ TẢI/i.test(title));
  return (
    <group position={position} rotation={rotation}>
      {/* Map board */}
      <mesh>
        <boxGeometry args={[width, height, 0.12]} />
        <meshToonMaterial color={isTelecom ? '#1d2b44' : '#e8dec4'} />
      </mesh>
      {titleTex && (
        <mesh position={[0, height / 2 + 0.28, 0.08]}>
          <planeGeometry args={[width * 0.85, 0.44]} />
          <meshBasicMaterial map={titleTex} transparent />
        </mesh>
      )}
      {isTelecom ? (
        <group position={[0, 0, 0.09]}>
          {/* 3D Telecom Tower (red-white lattice) */}
          <mesh position={[0, -0.15, 0]}><coneGeometry args={[0.32, 1.3, 4]} /><meshToonMaterial color="#e9ecef" /></mesh>
          <mesh position={[0, 0.22, 0.02]}><cylinderGeometry args={[0.04, 0.12, 0.45, 6]} /><meshToonMaterial color="#e03131" /></mesh>
          <mesh position={[0, 0.52, 0.04]}><sphereGeometry args={[0.1, 10, 10]} /><meshBasicMaterial color="#ff4d4f" /></mesh>
          {/* Radiating red overload signal rings */}
          {[0.38, 0.68, 0.98].map((r, ri) => (
            <mesh key={ri} position={[0, 0.32, 0.02]}>
              <ringGeometry args={[r - 0.035, r, 24]} />
              <meshBasicMaterial color={ri === 0 ? '#ffd43b' : '#ff4d4f'} transparent opacity={0.85 - ri * 0.2} />
            </mesh>
          ))}
          {/* Left & right overloaded phone icons */}
          {[-1.08, 1.08].map((px, pi) => (
            <group key={pi} position={[px, -0.18, 0.02]}>
              <mesh><boxGeometry args={[0.34, 0.56, 0.04]} /><meshToonMaterial color="#212529" /></mesh>
              <mesh position={[0, 0, 0.03]}><planeGeometry args={[0.26, 0.42]} /><meshBasicMaterial color="#ff6b6b" /></mesh>
              <mesh position={[0, 0.05, 0.04]}><boxGeometry args={[0.05, 0.18, 0.01]} /><meshBasicMaterial color="#ffffff" /></mesh>
              <mesh position={[0, -0.1, 0.04]}><boxGeometry args={[0.05, 0.05, 0.01]} /><meshBasicMaterial color="#ffffff" /></mesh>
            </group>
          ))}
        </group>
      ) : (
        <>
          {/* Stylized water band */}
          <mesh position={[0, -0.15, 0.07]}>
            <planeGeometry args={[width * 0.88, height * 0.35]} />
            <meshBasicMaterial color="#73b8d9" />
          </mesh>
          {/* Animated route dots */}
          {Array.from({length: active}, (_, i) => {
            const u = i / (steps - 1);
            const x = (u - 0.5) * width * 0.72;
            const y = Math.sin(u * Math.PI * 1.3) * height * 0.24;
            return (
              <mesh key={i} position={[x, y, 0.1]}>
                <sphereGeometry args={[i === active - 1 ? 0.11 : 0.055, 10, 10]} />
                <meshBasicMaterial color={i === active - 1 ? '#FFD43B' : routeColor} />
              </mesh>
            );
          })}
        </>
      )}
    </group>
  );
};

/** Cutaway showcase box with open front so viewers can see inside (devices, rooms, safes). */
export const CutawayBox3D: React.FC<{
  position?: [number, number, number];
  size?: [number, number, number];
  wallColor?: string;
  children?: React.ReactNode;
}> = ({position = [0, 0, 0], size = [2.4, 1.8, 1.4], wallColor = '#d8ceb8', children}) => {
  const [w, h, d] = size;
  const t = 0.09;
  return (
    <group position={position}>
      {/* Floor */}
      <mesh position={[0, t / 2, 0]}><boxGeometry args={[w, t, d]} /><meshToonMaterial color="#8a7a68" /></mesh>
      {/* Back wall */}
      <mesh position={[0, h / 2, -d / 2 + t / 2]}><boxGeometry args={[w, h, t]} /><meshToonMaterial color={wallColor} /></mesh>
      {/* Left & right walls */}
      <mesh position={[-w / 2 + t / 2, h / 2, 0]}><boxGeometry args={[t, h, d]} /><meshToonMaterial color={wallColor} /></mesh>
      <mesh position={[w / 2 - t / 2, h / 2, 0]}><boxGeometry args={[t, h, d]} /><meshToonMaterial color={wallColor} /></mesh>
      {/* Inner contents */}
      <group position={[0, t, 0]}>{children}</group>
    </group>
  );
};

// Re-export cinematic storytelling setpieces adapted from Blender-MCP G02/G03/G05/G06/G08/G09/G10 recipes
export {
  Newspaper3D,
  CaseFileDesk3D,
  WarRoomTable3D,
  PhotoParallax3D,
  RetroTV3D,
  PhoneScreen3D,
  CrowdStat3D,
  CalloutLabel3D,
  DominoChain3D,
  LineGraph3D,
} from '../kits/story_cards';
export type {StrategyUnit, PhoneMessage} from '../kits/story_cards';
