import {shotAt, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
export type Stage = {people: PersonP[]; carts: {p: V3; ry: number}[]; cars: any[]; meters: any[]; things: any; clock: number; nStoryCars: number; extra: string[]};
export function stage(f: number): Stage {
  const {name: sh} = shotAt(f);
  const P: PersonP[] = [];
  const extra: string[] = [];
  if (sh === 'lights') extra.push('speedlines');
  const oAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['lookSide', 'worried'], grid: ['eureka', 'happy'], lights: ['cheer', 'grin'],
    phone: ['wave', 'grin'], end: ['proud', 'grin'],
  };
  const tAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['think', 'worried'], grid: ['present', 'happy'], lights: ['bounce', 'grin'],
    phone: ['cheer', 'happy'], end: ['wave', 'grin'],
  };
  const [oa, oe] = oAct[sh] ?? ['idle', 'neutral'];
  const [ta, te] = tAct[sh] ?? ['idle', 'neutral'];
  P.push({who: 'ong_bay', p: [-0.9, 0, 6.55], act: oa, expr: oe, talk: sh === 'lights', gaze: sh === 'lights' ? 'cam' : [0.9, 1.2, 6.55]});
  P.push({who: 'tho_vn', p: [0.9, 0, 6.55], act: ta, expr: te, gaze: [-0.9, 1.2, 6.55]});
  return {people: P, carts: [], cars: [], meters: [], things: {}, clock: 0, nStoryCars: 0, extra};
}
