import type {Tod} from '../../engine/look/look';
import {SHOT_REAL as R} from './timeline';

export const TOD: [number, Tod][] = [
  [0, 'golden'],
  [R.c4_03_radio, 'night'],
  [R.c4_04_community, 'golden'],
  [R.c4_05_starry, 'night'],
];
export const INTERIOR = {
  shots: ['c4_03_radio'],
  centre: [0, 0] as [number, number],
  pool: [0, 0, 0] as [number, number, number],
  lamp: [0, 2.8, 0] as [number, number, number],
  lampPt: [0, 2.6, 0] as [number, number, number],
  cool: [0, 2.3, 0] as [number, number, number],
  warm: [0, 2.8, 0] as [number, number, number],
};
export const MOOD = (_f: number) => 0;
