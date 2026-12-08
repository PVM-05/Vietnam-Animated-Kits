import {shotAt, seq, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
export type Stage = {people: PersonP[]; carts: {p: V3; ry: number}[]; cars: any[]; meters: any[]; things: any; clock: number; nStoryCars: number; extra: string[]};
export function stage(f: number): Stage {
  const {name: sh, lf} = shotAt(f);
  const P: PersonP[] = [];
  const extra: string[] = [];
  if (sh === 'shock') extra.push('speedlines');
  const hAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    hook: ['present', 'worried'], blackout: ['shrug', 'shock'], react: ['lookSide', 'worried'],
    dialog: ['wave', 'grin'], shock: ['shrug', 'shock'], end: ['think', 'sad'],
  };
  const lAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    hook: ['think', 'happy'], blackout: ['lookSide', 'shock'], react: ['think', 'worried'],
    dialog: ['cross', 'worried'], shock: ['shrug', 'shock'], end: ['slump', 'worried'],
  };
  const [ha, he] = hAct[sh] ?? ['idle', 'neutral'];
  const [la, le] = lAct[sh] ?? ['idle', 'neutral'];
  P.push({who: 'hung', p: [-0.9, 0, 1.8], act: ha, expr: he, talk: sh === 'dialog', sweat: sh === 'shock', gaze: sh === 'dialog' ? [0.9, 1.2, 1.8] : 'cam'});
  P.push({who: 'lan_anh', p: [0.9, 0, 1.8], act: la, expr: le, sweat: sh === 'blackout' || sh === 'shock', gaze: [-0.9, 1.2, 1.8]});
  return {people: P, carts: [], cars: [], meters: [], things: {}, clock: 0, nStoryCars: 0, extra};
}
