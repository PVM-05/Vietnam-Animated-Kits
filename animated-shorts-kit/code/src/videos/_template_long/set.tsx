// 3D Set for _template_long (16:9): showcases VehicleStream3D, MapRoute3D, GrowingStack3D, BrandMark3D, StoryHUD, Transitions
import React from 'react';
import {shotAt} from '../../engine/core/clock';
import {VehicleStream3D} from '../../engine/fx/Transforms3D';
import {MapRoute3D, GrowingStack3D} from '../../engine/fx/Explainers3D';
import {BrandMark3D} from '../../engine/fx/BrandMark3D';
import type {StoryHudSpec} from '../../engine/fx/StoryHUD';
import type {TransitionCue} from '../../engine/fx/Transitions';
import type {Stage} from './stage';

export const AUDIO = {voice: '', bed: 'bgm/tense_survival.wav'};

export const HUD: StoryHudSpec = {
  kind: 'survival_clock',
  label: 'MẤT ĐIỆN',
  startHour: 1,
  endHour: 72,
};

export const TRANSITIONS: TransitionCue[] = [
  {t: 2.9, dur: 0.3, kind: 'wipe'},
  {t: 5.9, dur: 0.35, kind: 'time_skip'},
  {t: 8.9, dur: 0.3, kind: 'wipe'},
];

export const useSetData = () => null;

export const SetBefore: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = ({f}) => {
  const {name, t} = shotAt(f);
  const floorCol = name === 'avenue' ? '#50545e' : name === 'map_room' ? '#2c3648' : name === 'warehouse' ? '#8c7e6a' : '#b8aa90';
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[80, 80]} />
        <meshToonMaterial color={floorCol} />
      </mesh>
      {name === 'avenue' && (
        <VehicleStream3D f={f} count={10} origin={[0, 0, -1.0]} length={28} speed={0.25} />
      )}
      {name === 'map_room' && (
        <MapRoute3D position={[0.6, 1.5, 0]} progress={Math.min(1, t * 1.2)} />
      )}
      {name === 'warehouse' && (
        <group>
          <GrowingStack3D position={[0.1, 0, -0.3]} maxItems={12} progress={Math.max(0.15, 1 - t * 0.8)} color="#4DABF7" />
          {/* Diegetic PVM stencil on warehouse crate */}
          <mesh position={[-1.4, 0.42, -1.0]} castShadow>
            <boxGeometry args={[0.84, 0.84, 0.84]} />
            <meshToonMaterial color="#a87c4f" />
          </mesh>
          <BrandMark3D position={[-1.4, 0.45, -0.57]} size={0.34} style="stencil" era="modern" />
        </group>
      )}
    </group>
  );
};

export const SetAfter: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = () => null;
