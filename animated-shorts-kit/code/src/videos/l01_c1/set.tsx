import React from 'react';
import {type Tod} from '../../engine/look/look';
import {LivingRoom} from '../../engine/kits/livingroom/livingroom';
import {Emote3D} from '../../engine/fx/Emotes3D';
import {type StoryHudSpec} from '../../engine/fx/StoryHUD';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO = {voice: 'l01_c1/voice.wav', bed: 'l01_c1/bed.wav'};
export const HUD: StoryHudSpec = {kind: 'survival_clock', day: 1, startHour: 20, hoursSpan: 1, label: 'MẤT ĐIỆN TOÀN QUỐC', powerOff: true};
export const useSetData = () => null;
export const SetBefore: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f, tod}) => {
  const sh = shotAt(f).name;
  const powerOn = sh === 'hook';
  return <LivingRoom tod={tod} f={f} powerOn={powerOn} calMonth="THÁNG 12" calDay="08" />;
};
export const SetAfter: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f}) => {
  const sh = shotAt(f).name;
  return (
    <>
      {sh === 'blackout' && <Emote3D kind="exclaim" pos={[-0.9, 2.05, 1.8]} f={f} />}
      {sh === 'dialog' && <Emote3D kind="question" pos={[0.9, 2.05, 1.8]} f={f} />}
      {sh === 'shock' && <Emote3D kind="exclaim" pos={[-0.9, 2.05, 1.8]} f={f} scale={1.15} />}
    </>
  );
};
