import {shotAt, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
export type Stage = {people: PersonP[]; carts: {p: V3; ry: number}[]; cars: any[]; meters: any[]; things: any; clock: number; nStoryCars: number; extra: string[]};
export function stage(f: number): Stage {
  const {name: sh} = shotAt(f);
  const P: PersonP[] = [];
  const sAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['think', 'worried'], gen: ['present', 'worried'], boss: ['point', 'proud'],
    water: ['wave', 'happy'], bank: ['think', 'worried'], end: ['proud', 'proud'],
  };
  const lAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['lookSide', 'worried'], gen: ['think', 'worried'], boss: ['eureka', 'happy'],
    water: ['present', 'happy'], bank: ['shrug', 'worried'], end: ['wave', 'happy'],
  };
  const [sa, se] = sAct[sh] ?? ['idle', 'neutral'];
  const [la, le] = lAct[sh] ?? ['idle', 'neutral'];
  P.push({who: 'sep', p: [-0.85, 0, 1.8], act: sa, expr: se, talk: sh === 'boss', gaze: sh === 'boss' ? 'cam' : [0.85, 1.2, 1.8]});
  P.push({who: 'lan_anh', p: [0.85, 0, 1.8], act: la, expr: le, gaze: [-0.85, 1.2, 1.8]});
  return {people: P, carts: [], cars: [], meters: [], things: {}, clock: 0, nStoryCars: 0, extra: []};
}
