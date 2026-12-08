// Dedicated 3D Mysterious Vietnamese Village at Night kit (Làng Quê Bí Ẩn / Sinh Tồn — Ngách 3 & 6) — 100% PVM lookToon + Polyfork style.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {lookToon, type Tod} from '../../look/look';
import {drawPlaque} from '../../look/draw';
import {PolyModel} from '../PolyModel';

const box = new THREE.BoxGeometry(1, 1, 1);
const cyl = new THREE.CylinderGeometry(0.5, 0.5, 1, 14);
const sph = new THREE.SphereGeometry(0.5, 14, 12);

export type MysteryVillageOpts = {
  tod?: Tod;
  gateTitle?: string;
};

export function mysteryVillageSolids(): [number, number, number, number, number, number, string][] {
  return [
    [-4.8, -2.4, 0, 4.6, -3.5, -1.5, 'village gate left pillar'],
    [2.4, 4.8, 0, 4.6, -3.5, -1.5, 'village gate right pillar'],
    [-11.0, -6.2, 0, 6.0, -4.5, 0.5, 'ancient banyan tree'],
  ];
}

export const MysteryVillage: React.FC<MysteryVillageOpts> = ({
  gateTitle = 'LÀNG CỔ BẮC BỘ',
}) => {
  const m = useMemo(() => {
    const signTex = drawPlaque(
      [[gateTitle, 1.35, '#f6e7b4']],
      {w: 768, h: 192, bg: '#5a221c', border: '#d4a64a', inner: '#f6e7b4', rivets: false},
    );
    return {
      ground: lookToon({color: '#2d3b38'}),
      path: lookToon({color: '#8a7a64'}),
      stone: lookToon({color: '#7c786e'}),
      moss: lookToon({color: '#3f634c'}),
      roof: lookToon({color: '#6e2e24'}),
      bark: lookToon({color: '#4a3426'}),
      foliage: lookToon({color: '#214236'}),
      moon: new THREE.MeshBasicMaterial({color: '#fff6d1', fog: false}),
      lantern: lookToon({color: '#e8452c', emissive: '#ff5233', emissiveIntensity: 0.85}),
      sky: new THREE.MeshBasicMaterial({color: '#18223d', side: THREE.BackSide, fog: false}),
      sign: lookToon({map: signTex}),
    };
  }, [gateTitle]);

  return (
    <group>
      {/* Night sky dome + giant glowing full moon */}
      <mesh material={m.sky} position={[0, 18, 0]} scale={[200, 110, 200]}>
        <sphereGeometry args={[1, 18, 14]} />
      </mesh>
      <mesh geometry={sph} material={m.moon} position={[12, 16, -48]} scale={[9.5, 9.5, 9.5]} />

      {/* Village earth & brick-paved lane */}
      <mesh geometry={box} material={m.ground} position={[0, -0.15, -6]} scale={[120, 0.3, 90]} receiveShadow />
      <mesh geometry={box} material={m.path} position={[0, 0.005, 1.5]} scale={[4.4, 0.02, 24]} receiveShadow />

      {/* Ancient Vietnamese Village Gate (Cổng Làng) */}
      <group position={[0, 0, -2.5]}>
        <mesh geometry={box} material={m.stone} position={[-3.2, 2.0, 0]} scale={[1.1, 4.0, 1.1]} castShadow receiveShadow />
        <mesh geometry={box} material={m.stone} position={[3.2, 2.0, 0]} scale={[1.1, 4.0, 1.1]} castShadow receiveShadow />
        <mesh geometry={box} material={m.stone} position={[0, 3.6, 0]} scale={[7.6, 0.9, 1.1]} castShadow />
        <mesh geometry={box} material={m.roof} position={[0, 4.35, 0]} scale={[8.6, 0.5, 1.8]} castShadow />
        <mesh geometry={box} material={m.roof} position={[0, 4.88, 0]} scale={[5.6, 0.45, 1.4]} castShadow />
        <mesh geometry={box} material={m.sign} position={[0, 3.55, 0.6]} scale={[3.4, 0.72, 0.08]} />
        {[-2.45, 2.45].map((lx, i) => (
          <mesh key={i} geometry={sph} material={m.lantern} position={[lx, 2.8, 0.55]} scale={[0.42, 0.55, 0.42]} />
        ))}
      </group>

      {/* Ancient Banyan Tree (Cây Đa cổ thụ) on the left */}
      <group position={[-8.2, 0, -1.8]}>
        <mesh geometry={cyl} material={m.bark} position={[0, 2.2, 0]} scale={[1.6, 4.4, 1.5]} castShadow />
        <mesh geometry={sph} material={m.foliage} position={[0, 5.2, 0]} scale={[6.8, 4.2, 5.8]} castShadow />
        <mesh geometry={sph} material={m.foliage} position={[2.8, 4.5, 0.6]} scale={[4.2, 3.0, 3.8]} />
        <mesh geometry={sph} material={m.moss} position={[0, 0.25, 1.0]} scale={[2.4, 0.5, 1.6]} />
      </group>

      {/* Polyfork Oak Trees & Wall Lanterns framing the moonlit village lane */}
      <PolyModel file="oak-tree-50ee7c.glb" position={[6.8, 0, -3.4]} height={6.2} />
      <PolyModel file="oak-tree-50ee7c.glb" position={[-6.4, 0, -4.8]} rotation={[0, 1.4, 0]} height={5.6} />
      <PolyModel file="wall-lantern-abf2b1.glb" position={[-2.62, 2.55, -1.9]} height={0.65} />
      <PolyModel file="wall-lantern-abf2b1.glb" position={[2.62, 2.55, -1.9]} height={0.65} />
    </group>
  );
};
