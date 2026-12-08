// Set for 04_nguyen_son_ha: 1930s workshop (with paint cans & tools) + downtown street + custom Resistanco paint can display!
import React from 'react';
import * as THREE from 'three';
import type {Tod} from '../../engine/look/look';
import {useMats, Set, type Mats} from '../../engine/kits/grocery/store';
import {Town, StreetClock} from '../../engine/kits/downtown/town';
import {Car} from '../../engine/kits/downtown/street';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO: {voice: string | null; bed: string | null} = {
  voice: '04_nguyen_son_ha/voice.wav',
  bed: null,
};

export const useSetData = () =>
  useMats({
    title: 'HÃNG SƠN RESISTANCO',
    sub: 'SƠN DẦU · DẦU TRẨU · HẢI PHÒNG',
    city: 'HẢI PHÒNG',
    year: '1920',
    dispTop: 'SƠN RESISTANCO',
    dispSub: 'BỀN ĐẸP · MAU KHÔ',
    dispTag: 'GIÁ RẺ',
  });

const cyl = new THREE.CylinderGeometry(0.5, 0.5, 1, 14);
const box = new THREE.BoxGeometry(1, 1, 1);

/** Pyramid of Resistanco paint cans on a wooden crate for the boom/twist scenes */
const PaintDisplay: React.FC<{m: Mats; pos: [number, number, number]}> = ({m, pos}) => (
  <group position={pos}>
    <mesh geometry={box} material={m.crate} position={[0, 0.22, 0]} scale={[0.9, 0.44, 0.6]} castShadow receiveShadow />
    <mesh geometry={box} material={m.woodD} position={[0, 0.45, 0]} scale={[0.96, 0.04, 0.66]} castShadow />
    {/* Bottom row of 3 paint cans */}
    {[-0.24, 0, 0.24].map((x, i) => (
      <group key={i} position={[x, 0.47, 0]}>
        <mesh geometry={cyl} material={i === 1 ? m.red : m.paint} position={[0, 0.14, 0]} scale={[0.19, 0.28, 0.19]} castShadow />
        <mesh geometry={cyl} material={m.chrome} position={[0, 0.29, 0]} scale={[0.2, 0.025, 0.2]} />
      </group>
    ))}
    {/* Top row of 2 paint cans */}
    {[-0.12, 0.12].map((x, i) => (
      <group key={i} position={[x, 0.77, 0]}>
        <mesh geometry={cyl} material={i === 0 ? m.brass : m.paint} position={[0, 0.13, 0]} scale={[0.18, 0.26, 0.18]} castShadow />
        <mesh geometry={cyl} material={m.chrome} position={[0, 0.27, 0]} scale={[0.19, 0.025, 0.19]} />
      </group>
    ))}
  </group>
);

type P = {d: Mats; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod: Tod};
export const SetBefore: React.FC<P> = ({d, f, st, tod}) => {
  const s = shotAt(f);
  const showDisplay = s.name === 'boom' || s.name === 'twist';
  return (
    <>
      <Set m={d} f={f} />
      <Town tod={tod} vn />
      <StreetClock hours={st.clock} />
      {st.cars.map((c, i) => <Car key={i} c={c} />)}
      {showDisplay && <PaintDisplay m={d} pos={[0.2, 0, 5.55]} />}
    </>
  );
};
export const SetAfter: React.FC<P> = () => null;
