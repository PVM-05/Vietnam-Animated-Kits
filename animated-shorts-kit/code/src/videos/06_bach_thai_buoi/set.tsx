// Set for 06_bach_thai_buoi: Dedicated 3D Vietnamese River Harbor & Full-Scale Steamship "Tàu Bình Chuẩn" (Zero grocery store!)
import React from 'react';
import {type Tod} from '../../engine/look/look';
import {Harbor} from '../../engine/kits/harbor/harbor';
import {shotAt} from '../../engine/core/clock';
import type {Stage} from './stage';

export const AUDIO: {voice: string | null; bed: string | null} = {
  voice: '06_bach_thai_buoi/voice.wav',
  bed: null,
};

export const useSetData = () => null;

export const SetBefore: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = ({f, tod}) => {
  const sh = shotAt(f).name;
  const showBanner = sh === 'turn' || sh === 'win' || sh === 'karma';
  return (
    <Harbor
      tod={tod}
      f={f}
      pierSign="BẾN TÀU BẠCH THÁI BƯỞI"
      pierSub="NAM ĐỊNH · HÀ NỘI · HẢI PHÒNG"
      shipName="TÀU BÌNH CHUẨN"
      bannerTop="NGƯỜI VIỆT ĐI TÀU VIỆT"
      bannerSub="TRƯNG TRẮC · TRƯNG NHỊ · BÌNH CHUẨN"
      showBanner={showBanner}
    />
  );
};

export const SetAfter: React.FC<{d: null; f: number; st: Stage; cam: any; vel: any; tod: Tod}> = () => null;
