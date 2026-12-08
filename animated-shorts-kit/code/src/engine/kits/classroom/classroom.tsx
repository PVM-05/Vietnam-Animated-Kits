// Rich 3D Vietnamese Classroom kit (Lớp Học Việt Nam — Ngách 2 & 6)
// Interactive `powerOn` prop: ceiling fans spin/stop & fluorescent lamps turn on/off; desks loaded with notebooks & textbooks!
import React, {useMemo} from 'react';
import * as THREE from 'three';
import {lookToon, type Tod} from '../../look/look';
import {drawPlaque} from '../../look/draw';

const box = new THREE.BoxGeometry(1, 1, 1);
const cyl = new THREE.CylinderGeometry(0.5, 0.5, 1, 14);
const sph = new THREE.SphereGeometry(0.5, 12, 10);

export type ClassroomOpts = {
  tod?: Tod;
  f?: number;
  powerOn?: boolean;
  boardTitle?: string;
  boardLine1?: string;
  boardLine2?: string;
  bannerText?: string;
};

export function classroomSolids(): [number, number, number, number, number, number, string][] {
  return [
    [-7.0, 7.0, 0, 4.4, -2.6, -2.0, 'classroom back wall'],
    [-7.2, -6.6, 0, 4.4, -2.6, 9.0, 'classroom left wall'],
    [6.6, 7.2, 0, 4.4, -2.6, 9.0, 'classroom right wall'],
  ];
}

export const Classroom: React.FC<ClassroomOpts> = ({
  f = 0,
  powerOn = true,
  boardTitle = 'BÀI GIẢNG HÔM NAY',
  boardLine1 = 'PHẦN 1: KIẾN THỨC TRỌNG TÂM',
  boardLine2 = 'BÀI TẬP THỰC HÀNH TẠI LỚP',
  bannerText = 'TIÊN HỌC LỄ · HẬU HỌC VĂN',
}) => {
  const m = useMemo(() => {
    const boardTex = drawPlaque(
      [[boardTitle, 1.35, '#ffffff'], [boardLine1, 0.72, '#e2f2e8'], [boardLine2, 0.66, '#ffd43b']],
      {w: 1024, h: 384, bg: '#1d4d38', border: '#a87644', inner: '#e8f5ec', rivets: false},
    );
    const banTex = drawPlaque(
      [[bannerText, 1.4, '#ffd43b']],
      {w: 1024, h: 160, bg: '#b22e22', border: '#ffd43b', inner: '#fff3c4', rivets: false},
    );
    const noticeTex = drawPlaque(
      [['BẢNG THI ĐUA LỚP', 1.15, '#1e2c3a'], ['NỘI QUY · LỊCH TRỰC NHẬT', 0.72, '#c8432a']],
      {w: 512, h: 320, bg: '#f7efd8', border: '#8c542e', inner: '#d9c498', rivets: false},
    );
    return {
      floor: lookToon({color: '#d9c8a9'}),
      wallCream: lookToon({color: '#f4e8c8'}),
      wallBase: lookToon({color: '#6e9a82'}),
      ceiling: lookToon({color: '#fbf6e8'}),
      wood: lookToon({color: '#b87f48'}),
      woodD: lookToon({color: '#6e4726'}),
      iron: lookToon({color: '#343a46'}),
      windowSky: lookToon({color: '#9ad0f0', emissive: '#78b8e0', emissiveIntensity: 0.35}),
      board: lookToon({map: boardTex}),
      banner: lookToon({map: banTex}),
      notice: lookToon({map: noticeTex}),
      lampOn: lookToon({color: '#fff6d6', emissive: '#ffe49e', emissiveIntensity: 0.75}),
      lampOff: lookToon({color: '#9a9688'}),
      fanBlade: lookToon({color: '#cde0d8'}),
      bookB: lookToon({color: '#3a7bb8'}),
      bookR: lookToon({color: '#c8432a'}),
      paper: lookToon({color: '#fcfaf2'}),
      plant: lookToon({color: '#3c8050'}),
      pot: lookToon({color: '#c46a3a'}),
    };
  }, [boardTitle, boardLine1, boardLine2, bannerText]);

  const fanRot = powerOn ? (f / 30) * 6.5 : 0.3;

  return (
    <group>
      {/* Tiled classroom floor & walls */}
      <mesh geometry={box} material={m.floor} position={[0, -0.1, 3.2]} scale={[14, 0.2, 12]} receiveShadow />
      <mesh geometry={box} material={m.wallCream} position={[0, 2.2, -2.2]} scale={[14, 4.4, 0.2]} receiveShadow />
      <mesh geometry={box} material={m.wallBase} position={[0, 0.65, -2.08]} scale={[14, 1.3, 0.05]} />
      <mesh geometry={box} material={m.wallCream} position={[-6.8, 2.2, 3.2]} scale={[0.2, 4.4, 12]} receiveShadow />
      <mesh geometry={box} material={m.wallCream} position={[6.8, 2.2, 3.2]} scale={[0.2, 4.4, 12]} receiveShadow />

      {/* Sunlit windows on the left wall */}
      {[-0.4, 2.6, 5.6].map((wz, i) => (
        <group key={i} position={[-6.65, 2.25, wz]}>
          <mesh geometry={box} material={m.woodD} scale={[0.1, 1.75, 1.95]} />
          <mesh geometry={box} material={m.windowSky} position={[0.04, 0, 0]} scale={[0.06, 1.5, 1.7]} />
        </group>
      ))}

      {/* Green chalkboard, red slogan banner, class notice board & clock */}
      <mesh geometry={box} material={m.board} position={[0, 2.05, -2.04]} scale={[5.2, 1.95, 0.08]} castShadow />
      <mesh geometry={box} material={m.wood} position={[0, 1.04, -1.96]} scale={[5.3, 0.1, 0.22]} />
      <mesh geometry={box} material={m.banner} position={[0, 3.45, -2.04]} scale={[5.4, 0.52, 0.06]} />
      <mesh geometry={box} material={m.notice} position={[4.5, 2.1, -2.04]} scale={[1.8, 1.2, 0.06]} />

      {/* Teacher's wooden podium, desk & gradebook */}
      <mesh geometry={box} material={m.woodD} position={[0, 0.08, -1.1]} scale={[6.2, 0.16, 1.6]} receiveShadow />
      <group position={[-2.35, 0.16, -0.8]}>
        <mesh geometry={box} material={m.wood} position={[0, 0.42, 0]} scale={[1.35, 0.84, 0.72]} castShadow receiveShadow />
        <mesh geometry={box} material={m.bookR} position={[-0.25, 0.87, 0]} scale={[0.38, 0.05, 0.28]} />
        <mesh geometry={box} material={m.paper} position={[0.25, 0.86, 0.05]} scale={[0.32, 0.03, 0.22]} />
      </group>

      {/* Rows of classic Vietnamese wooden student desks with open notebooks & textbooks */}
      {[-2.35, 2.35].map((dx, col) =>
        [2.2, 4.2, 6.2].map((dz, row) => (
          <group key={`${col}-${row}`} position={[dx, 0, dz]}>
            <mesh geometry={box} material={m.wood} position={[0, 0.72, 0]} scale={[1.85, 0.08, 0.56]} castShadow receiveShadow />
            <mesh geometry={box} material={m.woodD} position={[0, 0.56, 0.02]} scale={[1.75, 0.16, 0.46]} />
            <mesh geometry={box} material={m.iron} position={[-0.82, 0.36, 0]} scale={[0.07, 0.72, 0.48]} />
            <mesh geometry={box} material={m.iron} position={[0.82, 0.36, 0]} scale={[0.07, 0.72, 0.48]} />
            {/* Open notebook & textbook on each desk */}
            <mesh geometry={box} material={m.paper} position={[-0.38, 0.77, 0]} scale={[0.38, 0.025, 0.26]} />
            <mesh geometry={box} material={col === 0 ? m.bookB : m.bookR} position={[0.42, 0.78, -0.04]} scale={[0.3, 0.04, 0.22]} />
            {/* Bench */}
            <mesh geometry={box} material={m.wood} position={[0, 0.44, 0.55]} scale={[1.8, 0.07, 0.32]} castShadow />
            <mesh geometry={box} material={m.iron} position={[-0.78, 0.22, 0.55]} scale={[0.06, 0.44, 0.28]} />
            <mesh geometry={box} material={m.iron} position={[0.78, 0.22, 0.55]} scale={[0.06, 0.44, 0.28]} />
          </group>
        )),
      )}

      {/* Spinning / Stopped Ceiling Fan + Fluorescent Lights + Corner Plant */}
      <group position={[0, 3.85, 2.2]}>
        <mesh geometry={cyl} material={m.iron} position={[0, 0.22, 0]} scale={[0.08, 0.44, 0.08]} />
        <group rotation={[0, fanRot, 0]}>
          {[0, 1, 2].map((i) => (
            <group key={i} rotation={[0, (i * Math.PI * 2) / 3, 0]}>
              <mesh geometry={box} material={m.fanBlade} position={[0.72, 0, 0]} scale={[1.25, 0.03, 0.22]} />
            </group>
          ))}
        </group>
      </group>
      {[-2.4, 2.4].map((lx, i) => (
        <mesh key={i} geometry={box} material={powerOn ? m.lampOn : m.lampOff} position={[lx, 4.1, 2.2]} scale={[0.18, 0.08, 2.4]} />
      ))}
      <group position={[5.6, 0, -1.2]}>
        <mesh geometry={cyl} material={m.pot} position={[0, 0.3, 0]} scale={[0.45, 0.6, 0.45]} castShadow />
        <mesh geometry={sph} material={m.plant} position={[0, 0.9, 0]} scale={[0.78, 0.88, 0.78]} castShadow />
      </group>
      {/* Wall clock */}
      <mesh geometry={cyl} material={m.iron} position={[3.4, 3.3, -2.02]} rotation={[Math.PI / 2, 0, 0]} scale={[0.55, 0.08, 0.55]} />
      <mesh geometry={cyl} material={m.ceiling} position={[3.4, 3.3, -1.97]} rotation={[Math.PI / 2, 0, 0]} scale={[0.46, 0.05, 0.46]} />
    </group>
  );
};
