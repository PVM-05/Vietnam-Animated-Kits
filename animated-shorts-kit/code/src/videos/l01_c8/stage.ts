import {shotAt, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
export type Stage = {people: PersonP[]; carts: {p: V3; ry: number}[]; cars: any[]; meters: any[]; things: any; clock: number; nStoryCars: number; extra: string[]};
export function stage(f: number): Stage {
  const {name: sh} = shotAt(f);
  const P: PersonP[] = [];
  const hAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    return: ['cheer', 'grin'], lesson1: ['present', 'happy'], lesson2: ['eureka', 'proud'],
    lesson3: ['wave', 'happy'], outro: ['present', 'grin'],
  };
  const lAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    return: ['bounce', 'grin'], lesson1: ['wave', 'happy'], lesson2: ['proud', 'happy'],
    lesson3: ['cheer', 'grin'], outro: ['wave', 'grin'],
  };
  const [ha, he] = hAct[sh] ?? ['idle', 'neutral'];
  const [la, le] = lAct[sh] ?? ['idle', 'neutral'];
  P.push({who: 'hung', p: [-0.9, 0, 1.8], act: ha, expr: he, gaze: 'cam'});
  P.push({who: 'lan_anh', p: [0.9, 0, 1.8], act: la, expr: le, gaze: 'cam'});
  return {people: P, carts: [], cars: [], meters: [], things: {}, clock: 0, nStoryCars: 0, extra: []};
}
