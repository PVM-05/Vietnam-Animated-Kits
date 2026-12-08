import {shotAt, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
export type Stage = {people: PersonP[]; carts: {p: V3; ry: number}[]; cars: any[]; meters: any[]; things: any; clock: number; nStoryCars: number; extra: string[]};
export function stage(f: number): Stage {
  const {name: sh} = shotAt(f);
  const P: PersonP[] = [];
  const cAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['present', 'worried'], fridge: ['shrug', 'shock'], shop: ['point', 'worried'],
    water: ['tired', 'sad'], kind: ['wave', 'happy'], end: ['think', 'worried'],
  };
  const bAct: Record<string, [PersonP['act'], PersonP['expr']]> = {
    intro: ['lookSide', 'worried'], fridge: ['think', 'worried'], shop: ['shrug', 'shock'],
    water: ['slump', 'tired'], kind: ['cheer', 'grin'], end: ['present', 'happy'],
  };
  const [ca, ce] = cAct[sh] ?? ['idle', 'neutral'];
  const [ba, be] = bAct[sh] ?? ['idle', 'neutral'];
  P.push({who: 'co_lan', p: [-0.9, 0, 6.55], act: ca, expr: ce, talk: sh === 'shop', sweat: sh === 'shop', gaze: [0.9, 1.2, 6.55]});
  P.push({who: 'ba_nam', p: [0.9, 0, 6.55], act: ba, expr: be, sweat: sh === 'water', gaze: [-0.9, 1.2, 6.55]});
  return {people: P, carts: [], cars: [], meters: [], things: {}, clock: 0, nStoryCars: 0, extra: []};
}
