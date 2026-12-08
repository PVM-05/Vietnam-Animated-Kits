import React from 'react';
import {type Tod} from '../../engine/look/look';
import {MysteryVillage} from '../../engine/kits/mystery_village/mystery_village';
import {Emote3D} from '../../engine/fx/Emotes3D';
import {type StoryHudSpec} from '../../engine/fx/StoryHUD';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO = {voice: 'l01_c6/voice.wav', bed: 'l01_c6/bed.wav'};
export const HUD: StoryHudSpec = {kind: 'survival_clock', day: 12, startHour: 19, hoursSpan: 4, label: 'NHỊP SỐNG KHÔNG MÀN HÌNH', powerOff: true};
export const useSetData = () => null;
export const SetBefore: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({tod}) => (
  <MysteryVillage tod={tod} gateTitle="LÀNG CỔ YÊN BÌNH" />
);
export const SetAfter: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f}) => {
  const sh = shotAt(f).name;
  return (
    <>
      {sh === 'chat' && <Emote3D kind="heart" pos={[-0.9, 2.05, 1.8]} f={f} />}
      {sh === 'health' && <Emote3D kind="lightbulb" pos={[0.9, 2.05, 1.8]} f={f} />}
    </>
  );
};
