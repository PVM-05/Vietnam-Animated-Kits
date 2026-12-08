// Visual test showcase mounting ALL 8 parametric 3D generators from procedural_gen.tsx
import React from 'react';
import {shotAt} from '../../engine/core/clock';
import {
  BuildingGen, OpeningGen, FurnitureGen, MarketStallGen,
  TreeGen, TerrainGen, WaterGen, SimpleVehicleGen,
} from '../../engine/kits/procedural_gen';
import type {Stage} from './stage';

export const AUDIO = {voice: '', bed: ''};
export const useSetData = () => null;

export const SetBefore: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = ({f}) => {
  const {name} = shotAt(f);

  if (name === 'gen_arch') {
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#c9be9e" /></mesh>
        {/* 1. BuildingGen (modern flat + early_20c pitched tile) & 2. OpeningGen (embedded + standalone) */}
        <BuildingGen position={[-3.2, 0, -3.5]} seed={11} region="vietnam" era="modern" floors={2} width={4.2} depth={2.8} />
        <BuildingGen position={[2.8, 0, -3.5]} seed={22} region="vietnam" era="early_20c" floors={2} width={4.2} depth={2.8} lit />
        <OpeningGen kind="door_wood" position={[-0.2, 1.0, -1.8]} width={0.95} height={1.9} />
        {/* 4. MarketStallGen */}
        <MarketStallGen position={[0.0, 0, 0.2]} awningA="#d03e2f" awningB="#fff8ea" />
        {/* 5. TreeGen (all 4 kinds: broadleaf, pine, palm, bamboo) */}
        <TreeGen kind="broadleaf" position={[-5.8, 0, -0.4]} seed={3} scale={0.95} />
        <TreeGen kind="pine" position={[-3.9, 0, 0.2]} seed={5} scale={0.95} />
        <TreeGen kind="palm" position={[3.9, 0, 0.2]} seed={7} scale={0.9} />
        <TreeGen kind="bamboo" position={[5.6, 0, -0.3]} seed={9} scale={0.95} />
      </group>
    );
  }

  if (name === 'gen_nature') {
    return (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[60, 40]} /><meshToonMaterial color="#8fb569" /></mesh>
        {/* 6. TerrainGen (mountain, rice_terrace, rocks) */}
        <TerrainGen kind="mountain" position={[-4.5, 0, -6.5]} scale={1.1} />
        <TerrainGen kind="rice_terrace" position={[3.5, 0, -4.5]} scale={0.75} />
        <TerrainGen kind="rocks" position={[-4.6, 0, 0.6]} scale={1.1} />
        {/* 7. WaterGen (animated river) */}
        <WaterGen position={[0, 0.05, -0.6]} size={[28, 3.6]} f={f} />
        {/* 8. SimpleVehicleGen (boat_vn, hand_cart, cargo_truck) */}
        <SimpleVehicleGen kind="boat_vn" position={[-0.8, 0.06, -0.6]} rotation={[0, 0.12, 0]} />
        <SimpleVehicleGen kind="hand_cart" position={[-2.6, 0, 1.9]} rotation={[0, 0.3, 0]} />
        <SimpleVehicleGen kind="cargo_truck" position={[2.8, 0, 2.0]} rotation={[0, -0.25, 0]} color="#4dabf7" />
      </group>
    );
  }

  // gen_furn: 3. FurnitureGen (all 6 kinds: bed, table, chair, shelf, counter, cabinet)
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[20, 16]} /><meshToonMaterial color="#e8dcc4" /></mesh>
      <mesh position={[0, 2.0, -3.0]}><boxGeometry args={[12, 4.0, 0.2]} /><meshToonMaterial color="#f4ebd4" /></mesh>
      <FurnitureGen kind="bed" position={[-3.2, 0, -1.6]} accent="#4dabf7" />
      <FurnitureGen kind="shelf" position={[-1.4, 0, -2.5]} />
      <FurnitureGen kind="cabinet" position={[0.2, 0, -2.4]} />
      <FurnitureGen kind="counter" position={[2.4, 0, -2.2]} accent="#f2b234" />
      <FurnitureGen kind="table" position={[0.2, 0, -0.1]} />
      <FurnitureGen kind="chair" position={[-0.8, 0, -0.1]} rotation={[0, Math.PI / 2, 0]} />
      <FurnitureGen kind="chair" position={[1.2, 0, -0.1]} rotation={[0, -Math.PI / 2, 0]} />
    </group>
  );
};

export const SetAfter: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = () => null;
