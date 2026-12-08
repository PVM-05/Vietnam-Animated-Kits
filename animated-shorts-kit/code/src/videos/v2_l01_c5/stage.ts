// Stage for v2_l01_c5 (Long 16:9 Chapter 5: Khởi Động Đen & Ngày Trở Lại Ánh Sáng — 5 beats, 5 locations)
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

  if (name === 'c5_01_hydro') {
    people.push({who: 'pvm_host', p: [-2.2 + t * 0.65, 0, 1.4], act: t < 0.5 ? 'point' : 'present', dir: 1, expr: 'neutral', gaze: 'cam', lf});
    tags.push({tag: 'hydro_dam', state: 'starting', p: [0.5, 2.4, -4.5], half: [4.2, 2.2, 1.2], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'hydro_dam', tags};
  }

  if (name === 'c5_02_grid') {
    people.push({who: 'pvm_host', p: [-1.85 + t * 0.55, 0, 0.45], act: t < 0.5 ? 'point' : 'walk', dir: 1, expr: 'neutral', lf});
    tags.push({tag: 'grid_board', state: 'reconnecting', p: [0.5, 1.5, 0], half: [1.65, 1.05, 0.3], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'grid_control', tags};
  }

  if (name === 'c5_03_lights_on') {
    const crowd = buildCrowdPeople({
      count: 12,
      seed: 153,
      behavior: 'gather',
      origin: [0, 0, 0.1],
      spread: [7.5, 1.3],
      tag: 'crowd',
    }, tSec);
    people.push({who: 'hung', p: [-1.4 + t * 0.6, 0, 1.2], act: t < 0.5 ? 'wave' : 'walk', dir: 1, expr: 'happy', lf});
    people.push({who: 'lan_anh', p: [1.3 - t * 0.4, 0, 1.15], act: t < 0.5 ? 'wave' : 'talk', dir: -1, expr: 'happy', lf});
    people.push(...crowd.people);
    tags.push(...crowd.tags);
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'street_lights_on', tags};
  }

  if (name === 'c5_04_livingroom') {
    const hungAct = t < 0.33 ? 'wave' : t < 0.66 ? 'walk' : 'talk';
    people.push({who: 'hung', p: [-1.45 + t * 0.78, 0, 0.45], act: hungAct, dir: 1, expr: 'happy', lf});
    people.push({who: 'lan_anh', p: [1.45 - t * 0.55, 0, 0.45], act: t < 0.5 ? 'talk' : 'wave', dir: -1, expr: 'happy', lf});
    tags.push({tag: 'livingroom_tv', state: 'on', p: [0.0, 1.15, -1.65], half: [1.2, 0.95, 0.4], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'livingroom_return', tags};
  }

  // c5_05_outro: crowd strictly behind pvm_host (z=-1.9 vs host z=1.0)
  const crowd = buildCrowdPeople({
    count: 10,
    seed: 155,
    behavior: 'gather',
    origin: [0.2, 0, -1.9],
    spread: [6.8, 0.9],
    tag: 'crowd',
  }, tSec);
  people.push({who: 'pvm_host', p: [-0.45 + t * 0.65, 0, 1.0], act: t < 0.5 ? 'present' : 'wave', dir: 1, expr: 'happy', gaze: 'cam', lf});
  people.push(...crowd.people);
  tags.push(...crowd.tags);
  return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'outro_street', tags};
};
