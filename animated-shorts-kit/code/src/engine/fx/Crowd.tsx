// Seeded deterministic crowd generator for PVM (10-100 stickman extras)
// Prevents scale errors ("đám đông", "cả đội" having only 2-3 people).
// Exports BOTH a stage.ts helper (`buildCrowdPeople`) AND a lightweight 3D instanced crowd renderer (`CrowdBackdrop3D`) for 40-100+ background extras.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import type {Who} from '../chars/charparts';
import type {ActName, PersonP} from '../chars/rig';
import type {TaggedEntity} from '../check/beats_types';

export type CrowdBehavior = 'queue' | 'gather' | 'run' | 'leave';

export interface CrowdSpec {
  count: number;                     // 10..100
  seed?: number;
  behavior: CrowdBehavior;
  origin: [number, number, number];  // anchor point on ground (y=0)
  spread?: [number, number];         // [widthX, depthZ]
  dir?: 1 | -1;                      // facing / movement direction along X
  speed?: number;                    // m/s for 'run' / 'leave' / slow 'queue'
  pool?: Who[];                      // custom cast pool; defaults to diverse silhouettes
  tag?: string;                      // tag for check_story.ts (default 'crowd')
  state?: string;
}

const DEFAULT_POOL: Who[] = [
  'woman', 'man', 'youngman', 'youngwoman', 'shopper', 'shopper2',
  'bac_tu', 'co_lan', 'ba_nam', 'ong_bay', 'mai', 'hung', 'lan_anh', 'shipper', 'tho_vn', 'teo',
];

const hash = (n: number) => {
  const x = Math.sin(n * 127.1 + 311.7) * 43758.5453123;
  return x - Math.floor(x);
};

/**
 * Generates deterministic `PersonP[]` + `TaggedEntity[]` for `stage.ts`.
 * Best for 10-30 mid-ground interactive crowd members using full PVM stickman rigs.
 */
export function buildCrowdPeople(
  spec: CrowdSpec,
  tSec: number,
): {people: PersonP[]; tags: TaggedEntity[]} {
  const count = Math.max(1, Math.min(100, Math.round(spec.count)));
  const seed = spec.seed ?? 42;
  const pool = spec.pool && spec.pool.length > 0 ? spec.pool : DEFAULT_POOL;
  const [ox, oy, oz] = spec.origin;
  const [sx, sz] = spec.spread ?? [8, 4];
  const dir = spec.dir ?? 1;
  const speed = spec.speed ?? (spec.behavior === 'run' ? 2.4 : spec.behavior === 'leave' ? 1.15 : 0.15);
  const tagName = spec.tag ?? 'crowd';

  const people: PersonP[] = [];
  const tags: TaggedEntity[] = [];

  // Deterministic seeded shuffle of pool so adjacent crowd members never repeat the same character
  const shuffled = [...pool].sort((a, b) => hash(seed * 31 + pool.indexOf(a) * 17) - hash(seed * 31 + pool.indexOf(b) * 17));

  for (let i = 0; i < count; i++) {
    const r1 = hash(seed * 13 + i * 7 + 1);
    const r2 = hash(seed * 13 + i * 7 + 2);
    const r3 = hash(seed * 13 + i * 7 + 3);
    const who = shuffled[i % shuffled.length];

    let x = ox;
    let z = oz;
    let act: ActName = 'idle';

    if (spec.behavior === 'queue') {
      // Ordered waiting line along X with gentle jitter & creeping motion
      const step = sx / Math.max(1, count - 1);
      const creep = (tSec * speed) % (step * 2);
      x = ox - dir * (i * step - creep);
      z = oz + (r2 - 0.5) * Math.min(0.65, sz * 0.25);
      act = r3 > 0.72 ? 'lookSide' : r3 > 0.45 ? 'tired' : 'idle';
    } else if (spec.behavior === 'gather') {
      // Semi-circle / cluster around origin facing inward
      const ang = (i / count) * Math.PI * 1.4 - Math.PI * 0.7 + (r1 - 0.5) * 0.25;
      const rad = 0.8 + Math.sqrt((i + 0.5) / count) * (Math.max(sx, sz) * 0.45);
      x = ox + Math.sin(ang) * rad;
      z = oz + Math.cos(ang) * rad * 0.65;
      act = r3 > 0.65 ? 'cheer' : r3 > 0.35 ? 'talk' : 'point';
    } else if (spec.behavior === 'run') {
      // Sprinting stream moving across X
      const baseX = (r1 - 0.5) * sx;
      const travel = tSec * speed * (0.85 + r3 * 0.35) * dir;
      x = ox + baseX + travel;
      z = oz + (r2 - 0.5) * sz;
      act = 'run';
    } else {
      // 'leave': dispersing outward away from origin
      const ang = (i / count) * Math.PI * 2 + r1 * 0.4;
      const dist = 0.7 + tSec * speed * (0.75 + r3 * 0.5);
      x = ox + Math.cos(ang) * dist;
      z = oz + Math.sin(ang) * dist * 0.55;
      act = 'walk';
    }

    const pos: [number, number, number] = [+x.toFixed(3), oy, +z.toFixed(3)];
    people.push({
      who,
      p: pos,
      act,
      dir,
      bg: true,
      seed: seed + i * 1.37,
    });
    tags.push({
      tag: tagName,
      state: spec.state ?? spec.behavior,
      p: [pos[0], pos[1] + 0.75, pos[2]],
      half: [0.3, 0.75, 0.25],
      visible: true,
    });
  }

  return {people, tags};
}

/**
 * Lightweight 3D stickman crowd backdrop for huge crowds (30-100+ people) with minimal draw cost.
 * Styled to match PVM white round head + dark ink outline + varied shirt colors.
 */
const SHIRT_PALETTE = ['#3d4a66', '#d0532f', '#2f6f73', '#f2b234', '#7a3b22', '#5b7fb5', '#3f9a8c', '#8f6aa8', '#e88aa0'];

export const CrowdBackdrop3D: React.FC<{spec: CrowdSpec; f: number}> = ({spec, f}) => {
  const t = f / 30;
  const members = useMemo(() => {
    const count = Math.max(10, Math.min(100, Math.round(spec.count)));
    const seed = spec.seed ?? 99;
    const [sx, sz] = spec.spread ?? [12, 6];
    return Array.from({length: count}, (_, i) => ({
      r1: hash(seed * 19 + i * 5 + 1),
      r2: hash(seed * 19 + i * 5 + 2),
      r3: hash(seed * 19 + i * 5 + 3),
      col: SHIRT_PALETTE[Math.floor(hash(seed + i * 11) * SHIRT_PALETTE.length)],
      scale: 0.88 + hash(seed + i * 17) * 0.24,
      sx,
      sz,
      i,
      count,
    }));
  }, [spec.count, spec.seed, spec.spread]);

  const [ox, oy, oz] = spec.origin;
  const dir = spec.dir ?? 1;
  const speed = spec.speed ?? (spec.behavior === 'run' ? 2.2 : spec.behavior === 'leave' ? 1.0 : 0.12);

  return (
    <group>
      {members.map((m) => {
        let x = ox + (m.r1 - 0.5) * m.sx;
        let z = oz + (m.r2 - 0.5) * m.sz;
        if (spec.behavior === 'queue') {
          x = ox - dir * (m.i * (m.sx / m.count));
          z = oz + (m.r2 - 0.5) * 0.55;
        } else if (spec.behavior === 'run') {
          x = ox + (m.r1 - 0.5) * m.sx + t * speed * dir * (0.85 + m.r3 * 0.3);
        } else if (spec.behavior === 'leave') {
          const ang = (m.i / m.count) * Math.PI * 2;
          x = ox + Math.cos(ang) * (1.2 + t * speed);
          z = oz + Math.sin(ang) * (0.8 + t * speed * 0.6);
        }
        const bob = Math.abs(Math.sin(t * (spec.behavior === 'run' ? 10 : 4) + m.i)) * (spec.behavior === 'run' ? 0.08 : 0.025);
        return (
          <group key={m.i} position={[x, oy + bob, z]} scale={[m.scale, m.scale, m.scale]}>
            {/* Torso pill */}
            <mesh position={[0, 0.58, 0]}>
              <cylinderGeometry args={[0.14, 0.17, 0.46, 10]} />
              <meshToonMaterial color={m.col} />
            </mesh>
            {/* White PVM head */}
            <mesh position={[0, 1.02, 0]}>
              <sphereGeometry args={[0.21, 12, 12]} />
              <meshBasicMaterial color="#fdf9f6" />
            </mesh>
            {/* Stick legs */}
            <mesh position={[-0.06, 0.2, 0]}>
              <cylinderGeometry args={[0.024, 0.024, 0.38, 6]} />
              <meshBasicMaterial color="#241726" />
            </mesh>
            <mesh position={[0.06, 0.2, 0]}>
              <cylinderGeometry args={[0.024, 0.024, 0.38, 6]} />
              <meshBasicMaterial color="#241726" />
            </mesh>
          </group>
        );
      })}
    </group>
  );
};
