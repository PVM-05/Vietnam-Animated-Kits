import type {Tod} from '../../engine/look/look';
import {SHOT_REAL as R} from './timeline';

export const TOD: [number, Tod][] = [
  [0, 'day'],
  [R.s02_lab, 'golden'],
  [R.s03_chart, 'day'],
  [R.s04_brain, 'night'],
  [R.s05_street_tip, 'golden'],
];
export const INTERIOR = {
  shots: ['s02_lab', 's03_chart', 's04_brain'],
  centre: [0, 0] as [number, number],
  pool: [0, 0, 0] as [number, number, number],
  lamp: [0, 2.8, 0] as [number, number, number],
  lampPt: [0, 2.6, 0] as [number, number, number],
  cool: [0, 2.3, 0] as [number, number, number],
  warm: [0, 2.8, 0] as [number, number, number],
};
export const MOOD = (_f: number) => 0;
