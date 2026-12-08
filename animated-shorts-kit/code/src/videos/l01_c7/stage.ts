import {shotAt, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
export type Stage = {people: PersonP[]; carts: {p: V3; ry: number}[]; cars: any[]; meters: any[]; things: any; clock: number; nStoryCars: number; extra: string[]};
export function stage(f: number): Stage {
  const {name: sh} = shotAt(f);
  const P: PersonP[] = [];
  const extra: string[] = [];
  if (sh === 'station') extra.push('speedlines');
  const sAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['point', 'worried'], blackstart: ['present', 'worried'], hydro: ['eureka', 'proud'],
    priority: ['point', 'proud'], station: ['cheer', 'grin'], end: ['proud', 'happy'],
  };
  const tAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['think', 'worried'], blackstart: ['lookSide', 'shock'], hydro: ['present', 'happy'],
    priority: ['wave', 'happy'], station: ['cheer', 'grin'], end: ['wave', 'grin'],
  };
  const [sa, se] = sAct[sh] ?? ['idle', 'neutral'];
  const [ta, te] = tAct[sh] ?? ['idle', 'neutral'];
  P.push({who: 'sep', p: [-0.9, 0, 6.45], act: sa, expr: se, talk: sh === 'station', gaze: sh === 'station' ? 'cam' : [0.9, 1.2, 6.45]});
  P.push({who: 'tho_vn', p: [0.9, 0, 6.45], act: ta, expr: te, gaze: [-0.9, 1.2, 6.45]});
  return {people: P, carts: [], cars: [], meters: [], things: {}, clock: 0, nStoryCars: 0, extra};
}
