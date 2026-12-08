import {shotAt, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
export type Stage = {people: PersonP[]; carts: {p: V3; ry: number}[]; cars: any[]; meters: any[]; things: any; clock: number; nStoryCars: number; extra: string[]};
export function stage(f: number): Stage {
  const {name: sh} = shotAt(f);
  const P: PersonP[] = [];
  const cAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['present', 'happy'], barter: ['wave', 'happy'], trust: ['cheer', 'grin'],
    radio: ['think', 'happy'], end: ['wave', 'grin'],
  };
  const bAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['think', 'happy'], barter: ['present', 'grin'], trust: ['bounce', 'grin'],
    radio: ['eureka', 'happy'], end: ['proud', 'happy'],
  };
  const [ca, ce] = cAct[sh] ?? ['idle', 'neutral'];
  const [ba, be] = bAct[sh] ?? ['idle', 'neutral'];
  P.push({who: 'co_lan', p: [-0.9, 0, 6.55], act: ca, expr: ce, talk: sh === 'trust', gaze: [0.9, 1.2, 6.55]});
  P.push({who: 'bac_tu', p: [0.9, 0, 6.55], act: ba, expr: be, gaze: [-0.9, 1.2, 6.55]});
  return {people: P, carts: [], cars: [], meters: [], things: {}, clock: 0, nStoryCars: 0, extra: []};
}
