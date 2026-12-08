// Stage for v2_l01_c3 (Long 16:9 Chapter 3: Bệnh Viện Cạn Dầu & Cuộc Di Tản — 5 beats, 5 locations)
import {shotAt, type V3} from '../../engine/core/clock';
import type {PersonP} from '../../engine/chars/rig';
import {buildCrowdPeople} from '../../engine/fx/Crowd';
import type {TaggedEntity} from '../../engine/check/beats_types';

export type CartS = {p: V3; ry: number; fill: number; sc?: number};
export type CarS = {p: V3; ry: number; col: string};
export type Stage = {
  people: PersonP[];
  carts: CartS[];
  cars: CarS[];
  meters: {p: V3}[];
  things: Record<string, any>;
  extra: string[];
  location: string;
  tags: TaggedEntity[];
};

export const stage = (f: number): Stage => {
  const {name, t, lf} = shotAt(f);
  const tSec = f / 30;
  const people: PersonP[] = [];
  const tags: TaggedEntity[] = [];
  const extra: string[] = [];

  if (name === 'c3_01_hospital') {
    const crowd = buildCrowdPeople({
      count: 10,
      seed: 131,
      behavior: 'gather',
      origin: [0.5, 0, -1.3],
      spread: [6.8, 1.0],
      tag: 'crowd',
    }, tSec);
    people.push({who: 'hung', p: [-2.1 + t * 0.65, 0, 1.1], act: t < 0.5 ? 'walk' : 'point', dir: 1, expr: 'worried', lf});
    people.push(...crowd.people);
    tags.push(...crowd.tags);
    tags.push({tag: 'hospital_gate', state: 'emergency', p: [0, 2.2, -3.2], half: [3.2, 2.0, 1.0], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'hospital_ext', tags};
  }

  if (name === 'c3_02_generator') {
    people.push({who: 'hung', p: [-1.5 + t * 0.65, 0, 0.55], act: t < 0.45 ? 'walk' : t < 0.75 ? 'point' : 'despair', dir: 1, expr: 'worried', lf});
    people.push({who: 'chu_bv', p: [1.55 - t * 0.4, 0, 0.45], act: t < 0.5 ? 'shrug' : 'lookSide', dir: -1, expr: 'surprised', lf});
    tags.push({tag: 'diesel_gen', state: 'low_fuel', p: [0.0, 1.05, -0.8], half: [1.3, 0.9, 0.65], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'generator_room', tags};
  }

  if (name === 'c3_03_highway') {
    const crowd = buildCrowdPeople({
      count: 10,
      seed: 133,
      behavior: 'gather',
      origin: [0, 0, -1.8],
      spread: [7.5, 0.9],
      tag: 'crowd',
    }, tSec);
    people.push({who: 'bac_tu', p: [-1.8 + t * 0.7, 0, 2.3], act: t < 0.5 ? 'wave' : 'despair', dir: 1, expr: 'worried', lf});
    people.push(...crowd.people);
    tags.push(...crowd.tags);
    tags.push({tag: 'exodus_jam', state: 'stalled', p: [0, 1.0, -0.6], half: [3.6, 1.0, 1.6], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'highway_exodus', tags};
  }

  if (name === 'c3_04_supply_chart') {
    people.push({who: 'pvm_host', p: [-1.85 + t * 0.55, 0, 0.45], act: t < 0.5 ? 'point' : 'shrug', dir: 1, expr: 'surprised', lf});
    tags.push({tag: 'supply_chart', state: 'dropped_80', p: [0.45, 1.3, 0], half: [1.45, 1.2, 0.5], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'supply_room', tags};
  }

  // c3_05_cliff
  const crowd = buildCrowdPeople({
    count: 10,
    seed: 135,
    behavior: 'gather',
    origin: [0.2, 0, -0.9],
    spread: [6.8, 1.1],
    tag: 'crowd',
  }, tSec);
  people.push({who: 'pvm_host', p: [-0.3 + t * 0.45, 0, 0.72], act: t < 0.5 ? 'talk' : 'present', dir: 1, expr: 'worried', gaze: 'cam', lf});
  people.push(...crowd.people);
  tags.push(...crowd.tags);
  return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'rainy_street', tags};
};
