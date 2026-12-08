import {shotAt, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
export type Stage = {people: PersonP[]; carts: {p: V3; ry: number}[]; cars: any[]; meters: any[]; things: any; clock: number; nStoryCars: number; extra: string[]};
export function stage(f: number): Stage {
  const {name: sh} = shotAt(f);
  const P: PersonP[] = [];
  const extra: string[] = [];
  if (sh === 'bts') extra.push('speedlines');
  const sAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['cross', 'worried'], backup: ['point', 'worried'], boss: ['point', 'rage'],
    bts: ['shrug', 'shock'], qr: ['think', 'sad'], end: ['slump', 'tired'],
  };
  const hAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['think', 'worried'], backup: ['lookSide', 'worried'], boss: ['shrug', 'shock'],
    bts: ['shrug', 'shock'], qr: ['think', 'worried'], end: ['present', 'worried'],
  };
  const [sa, se] = sAct[sh] ?? ['idle', 'neutral'];
  const [ha, he] = hAct[sh] ?? ['idle', 'neutral'];
  P.push({who: 'sep', p: [-0.85, 0, 1.8], act: sa, expr: se, talk: sh === 'boss', sweat: sh === 'bts', gaze: [0.85, 1.2, 1.8]});
  P.push({who: 'hung', p: [0.85, 0, 1.8], act: ha, expr: he, sweat: sh === 'boss' || sh === 'qr', gaze: sh === 'end' ? 'cam' : [-0.85, 1.2, 1.8]});
  return {people: P, carts: [], cars: [], meters: [], things: {}, clock: 0, nStoryCars: 0, extra};
}
