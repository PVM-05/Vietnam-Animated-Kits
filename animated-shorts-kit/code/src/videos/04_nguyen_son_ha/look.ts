// Light story for 04_nguyen_son_ha: bright day, warm practical-lit workshop for studying/inventing, golden hour for factory boom & finale.
import type {Tod} from '../../engine/look/look';
export const TOD: [number, Tod][] = [[0, 'day'], [28, 'golden']];
export const INTERIOR = {
  shots: ['study', 'fail', 'invent'],
  centre: [12, 0.5] as [number, number],
  pool: [11.8, 0, -0.3] as [number, number, number],
  lamp: [11.8, 2.75, 0.1] as [number, number, number],
  lampPt: [11.8, 2.55, 0.1] as [number, number, number],
  cool: [12.0, 2.2, 2.8] as [number, number, number],
  warm: [11.8, 2.6, 0.2] as [number, number, number],
};
export const MOOD = (_f: number) => 0;
