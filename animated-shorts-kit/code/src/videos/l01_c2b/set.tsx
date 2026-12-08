import React from 'react';
import {type Tod} from '../../engine/look/look';
import {Classroom} from '../../engine/kits/classroom/classroom';
import {Emote3D} from '../../engine/fx/Emotes3D';
import {type StoryHudSpec} from '../../engine/fx/StoryHUD';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO = {voice: 'l01_c2b/voice.wav', bed: 'l01_c2b/bed.wav'};
export const HUD: StoryHudSpec = {kind: 'survival_clock', day: 2, startHour: 7, hoursSpan: 4, label: 'TRƯỜNG HỌC KHÔNG ĐIỆN', powerOff: true};
export const useSetData = () => null;
export const SetBefore: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f, tod}) => (
  <Classroom tod={tod} f={f} powerOn={false} boardTitle="BÀI GIẢNG NGỮ VĂN" boardLine1="PHẦN 1: PHÂN TÍCH TÁC PHẨM" boardLine2="THẢO LUẬN NHÓM TẠI LỚP" />
);
export const SetAfter: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f}) => {
  const sh = shotAt(f).name;
  return (
    <>
      {sh === 'teacher' && <Emote3D kind="lightbulb" pos={[-0.9, 2.05, 1.4]} f={f} />}
      {sh === 'kids' && <Emote3D kind="heart" pos={[0.9, 2.05, 1.4]} f={f} />}
    </>
  );
};
