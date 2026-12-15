// Look & lighting progression for 07_fake_tree_benchmark (16 cinematic shots, Action camera cadence)
import type {Tod} from '../../engine/look/look';
import {SHOT_REAL as R} from './timeline';

export const PVM_RICKS_LOOK = true;
export const PVM_CAMERA_MODE = 'Action' as const;
export const MOOD = (_f: number) => 0;

export const TOD: [number, Tod][] = [
  [0, 'day'],
  [R.s07_workshop_idea, 'workshop'],
  [R.s11_night_artillery, 'night'],
  [R.s13_morning_sentry, 'day'],
  [R.s15_sunset_reveal, 'golden'],
];

export const INTERIOR = {
  shots: ['s07_workshop_idea', 's08_workshop_cast', 's09_cutaway_split', 's10_mirror_analogy'],
  centre: [18, 0] as [number, number],
  warm: [18, 2.7, 0.2] as [number, number, number],
  lamp: [18, 3.1, 0.2] as [number, number, number],
  lampPt: [18, 2.8, 0.2] as [number, number, number],
  pool: [18, 0.8, 0.0] as [number, number, number],
  cool: [14.5, 1.9, 1.5] as [number, number, number],
};
