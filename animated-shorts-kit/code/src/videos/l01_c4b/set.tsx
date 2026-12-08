import React from 'react';
import {type Tod} from '../../engine/look/look';
import {Office} from '../../engine/kits/office/office';
import {Emote3D} from '../../engine/fx/Emotes3D';
import {type StoryHudSpec} from '../../engine/fx/StoryHUD';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO = {voice: 'l01_c4b/voice.wav', bed: 'l01_c4b/bed.wav'};
export const HUD: StoryHudSpec = {kind: 'survival_clock', day: 4, startHour: 14, hoursSpan: 8, label: 'MÁY PHÁT DỰ PHÒNG BỆNH VIỆN', powerOff: true};
export const useSetData = () => null;
export const SetBefore: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({tod}) => (
  <Office tod={tod} powerOn={false} boardTitle="TRUNG TÂM ĐIỀU HÀNH HẠ TẦNG" boardSub="CẤP CỨU · TRẠM BƠM NƯỚC · NHIÊN LIỆU" />
);
export const SetAfter: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f}) => {
  const sh = shotAt(f).name;
  return <>{sh === 'boss' && <Emote3D kind="exclaim" pos={[-0.85, 2.05, 1.8]} f={f} />}</>;
};
