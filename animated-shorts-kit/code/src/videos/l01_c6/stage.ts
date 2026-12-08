import {shotAt, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
export type Stage = {people: PersonP[]; carts: {p: V3; ry: number}[]; cars: any[]; meters: any[]; things: any; clock: number; nStoryCars: number; extra: string[]};
export function stage(f: number): Stage {
  const {name: sh} = shotAt(f);
  const P: PersonP[] = [];
  const hAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['wave', 'happy'], village: ['present', 'grin'], night: ['think', 'happy'],
    chat: ['cheer', 'grin'], health: ['proud', 'happy'], end: ['lookSide', 'worried'],
  };
  const mAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['bounce', 'happy'], village: ['cheer', 'grin'], night: ['wave', 'happy'],
    chat: ['bounce', 'grin'], health: ['wave', 'happy'], end: ['think', 'worried'],
  };
  const [ha, he] = hAct[sh] ?? ['idle', 'neutral'];
  const [ma, me] = mAct[sh] ?? ['idle', 'neutral'];
  P.push({who: 'hung', p: [-0.9, 0, 1.8], act: ha, expr: he, talk: sh === 'chat', gaze: sh === 'chat' ? 'cam' : [0.9, 1.2, 1.8]});
  P.push({who: 'mai', p: [0.9, 0, 1.8], act: ma, expr: me, gaze: [-0.9, 1.2, 1.8]});
  return {people: P, carts: [], cars: [], meters: [], things: {}, clock: 0, nStoryCars: 0, extra: []};
}
