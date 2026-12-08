import React from 'react';
import {type Tod} from '../../engine/look/look';
import {useMats, Set, type Mats} from '../../engine/kits/grocery/store';
import {Town} from '../../engine/kits/downtown/town';
import {PolyModel} from '../../engine/kits/PolyModel';
import {Emote3D} from '../../engine/fx/Emotes3D';
import {type StoryHudSpec} from '../../engine/fx/StoryHUD';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO = {voice: 'l01_c4/voice.wav', bed: 'l01_c4/bed.wav'};
export const HUD: StoryHudSpec = {kind: 'survival_clock', day: 3, startHour: 8, hoursSpan: 10, label: 'TÍCH TRỮ LƯƠNG THỰC', powerOff: true};
export const useSetData = () => useMats({
  title: 'TẠP HÓA & SIÊU THỊ CÔ LAN',
  sub: 'THỰC PHẨM TƯƠI · ĐỒ KHÔ · GIA VỊ',
  city: 'HÀ NỘI',
  year: '2005',
  chalkTitle: 'BẢNG GIÁ HÔM NAY',
  chalkRows: [['MÌ GÓI', '5.000Đ'], ['NƯỚC LỌC', '10.000Đ'], ['PIN TIỂU', '15.000Đ'], ['NẾN SÁP', '12.000Đ']],
  dispTop: 'TẠP HÓA TỔNG HỢP',
  dispSub: 'GẠO · MÌ · NƯỚC UỐNG · ĐÈN PIN',
  dispTag: 'GIÁ TỐT',
});
export const SetBefore: React.FC<{d: Mats; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({d, f, tod}) => (
  <>
    <Set m={d} f={f} />
    <Town tod={tod} vn />
    <PolyModel file="wooden-crate-e46521.glb" position={[-2.6, 0, 5.9]} height={0.75} />
    <PolyModel file="wooden-crate-e46521.glb" position={[2.6, 0, 5.9]} rotation={[0, 0.25, 0]} height={0.75} />
  </>
);
export const SetAfter: React.FC<{d: Mats; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f}) => {
  const sh = shotAt(f).name;
  return (
    <>
      {sh === 'shop' && <Emote3D kind="exclaim" pos={[-0.9, 2.05, 6.55]} f={f} />}
      {sh === 'kind' && <Emote3D kind="heart" pos={[0.0, 2.15, 6.55]} f={f} scale={1.15} />}
    </>
  );
};
