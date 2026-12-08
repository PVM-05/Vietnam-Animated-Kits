// 3D Set for _template_short: showcases VehicleStream3D, CompareScale3D, BrandMark3D, StoryHUD, Transitions
import React from 'react';
import {shotAt} from '../../engine/core/clock';
import {VehicleStream3D} from '../../engine/fx/Transforms3D';
import {CompareScale3D} from '../../engine/fx/Explainers3D';
import {BrandMark3D} from '../../engine/fx/BrandMark3D';
import type {StoryHudSpec} from '../../engine/fx/StoryHUD';
import type {TransitionCue} from '../../engine/fx/Transitions';
import type {Stage} from './stage';

export const AUDIO = {voice: '', bed: 'bgm/warm_life.wav'};

export const HUD: StoryHudSpec = {
  kind: 'life_clock',
  label: 'NGÀY 01',
  startHour: 8,
  endHour: 17.5,
};

export const TRANSITIONS: TransitionCue[] = [
  {t: 2.9, dur: 0.3, kind: 'wipe'},
  {t: 5.9, dur: 0.35, kind: 'time_skip'},
  {t: 8.7, dur: 0.3, kind: 'wipe'},
];

export const useSetData = () => null;

export const SetBefore: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = ({f}) => {
  const {name, t} = shotAt(f);
  const floorCol = name === 'street' ? '#585c66' : name === 'office' ? '#d8ceb8' : name === 'studio' ? '#2c3c54' : '#c9b898';
  return (
    <group>
      {/* Ground plane */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[60, 60]} />
        <meshToonMaterial color={floorCol} />
      </mesh>
      {name === 'street' && (
        <VehicleStream3D f={f} count={8} origin={[0, 0, -1.0]} length={22} speed={1.2} />
      )}
      {name === 'office' && (
        <group>
          <mesh position={[0, 0.4, -1.6]} castShadow>
            <boxGeometry args={[2.8, 0.8, 1.0]} />
            <meshToonMaterial color="#c89a64" />
          </mesh>
          {/* Diegetic PVM brand mark on modern office crate */}
          <mesh position={[-2.2, 0.42, -1.2]} castShadow>
            <boxGeometry args={[0.84, 0.84, 0.84]} />
            <meshToonMaterial color="#b4834c" />
          </mesh>
          <BrandMark3D position={[-2.2, 0.45, -0.77]} size={0.34} style="stencil" era="modern" />
        </group>
      )}
      {name === 'studio' && (
        <CompareScale3D
          position={[0.3, 0, 0]}
          leftLabel="TRƯỚC"
          rightLabel="SAU x3"
          leftVal={0.32}
          rightVal={0.95}
          progress={Math.min(1, t * 1.4)}
        />
      )}
    </group>
  );
};

export const SetAfter: React.FC<{d: any; f: number; st: Stage; cam: any; vel: any; tod: any}> = () => null;
