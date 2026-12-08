// Dynamic lighting story for v2_l01_c1: warm living room -> night blackout -> harsh morning sun
import type {Tod} from '../../engine/look/look';
export const TOD: [number, Tod][] = [[0, 'golden'], [1.5, 'night'], [31.5, 'day']];
export const INTERIOR = {
  shots: ['b01_blackout', 'b02_room', 'b04_signal', 'b05_battery'],
  centre: [0, 0] as [number, number],
  pool: [0, 0, 0] as [number, number, number],
  lamp: [0, 2.8, 0] as [number, number, number],
  lampPt: [0, 2.6, 0] as [number, number, number],
  cool: [0, 2.3, 0] as [number, number, number],
  warm: [0, 2.8, 0] as [number, number, number],
};
export const MOOD = (_f: number) => 0;
