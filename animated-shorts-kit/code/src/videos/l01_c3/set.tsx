import React from 'react';
import {type Tod} from '../../engine/look/look';
import {useMats, Set, type Mats} from '../../engine/kits/grocery/store';
import {Town, StreetClock} from '../../engine/kits/downtown/town';
import {PolyModel} from '../../engine/kits/PolyModel';
import {Emote3D} from '../../engine/fx/Emotes3D';
import {type StoryHudSpec} from '../../engine/fx/StoryHUD';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO = {voice: 'l01_c3/voice.wav', bed: 'l01_c3/bed.wav'};
export const HUD: StoryHudSpec = {kind: 'survival_clock', day: 1, startHour: 12, hoursSpan: 12, label: 'GIAO THÔNG TÊ LIỆT', powerOff: true};
export const useSetData = () => useMats({title: 'CỬA HÀNG BÁCH HÓA PHỐ CỔ', sub: 'HÀNG TIÊU DÙNG · ĐỒ GIA DỤNG', city: 'HÀ NỘI', year: '1998'});
export const SetBefore: React.FC<{d: Mats; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({d, f, tod}) => {
  // Bumper-to-bumper traffic inching slowly forward
  const inch = Math.sin(f / 40) * 0.12;
  return (
    <>
      <Set m={d} f={f} />
      <Town tod={tod} vn />
      <StreetClock hours={12 + (f / 900) * 12} />
      {/* Polyfork Traffic Light (dark / off) at the intersection */}
      <PolyModel file="traffic-light-b217a2.glb" position={[6.5, 0, 8.1]} rotation={[0, -Math.PI / 2, 0]} height={4.1} />
      {/* Bumper-to-bumper Polyfork Cars, Truck & Motorbikes/Scooters jamming both lanes! */}
      <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[-8.8 + inch, 0, 10.6]} rotation={[0, Math.PI / 2, 0]} height={1.45} tint="#c8432a" />
      <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[-3.8 + inch, 0, 10.6]} rotation={[0, Math.PI / 2, 0]} height={1.45} tint="#2f5f8f" />
      <PolyModel file="sound-recording-truck-e85459.glb" position={[2.2 + inch, 0, 10.8]} rotation={[0, Math.PI / 2, 0]} height={2.35} />
      <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[8.2 + inch, 0, 10.6]} rotation={[0, Math.PI / 2, 0]} height={1.45} tint="#e6b23a" />
      {/* Second lane of cars & Vietnamese scooters */}
      <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[-6.2 - inch, 0, 14.2]} rotation={[0, -Math.PI / 2, 0]} height={1.45} tint="#3f7a5a" />
      <PolyModel file="boxy-sedan-70s-7d55f7.glb" position={[0.4 - inch, 0, 14.2]} rotation={[0, -Math.PI / 2, 0]} height={1.45} tint="#d8d2c8" />
      <PolyModel file="rental-scooter-031ee2.glb" position={[-1.4 + inch, 0, 9.1]} rotation={[0, Math.PI / 2, 0]} height={1.08} tint="#c8432a" />
      <PolyModel file="rental-scooter-031ee2.glb" position={[0.2 + inch, 0, 9.2]} rotation={[0, Math.PI / 2, 0]} height={1.08} tint="#2f6f8f" />
      <PolyModel file="rental-scooter-031ee2.glb" position={[1.8 + inch, 0, 9.0]} rotation={[0, Math.PI / 2, 0]} height={1.08} tint="#f2b234" />
      <PolyModel file="rental-scooter-031ee2.glb" position={[-3.2 + inch, 0, 12.6]} rotation={[0, Math.PI / 2, 0]} height={1.08} tint="#ffffff" />
      <PolyModel file="rental-scooter-031ee2.glb" position={[4.4 + inch, 0, 12.7]} rotation={[0, Math.PI / 2, 0]} height={1.08} tint="#c8432a" />
    </>
  );
};
export const SetAfter: React.FC<{d: Mats; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f}) => {
  const sh = shotAt(f).name;
  return (
    <>
      {sh === 'gas' && <Emote3D kind="exclaim" pos={[0.85, 2.05, 6.55]} f={f} />}
      {sh === 'stars' && <Emote3D kind="thought" pos={[-0.85, 2.05, 6.55]} f={f} />}
    </>
  );
};
