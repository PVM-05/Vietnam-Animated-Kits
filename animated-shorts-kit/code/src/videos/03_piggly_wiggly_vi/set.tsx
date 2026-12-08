// Set for 03_piggly_wiggly_vi (Vietnamese edition for channel PVM @pvm219)
import React from 'react';
import * as THREE from 'three';
import type {Tod} from '../../engine/look/look';
import {useMats, Set, type Mats} from '../../engine/kits/grocery/store';
import {Town, StreetClock} from '../../engine/kits/downtown/town';
import {Car} from '../../engine/kits/downtown/street';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO: {voice: string | null; bed: string | null} = {
  voice: '03_piggly_wiggly_vi/voice.wav',
  bed: null,
};

export const useSetData = () => useMats();

const cyl = new THREE.CylinderGeometry(1, 1, 1, 12);
const sph = new THREE.SphereGeometry(1, 10, 8);
const box = new THREE.BoxGeometry(1, 1, 1);

const Turnstile: React.FC<{m: Mats; f: number; spin: number}> = ({m, spin}) => (
  <group position={[0.72, 0, 2.95]}>
    <mesh geometry={cyl} material={m.iron} position={[0, 0.48, 0]} scale={[0.06, 0.96, 0.06]} castShadow receiveShadow />
    <mesh geometry={cyl} material={m.brass} position={[0, 0.03, 0]} scale={[0.14, 0.06, 0.14]} />
    <mesh geometry={sph} material={m.brass} position={[0, 0.98, 0]} scale={0.075} castShadow />
    <group position={[0, 0.86, 0]} rotation={[0, spin, 0]}>
      {[0, (Math.PI * 2) / 3, (Math.PI * 4) / 3].map((ang, i) => (
        <group key={i} rotation={[0, ang, 0]}>
          <mesh geometry={cyl} material={m.brass} position={[0.32, 0, 0]} rotation={[0, 0, Math.PI / 2]} scale={[0.024, 0.64, 0.024]} castShadow />
          <mesh geometry={sph} material={m.brass} position={[0.64, 0, 0]} scale={0.032} />
        </group>
      ))}
    </group>
    <mesh geometry={box} material={m.woodD} position={[0.78, 0.86, 0]} scale={[0.06, 0.06, 1.5]} castShadow />
    <mesh geometry={cyl} material={m.iron} position={[0.78, 0.43, -0.72]} scale={[0.03, 0.86, 0.03]} />
    <mesh geometry={cyl} material={m.iron} position={[0.78, 0.43, 0.72]} scale={[0.03, 0.86, 0.03]} />
  </group>
);

type P = {d: Mats; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod: Tod};
export const SetBefore: React.FC<P> = ({d, f, st, tod}) => {
  const s = shotAt(f);
  const showTurnstile = s.name !== 'before';
  const spin = s.name === 'woman' ? (s.lf / 30) * 1.8 : s.name === 'crowd' ? (s.lf / 30) * 2.6 : 0.35;
  return (
    <>
      <Set m={d} f={f} />
      <Town tod={tod} />
      <StreetClock hours={st.clock} />
      {st.cars.map((c, i) => <Car key={i} c={c} />)}
      {showTurnstile && <Turnstile m={d} f={f} spin={spin} />}
    </>
  );
};
export const SetAfter: React.FC<P> = () => null;
