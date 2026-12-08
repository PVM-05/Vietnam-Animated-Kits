import {shotAt, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
export type Stage = {people: PersonP[]; carts: {p: V3; ry: number}[]; cars: any[]; meters: any[]; things: any; clock: number; nStoryCars: number; extra: string[]};
export function stage(f: number): Stage {
  const {name: sh} = shotAt(f);
  const P: PersonP[] = [];
  const gAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['present', 'happy'], class: ['lookSide', 'worried'], teacher: ['present', 'grin'],
    kids: ['wave', 'happy'], hot: ['tired', 'worried'], end: ['wave', 'happy'],
  };
  const tAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['wave', 'happy'], class: ['think', 'worried'], teacher: ['eureka', 'happy'],
    kids: ['cheer', 'grin'], hot: ['slump', 'tired'], end: ['bounce', 'grin'],
  };
  const [ga, ge] = gAct[sh] ?? ['idle', 'neutral'];
  const [ta, te] = tAct[sh] ?? ['idle', 'neutral'];
  P.push({who: 'co_giao', p: [-0.9, 0, 1.4], act: ga, expr: ge, talk: sh === 'teacher', gaze: sh === 'teacher' ? 'cam' : [0.9, 1.2, 1.4]});
  P.push({who: 'teo', p: [0.9, 0, 1.4], act: ta, expr: te, sweat: sh === 'hot', gaze: [-0.9, 1.2, 1.4]});
  return {people: P, carts: [], cars: [], meters: [], things: {}, clock: 0, nStoryCars: 0, extra: []};
}
