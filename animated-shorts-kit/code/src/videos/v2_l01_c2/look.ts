import type {Tod} from '../../engine/look/look';
import {SHOT_REAL as R} from './timeline';

export const TOD: [number, Tod][] = [
  [0, 'day'],
  [R.c2_04_water_pump, 'night'],
  [R.c2_05_fridge_chart, 'golden'],
];
export const INTERIOR = {
  shots: ['c2_01_cashier', 'c2_02_qr_dead', 'c2_04_water_pump', 'c2_05_fridge_chart'],
  centre: [0, 0] as [number, number],
  pool: [0, 0, 0] as [number, number, number],
  lamp: [0, 2.8, 0] as [number, number, number],
  lampPt: [0, 2.6, 0] as [number, number, number],
  cool: [0, 2.3, 0] as [number, number, number],
  warm: [0, 2.8, 0] as [number, number, number],
};
export const MOOD = (_f: number) => 0;
