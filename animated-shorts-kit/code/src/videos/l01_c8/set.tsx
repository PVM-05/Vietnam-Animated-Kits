import React from 'react';
import {type Tod} from '../../engine/look/look';
import {LivingRoom} from '../../engine/kits/livingroom/livingroom';
import {Emote3D} from '../../engine/fx/Emotes3D';
import {type StoryHudSpec} from '../../engine/fx/StoryHUD';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO = {voice: 'l01_c8/voice.wav', bed: 'l01_c8/bed.wav'};
export const HUD: StoryHudSpec = {kind: 'survival_clock', day: 30, startHour: 8, hoursSpan: 1, label: 'CÓ ĐIỆN TRỞ LẠI', powerOff: false};
export const useSetData = () => null;
export const SetBefore: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f, tod}) => (
  <LivingRoom tod={tod} f={f} powerOn={true} calMonth="THÁNG 01" calDay="07" />
);
export const SetAfter: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f}) => {
  const sh = shotAt(f).name;
  return (
    <>
      {sh === 'return' && <Emote3D kind="lightbulb" pos={[0.0, 2.2, 1.8]} f={f} scale={1.2} />}
      {sh === 'lesson3' && <Emote3D kind="heart" pos={[0.0, 2.15, 1.8]} f={f} scale={1.15} />}
      {sh === 'outro' && <Emote3D kind="question" pos={[-0.9, 2.05, 1.8]} f={f} />}
    </>
  );
};
