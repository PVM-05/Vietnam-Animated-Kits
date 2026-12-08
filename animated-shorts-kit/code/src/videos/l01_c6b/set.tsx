import React from 'react';
import {type Tod} from '../../engine/look/look';
import {useMats, Set, type Mats} from '../../engine/kits/grocery/store';
import {Town} from '../../engine/kits/downtown/town';
import {PolyModel} from '../../engine/kits/PolyModel';
import {Emote3D} from '../../engine/fx/Emotes3D';
import {type StoryHudSpec} from '../../engine/fx/StoryHUD';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO = {voice: 'l01_c6b/voice.wav', bed: 'l01_c6b/bed.wav'};
export const HUD: StoryHudSpec = {kind: 'survival_clock', day: 14, startHour: 10, hoursSpan: 6, label: 'KINH TẾ TRAO ĐỔI & ĐÀI RADIO', powerOff: true};
export const useSetData = () => useMats({title: 'TẠP HÓA ĐẦU XÓM', sub: 'GẠO · RAU CỦ · ĐỒ DÙNG GIA ĐÌNH', city: 'VIỆT NAM', year: '2002'});
export const SetBefore: React.FC<{d: Mats; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({d, f, tod}) => (
  <>
    <Set m={d} f={f} />
    <Town tod={tod} vn />
    <PolyModel file="rental-scooter-031ee2.glb" position={[-3.2, 0, 7.2]} rotation={[0, 0.4, 0]} height={1.08} />
    <PolyModel file="wooden-crate-e46521.glb" position={[2.8, 0, 5.8]} height={0.78} />
  </>
);
export const SetAfter: React.FC<{d: Mats; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f}) => {
  const sh = shotAt(f).name;
  return <>{(sh === 'trust' || sh === 'end') && <Emote3D kind="heart" pos={[0.0, 2.15, 6.55]} f={f} />}</>;
};
