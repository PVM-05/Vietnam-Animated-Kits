import type {Tod} from '../../engine/look/look';
import {SHOT_REAL as R} from './timeline';

export const TOD: [number, Tod][] = [
  [0, 'golden'],
  [R.c5_02_grid, 'night'],
  [R.c5_03_lights_on, 'golden'],
  [R.c5_04_livingroom, 'day'],
  [R.c5_05_outro, 'day'],
];
export const INTERIOR = {
  shots: ['c5_02_grid', 'c5_04_livingroom'],
  centre: [0, 0] as [number, number],
  pool: [0, 0, 0] as [number, number, number],
  lamp: [0, 2.8, 0] as [number, number, number],
  lampPt: [0, 2.6, 0] as [number, number, number],
  cool: [0, 2.3, 0] as [number, number, number],
  warm: [0, 2.8, 0] as [number, number, number],
};
export const MOOD = (_f: number) => 0;
