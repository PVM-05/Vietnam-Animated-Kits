// Stage for v2_l01_c4 (Long 16:9 Chapter 4: Chợ Đổi Đồ & Tình Làng Nghĩa Xóm — 5 beats, 5 locations)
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

  if (name === 'c4_01_barter') {
    const crowd = buildCrowdPeople({
      count: 12,
      seed: 141,
      behavior: 'gather',
      origin: [0, 0, 0.2],
      spread: [7.6, 1.4],
      tag: 'crowd',
    }, tSec);
    people.push({who: 'hung', p: [-1.8 + t * 0.65, 0, 1.2], act: t < 0.5 ? 'walk' : 'talk', dir: 1, expr: 'neutral', lf});
    people.push(...crowd.people);
    tags.push(...crowd.tags);
    tags.push({tag: 'barter_stalls', state: 'active', p: [0, 1.1, -1.2], half: [3.2, 1.0, 0.8], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'barter_market', tags};
  }

  if (name === 'c4_02_cook') {
    const neighbors = buildCrowdPeople({
      count: 6,
      seed: 142,
      behavior: 'gather',
      origin: [0, 0, -1.2],
      spread: [5.5, 0.9],
      tag: 'neighbors',
    }, tSec);
    people.push({who: 'hung', p: [-1.45 + t * 0.45, 0, 0.55], act: t < 0.5 ? 'talk' : 'point', dir: 1, expr: 'happy', lf});
    people.push({who: 'lan_anh', p: [1.45 - t * 0.35, 0, 0.5], act: t < 0.5 ? 'wave' : 'talk', dir: -1, expr: 'happy', lf});
    people.push(...neighbors.people);
    tags.push({tag: 'cook_fire', state: 'burning', p: [0, 0.55, 0.1], half: [0.85, 0.6, 0.85], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'courtyard_cook', tags};
  }

  if (name === 'c4_03_radio') {
    people.push({who: 'hung', p: [-1.25 + t * 0.4, 0, 0.5], act: t < 0.5 ? 'think' : 'talk', dir: 1, expr: 'neutral', lf});
    people.push({who: 'lan_anh', p: [1.25 - t * 0.35, 0, 0.5], act: t < 0.5 ? 'lookSide' : 'talk', dir: -1, expr: 'worried', lf});
    tags.push({tag: 'radio_set', state: 'playing', p: [0, 0.72, -0.35], half: [0.6, 0.45, 0.4], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'radio_room', tags};
  }

  if (name === 'c4_04_community') {
    const crowd = buildCrowdPeople({
      count: 8,
      seed: 144,
      behavior: 'gather',
      origin: [0, 0, -2.0],
      spread: [6.4, 0.9],
      tag: 'crowd',
    }, tSec);
    people.push({who: 'hung', p: [-1.2 + t * 0.45, 0, 0.7], act: t < 0.5 ? 'walk' : 'wave', dir: 1, expr: 'happy', lf});
    people.push({who: 'bac_tu', p: [1.1 - t * 0.3, 0, 0.7], act: t < 0.5 ? 'talk' : 'wave', dir: -1, expr: 'happy', lf});
    people.push(...crowd.people);
    tags.push({tag: 'water_share', state: 'sharing', p: [0, 0.65, 0.1], half: [1.1, 0.65, 0.6], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'community_alley', tags};
  }

  // c4_05_starry: keep crowd strictly behind pvm_host (z=-1.9 vs host z=1.05) + active motion
  const crowd = buildCrowdPeople({
    count: 10,
    seed: 145,
    behavior: 'gather',
    origin: [0.2, 0, -1.9],
    spread: [6.8, 0.9],
    tag: 'crowd',
  }, tSec);
  const hostAct = t < 0.33 ? 'present' : t < 0.66 ? 'walk' : 'talk';
  people.push({who: 'pvm_host', p: [-0.55 + t * 0.85, 0, 1.05], act: hostAct, dir: 1, expr: 'neutral', gaze: 'cam', lf});
  people.push(...crowd.people);
  tags.push(...crowd.tags);
  return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'starry_street', tags};
};
