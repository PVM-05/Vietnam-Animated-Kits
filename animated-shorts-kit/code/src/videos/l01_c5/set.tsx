import React from 'react';
import {type Tod} from '../../engine/look/look';
import {Harbor} from '../../engine/kits/harbor/harbor';
import {Emote3D} from '../../engine/fx/Emotes3D';
import {type StoryHudSpec} from '../../engine/fx/StoryHUD';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO = {voice: 'l01_c5/voice.wav', bed: 'l01_c5/bed.wav'};
export const HUD: StoryHudSpec = {kind: 'survival_clock', day: 6, startHour: 9, hoursSpan: 12, label: 'VẬN TẢI ĐƯỜNG SÔNG', powerOff: true};
export const useSetData = () => null;
export const SetBefore: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f, tod}) => (
  <Harbor
    tod={tod}
    f={f}
    pierSign="BẾN CẢNG SÔNG HỒNG"
    pierSub="VẬN TẢI HÀNG HÓA · LƯƠNG THỰC"
    shipName="TÀU VẬN TẢI 09"
    bannerTop="BẾN TIẾP NHẬN NÔNG SẢN & GẠO"
    bannerSub="ĐỒNG BẰNG SÔNG HỒNG · MIỀN TÂY"
    showBanner={true}
  />
);
export const SetAfter: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f}) => {
  const sh = shotAt(f).name;
  return (
    <>
      {sh === 'worker' && <Emote3D kind="lightbulb" pos={[-0.9, 2.05, 6.55]} f={f} />}
      {sh === 'end' && <Emote3D kind="heart" pos={[0.0, 2.15, 6.55]} f={f} />}
    </>
  );
};
