import React from 'react';
import {type Tod} from '../../engine/look/look';
import {Office} from '../../engine/kits/office/office';
import {Emote3D} from '../../engine/fx/Emotes3D';
import {type StoryHudSpec} from '../../engine/fx/StoryHUD';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO = {voice: 'l01_c2/voice.wav', bed: 'l01_c2/bed.wav'};
export const HUD: StoryHudSpec = {kind: 'survival_clock', day: 1, startHour: 22, hoursSpan: 4, label: 'MẤT SÓNG BTS · QR ĐÓNG BĂNG', powerOff: true};
export const useSetData = () => null;
export const SetBefore: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f, tod}) => {
  const sh = shotAt(f).name;
  const powerOn = sh === 'intro' || sh === 'backup';
  return <Office tod={tod} powerOn={powerOn} boardTitle="KẾ HOẠCH DỰ ÁN QUÝ IV" boardSub="PHÒNG KINH DOANH · HỌP GIAO BAN" />;
};
export const SetAfter: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f}) => {
  const sh = shotAt(f).name;
  return (
    <>
      {sh === 'boss' && <Emote3D kind="anger" pos={[-0.85, 2.05, 1.8]} f={f} />}
      {sh === 'bts' && <Emote3D kind="exclaim" pos={[0.85, 2.05, 1.8]} f={f} />}
      {sh === 'qr' && <Emote3D kind="question" pos={[0.85, 2.05, 1.8]} f={f} />}
    </>
  );
};
