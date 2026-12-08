import type {Tod} from '../../engine/look/look';
import {SHOT_REAL as R} from './timeline';

export const TOD: [number, Tod][] = [
  [0, 'night'],
  [R.c3_03_highway, 'golden'],
  [R.c3_04_supply_chart, 'night'],
  [R.c3_05_cliff, 'night'],
];
export const INTERIOR = {
  shots: ['c3_02_generator', 'c3_04_supply_chart'],
  centre: [0, 0] as [number, number],
  pool: [0, 0, 0] as [number, number, number],
  lamp: [0, 2.8, 0] as [number, number, number],
  lampPt: [0, 2.6, 0] as [number, number, number],
  cool: [0, 2.3, 0] as [number, number, number],
  warm: [0, 2.8, 0] as [number, number, number],
};
export const MOOD = (_f: number) => 0;
