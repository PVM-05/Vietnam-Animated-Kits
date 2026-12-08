import {shotAt, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
export type Stage = {people: PersonP[]; carts: {p: V3; ry: number}[]; cars: any[]; meters: any[]; things: any; clock: number; nStoryCars: number; extra: string[]};
export function stage(f: number): Stage {
  const {name: sh} = shotAt(f);
  const P: PersonP[] = [];
  const bAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['lookSide', 'worried'], traffic: ['point', 'shock'], gas: ['shrug', 'worried'],
    night: ['think', 'sad'], stars: ['present', 'happy'], end: ['think', 'worried'],
  };
  const tAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['think', 'worried'], traffic: ['shrug', 'worried'], gas: ['slump', 'tired'],
    night: ['lookSide', 'worried'], stars: ['eureka', 'happy'], end: ['cross', 'worried'],
  };
  const [ba, be] = bAct[sh] ?? ['idle', 'neutral'];
  const [ta, te] = tAct[sh] ?? ['idle', 'neutral'];
  P.push({who: 'bac_tu', p: [-0.85, 0, 6.55], act: ba, expr: be, talk: sh === 'stars', gaze: sh === 'stars' ? 'cam' : [0.85, 1.2, 6.55]});
  P.push({who: 'tho_vn', p: [0.85, 0, 6.55], act: ta, expr: te, sweat: sh === 'gas', gaze: [-0.85, 1.2, 6.55]});
  return {people: P, carts: [], cars: [], meters: [], things: {}, clock: 0, nStoryCars: 0, extra: []};
}
