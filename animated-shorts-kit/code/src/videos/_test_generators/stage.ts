import {shotAt, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
import type {TaggedEntity} from '../../engine/check/beats_types';

export type CartS = {p: V3; ry: number; fill: number; sc?: number};
export type CarS = {p: V3; ry: number; col: string};
export type Stage = {
  people: PersonP[]; carts: CartS[]; cars: CarS[]; meters: {p: V3}[]; things: Record<string, any>;
  extra: string[]; location: string; tags: TaggedEntity[];
};

export const stage = (f: number): Stage => {
  const {name, t, lf} = shotAt(f);
  if (name === 'gen_arch') {
    return {
      people: [{who: 'pvm_host', p: [-2.2 + t * 2.4, 0, 2.2], act: 'walk', dir: 1, expr: 'happy', lf}],
      carts: [], cars: [], meters: [], things: {}, extra: [], location: 'gen_arch',
      tags: [{tag: 'arch_demo', p: [0, 1.8, -1.5], half: [4.5, 2.0, 2.0], visible: true}],
    };
  }
  if (name === 'gen_nature') {
    return {
      people: [{who: 'pvm_host', p: [-3.2 + t * 1.4, 0, 2.5], act: 'point', dir: 1, expr: 'happy', lf}],
      carts: [], cars: [], meters: [], things: {}, extra: [], location: 'gen_nature',
      tags: [{tag: 'nature_demo', p: [0, 1.4, -1.0], half: [4.5, 1.8, 2.0], visible: true}],
    };
  }
  return {
    people: [{who: 'pvm_host', p: [-1.4 + t * 1.2, 0, 1.4], act: 'present', dir: 1, expr: 'happy', lf}],
    carts: [], cars: [], meters: [], things: {}, extra: [], location: 'gen_furn',
    tags: [{tag: 'furn_demo', p: [0, 1.0, -0.8], half: [3.2, 1.2, 1.5], visible: true}],
  };
};
