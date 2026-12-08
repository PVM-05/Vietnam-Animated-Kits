import type {Tod} from '../../engine/look/look';
export const TOD: [number, Tod][] = [[0, 'golden'], [28, 'day']];
export const INTERIOR = {
  shots: [] as string[],
  centre: [0, 0] as [number, number],
  pool: [0, 0, 0] as [number, number, number],
  lamp: [0, 2.3, 0] as [number, number, number],
  lampPt: [0, 2.25, 0] as [number, number, number],
  cool: [0, 2.2, 0] as [number, number, number],
  warm: [0, 2.7, 0] as [number, number, number],
};
export const MOOD = (f: number) => (f < 480 ? 0.72 : Math.max(0, 0.72 - (f - 480) / 180));
