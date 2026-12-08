// Custom 3D Vietnamese Office set for 05_sep_nho_5_phut (built in the exact flat-toon + ink style of the kit!)
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {lookToon, type Tod} from '../../engine/look/look';
import {drawPlaque} from '../../engine/look/draw';
import {useMats, Set, type Mats} from '../../engine/kits/grocery/store';
import {Town, StreetClock} from '../../engine/kits/downtown/town';
import {Car} from '../../engine/kits/downtown/street';
import type {Stage} from './stage';

export const AUDIO: {voice: string | null; bed: string | null} = {
  voice: '05_sep_nho_5_phut/voice.wav',
  bed: null,
};

export const useSetData = () =>
  useMats({
    title: 'VĂN PHÒNG SÀI GÒN',
    sub: 'CHẠY DEADLINE · 5 PHÚT THÔI',
    city: 'SÀI GÒN',
    year: '2026',
  });

const box = new THREE.BoxGeometry(1, 1, 1);
const cyl = new THREE.CylinderGeometry(0.5, 0.5, 1, 12);

/** Custom 3D Vietnamese Office Props mounted on the workbench at x = 11.4, z = -1.1 */
const OfficeProps: React.FC<{m: Mats}> = ({m}) => {
  const om = useMemo(() => ({
    screen: new THREE.MeshBasicMaterial({color: '#6ec8f5'}),
    coffee: lookToon({color: '#8a5228'}),
    milk: lookToon({color: '#f4ead6'}),
    sign: lookToon({
      map: drawPlaque(
        [['VĂN PHÒNG', 1.7, '#f6e7b4'], ['CHẠY DEADLINE · 5 PHÚT THÔI', 0.85, '#e9b64a']],
        {w: 1024, h: 320, bg: '#27493f', border: '#c8432a', inner: '#e9b64a', rivets: true},
      ),
      emissive: '#2a1a0e',
    }),
  }), []);

  return (
    <group>
      {/* Vietnamese Office plaque on back wall */}
      <mesh geometry={box} material={om.sign} position={[11.85, 2.35, -1.42]} scale={[1.65, 0.52, 0.04]} />
      {/* Retro 3D Computer Monitor + Keyboard on desk */}
      <group position={[11.45, 0.92, -1.05]}>
        <mesh geometry={box} material={m.iron} position={[0, 0.03, 0]} scale={[0.26, 0.04, 0.2]} castShadow />
        <mesh geometry={box} material={m.iron} position={[0, 0.14, -0.02]} scale={[0.07, 0.2, 0.06]} />
        <mesh geometry={box} material={m.iron} position={[0, 0.32, 0]} scale={[0.64, 0.42, 0.07]} castShadow />
        <mesh geometry={box} material={om.screen} position={[0, 0.32, 0.04]} scale={[0.56, 0.34, 0.01]} />
        {/* Keyboard */}
        <mesh geometry={box} material={m.cream} position={[0, 0.02, 0.24]} scale={[0.42, 0.025, 0.14]} />
      </group>
      {/* Iced Milk Coffee (Cà Phê Sữa Đá) glass with straw */}
      <group position={[12.05, 0.92, -0.92]}>
        <mesh geometry={cyl} material={om.milk} position={[0, 0.04, 0]} scale={[0.085, 0.08, 0.085]} castShadow />
        <mesh geometry={cyl} material={om.coffee} position={[0, 0.12, 0]} scale={[0.09, 0.1, 0.09]} castShadow />
        <mesh geometry={cyl} material={m.red} position={[0.02, 0.21, 0]} rotation={[0, 0, -0.2]} scale={[0.014, 0.14, 0.014]} />
      </group>
    </group>
  );
};

type P = {d: Mats; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod: Tod};
export const SetBefore: React.FC<P> = ({d, f, st, tod}) => (
  <>
    <Set m={d} f={f} />
    <Town tod={tod} vn />
    <StreetClock hours={st.clock} />
    {st.cars.map((c, i) => <Car key={i} c={c} />)}
    <OfficeProps m={d} />
  </>
);
export const SetAfter: React.FC<P> = () => null;
