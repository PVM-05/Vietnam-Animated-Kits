import React from 'react';
import {type Tod} from '../../engine/look/look';
import {Station} from '../../engine/kits/station/station';
import {Emote3D} from '../../engine/fx/Emotes3D';
import {type StoryHudSpec} from '../../engine/fx/StoryHUD';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO = {voice: 'l01_c7/voice.wav', bed: 'l01_c7/bed.wav'};
export const HUD: StoryHudSpec = {kind: 'survival_clock', day: 20, startHour: 6, hoursSpan: 12, label: 'KHỞI ĐỘNG ĐEN LƯỚI ĐIỆN', powerOff: true};
export const useSetData = () => null;
export const SetBefore: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f, tod}) => (
  <Station
    tod={tod}
    f={f}
    stationName="GA HÀ NỘI"
    stationSub="ĐƯỜNG SẮT VIỆT NAM · TUYẾN BẮC - NAM"
    trainLabel="TÀU THỐNG NHẤT"
  />
);
export const SetAfter: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f}) => {
  const sh = shotAt(f).name;
  return (
    <>
      {sh === 'blackstart' && <Emote3D kind="exclaim" pos={[-0.9, 2.05, 6.45]} f={f} />}
      {sh === 'station' && <Emote3D kind="lightbulb" pos={[-0.9, 2.05, 6.45]} f={f} scale={1.15} />}
    </>
  );
};
