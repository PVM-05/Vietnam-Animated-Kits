// Light story for 05_sep_nho_5_phut: shifts from warm afternoon office to late-night 9 PM overtime blue mood!
import type {Tod} from '../../engine/look/look';
import {SHOT_START} from './timeline';

export const TOD: [number, Tod][] = [[0, 'day'], [12, 'golden']];
export const INTERIOR = {
  shots: ['hook', 'five', 'esc1', 'esc2', 'night', 'punch'],
  centre: [12, 0.5] as [number, number],
  pool: [11.8, 0, -0.3] as [number, number, number],
  lamp: [11.8, 2.75, 0.1] as [number, number, number],
  lampPt: [11.8, 2.55, 0.1] as [number, number, number],
  cool: [12.0, 2.2, 2.8] as [number, number, number],
  warm: [11.8, 2.6, 0.2] as [number, number, number],
};
/** Transitions to blue 9 PM overtime night mood when 'night' starts */
export const MOOD = (f: number) => {
  const ns = SHOT_START.night ?? 500;
  if (f < ns - 15) return 0;
  return Math.min(0.82, Math.max(0, (f - (ns - 15)) / 30) * 0.82);
};
