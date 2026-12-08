import React from 'react';
import {type Tod} from '../../engine/look/look';
import {Harbor} from '../../engine/kits/harbor/harbor';
import {Emote3D} from '../../engine/fx/Emotes3D';
import {type StoryHudSpec} from '../../engine/fx/StoryHUD';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO = {voice: 'l01_c7b/voice.wav', bed: 'l01_c7b/bed.wav'};
export const HUD: StoryHudSpec = {kind: 'survival_clock', day: 28, startHour: 18, hoursSpan: 4, label: 'HÒA LƯỚI 500KV THÀNH CÔNG', powerOff: false};
export const useSetData = () => null;
export const SetBefore: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f, tod}) => (
  <Harbor
    tod={tod}
    f={f}
    pierSign="CẢNG HẢI PHÒNG"
    pierSub="BẾN TÀU VẬN TẢI · KHU VỰC 1"
    shipName="TÀU VẬN TẢI 09"
    bannerTop="CẢNG SÔNG HỒNG · HẢI PHÒNG"
    bannerSub="VẬN TẢI THỦY NỘI ĐỊA VIỆT NAM"
    showBanner={true}
  />
);
export const SetAfter: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f}) => {
  const sh = shotAt(f).name;
  return <>{sh === 'lights' && <Emote3D kind="lightbulb" pos={[-0.9, 2.05, 6.55]} f={f} scale={1.15} />}</>;
};
