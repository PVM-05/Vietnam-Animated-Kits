// Look & lighting for _template_long
import type {Tod} from '../../engine/look/look';
export const TOD: [number, Tod][] = [[0, 'day'], [6.0, 'golden'], [12.0, 'night']];
export const INTERIOR = {
  shots: ['map_room', 'warehouse'],
  centre: [0, 0] as [number, number],
  pool: [0, 0, 0] as [number, number, number],
  lamp: [0, 2.5, 0] as [number, number, number],
  lampPt: [0, 2.4, 0] as [number, number, number],
  cool: [0, 2.2, 0] as [number, number, number],
  warm: [0, 2.7, 0] as [number, number, number],
};
export const MOOD = (_f: number) => 0;
