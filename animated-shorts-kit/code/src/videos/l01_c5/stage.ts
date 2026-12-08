import {shotAt, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
export type Stage = {people: PersonP[]; carts: {p: V3; ry: number}[]; cars: any[]; meters: any[]; things: any; clock: number; nStoryCars: number; extra: string[]};
export function stage(f: number): Stage {
  const {name: sh} = shotAt(f);
  const P: PersonP[] = [];
  const oAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['think', 'worried'], port: ['present', 'happy'], boat: ['wave', 'grin'],
    worker: ['proud', 'grin'], shift: ['cheer', 'happy'], end: ['proud', 'proud'],
  };
  const tAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['lookSide', 'worried'], port: ['wave', 'happy'], boat: ['cheer', 'grin'],
    worker: ['bounce', 'happy'], shift: ['present', 'grin'], end: ['cheer', 'grin'],
  };
  const [oa, oe] = oAct[sh] ?? ['idle', 'neutral'];
  const [ta, te] = tAct[sh] ?? ['idle', 'neutral'];
  P.push({who: 'ong_bay', p: [-0.9, 0, 6.55], act: oa, expr: oe, talk: sh === 'worker', gaze: sh === 'worker' ? 'cam' : [0.9, 1.2, 6.55]});
  P.push({who: 'tho_vn', p: [0.9, 0, 6.55], act: ta, expr: te, gaze: [-0.9, 1.2, 6.55]});
  return {people: P, carts: [], cars: [], meters: [], things: {}, clock: 0, nStoryCars: 0, extra: []};
}
