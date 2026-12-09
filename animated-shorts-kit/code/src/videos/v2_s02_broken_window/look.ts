// Look & lighting for v2_s02_broken_window (day -> warm golden VN alley -> bright clean outro)
import type {Tod} from '../../engine/look/look';
import {SHOT_REAL as R} from './timeline';

export const TOD: [number, Tod][] = [
  [0, 'day'],
  [R.b07_vn_alley ?? 28, 'golden'],
  [R.b08_outro ?? 34, 'day'],
];

export const INTERIOR = {
  shots: ['b03_newspaper', 'b06_domino'],
  centre: [0, 0] as [number, number],
  pool: [0, 0, 0] as [number, number, number],
  lamp: [0, 2.8, 0] as [number, number, number],
  lampPt: [0, 2.6, 0] as [number, number, number],
  cool: [0, 2.2, 0] as [number, number, number],
  warm: [0, 2.7, 0] as [number, number, number],
};

export const MOOD = (_f: number) => 0;
