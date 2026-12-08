// 3D Floating Emotion Effects above stickman heads + 2D Anime SpeedLines overlay
// Matches 100% PVM toon-ink aesthetic (lightbulb, anger, question, exclaim, thought, heart).
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {lookToon} from '../look/look';
import type {V3} from '../core/clock';

const sph = new THREE.SphereGeometry(0.5, 12, 10);
const box = new THREE.BoxGeometry(1, 1, 1);
const cyl = new THREE.CylinderGeometry(0.5, 0.5, 1, 12);

export type EmoteKind = 'lightbulb' | 'anger' | 'question' | 'exclaim' | 'thought' | 'heart';

export const Emote3D: React.FC<{kind: EmoteKind; pos: V3; f: number; scale?: number}> = ({
  kind,
  pos,
  f,
  scale = 1,
}) => {
  const m = useMemo(
    () => ({
      gold: lookToon({color: '#ffd43b', emissive: '#ffaa00', emissiveIntensity: 0.65}),
      red: lookToon({color: '#e83b2c', emissive: '#9c1810', emissiveIntensity: 0.35}),
      blue: lookToon({color: '#4dabf7', emissive: '#1e6bb8', emissiveIntensity: 0.3}),
      white: lookToon({color: '#fdf9f6'}),
      ink: lookToon({color: '#241726'}),
    }),
    [],
  );

  const t = f / 30;
  const bob = Math.sin(t * 7.0) * 0.045;
  const pulse = 1 + Math.sin(t * 9.0) * 0.06;

  return (
    <group position={[pos[0], pos[1] + bob, pos[2]]} scale={[scale * pulse, scale * pulse, scale * pulse]}>
      {kind === 'lightbulb' && (
        <group>
          <mesh geometry={sph} material={m.gold} position={[0, 0.14, 0]} scale={[0.26, 0.28, 0.26]} />
          <mesh geometry={cyl} material={m.ink} position={[0, -0.02, 0]} scale={[0.12, 0.1, 0.12]} />
          {[0, 1, 2, 3, 4].map((i) => {
            const a = -1.2 + i * 0.6;
            return (
              <mesh
                key={i}
                geometry={box}
                material={m.gold}
                position={[Math.sin(a) * 0.25, 0.16 + Math.cos(a) * 0.25, 0]}
                rotation={[0, 0, -a]}
                scale={[0.035, 0.11, 0.035]}
              />
            );
          })}
        </group>
      )}
      {kind === 'exclaim' && (
        <group>
          <mesh geometry={box} material={m.red} position={[0, 0.18, 0]} scale={[0.09, 0.28, 0.09]} />
          <mesh geometry={sph} material={m.red} position={[0, -0.02, 0]} scale={[0.11, 0.11, 0.11]} />
        </group>
      )}
      {kind === 'question' && (
        <group>
          <mesh geometry={box} material={m.blue} position={[0, 0.28, 0]} scale={[0.2, 0.07, 0.07]} />
          <mesh geometry={box} material={m.blue} position={[0.07, 0.2, 0]} scale={[0.07, 0.16, 0.07]} />
          <mesh geometry={box} material={m.blue} position={[0, 0.11, 0]} scale={[0.07, 0.11, 0.07]} />
          <mesh geometry={sph} material={m.blue} position={[0, -0.02, 0]} scale={[0.1, 0.1, 0.1]} />
        </group>
      )}
      {kind === 'anger' && (
        <group rotation={[0, 0, 0.15]}>
          <mesh geometry={box} material={m.red} position={[0, 0.16, 0]} rotation={[0, 0, 0.55]} scale={[0.26, 0.06, 0.06]} />
          <mesh geometry={box} material={m.red} position={[0, 0.16, 0]} rotation={[0, 0, -0.55]} scale={[0.26, 0.06, 0.06]} />
        </group>
      )}
      {kind === 'thought' && (
        <group>
          <mesh geometry={sph} material={m.white} position={[-0.12, -0.06, 0]} scale={[0.08, 0.08, 0.08]} />
          <mesh geometry={sph} material={m.white} position={[-0.04, 0.04, 0]} scale={[0.12, 0.12, 0.12]} />
          <mesh geometry={sph} material={m.white} position={[0.1, 0.2, 0]} scale={[0.3, 0.22, 0.22]} />
          <mesh geometry={sph} material={m.white} position={[0.24, 0.22, 0]} scale={[0.22, 0.18, 0.18]} />
        </group>
      )}
      {kind === 'heart' && (
        <group>
          <mesh geometry={sph} material={m.red} position={[-0.07, 0.18, 0]} scale={[0.16, 0.16, 0.14]} />
          <mesh geometry={sph} material={m.red} position={[0.07, 0.18, 0]} scale={[0.16, 0.16, 0.14]} />
          <mesh geometry={box} material={m.red} position={[0, 0.08, 0]} rotation={[0, 0, Math.PI / 4]} scale={[0.16, 0.16, 0.12]} />
        </group>
      )}
    </group>
  );
};

/** Optional 2D dramatic anime speed-lines overlay for punchlines & shock beats */
export const SpeedLines: React.FC<{active: boolean; f: number; opacity?: number}> = ({
  active,
  f,
  opacity = 0.26,
}) => {
  if (!active) return null;
  const rot = (f % 3) * 4;
  return (
    <svg
      viewBox="0 0 1000 1000"
      preserveAspectRatio="none"
      style={{
        position: 'absolute',
        inset: 0,
        width: '100%',
        height: '100%',
        pointerEvents: 'none',
        opacity,
      }}
    >
      <g transform={`translate(500 500) rotate(${rot})`}>
        {Array.from({length: 36}, (_, i) => {
          const ang = (i * 10 * Math.PI) / 180;
          const r1 = 310 + ((i * 37) % 90);
          const r2 = 760;
          const x1 = Math.cos(ang) * r1;
          const y1 = Math.sin(ang) * r1;
          const x2 = Math.cos(ang) * r2;
          const y2 = Math.sin(ang) * r2;
          return (
            <line
              key={i}
              x1={x1}
              y1={y1}
              x2={x2}
              y2={y2}
              stroke="#ffffff"
              strokeWidth={i % 3 === 0 ? 7 : 3.5}
              strokeLinecap="round"
            />
          );
        })}
      </g>
    </svg>
  );
};
