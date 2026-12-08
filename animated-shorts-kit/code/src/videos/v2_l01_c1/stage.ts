// Stage for v2_l01_c1 (Chapter 1: Phút đầu tiên & Đêm không đèn — 8 beats, 6 distinct locations)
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

  if (name === 'b01_blackout') {
    const blackedOut = t >= 0.22;
    const step = blackedOut ? Math.min(1, (t - 0.22) * 1.4) : 0;
    people.push({
      who: 'hung',
      p: [-1.1 + step * 0.9, 0, 0.45],
      act: !blackedOut ? 'idle' : t < 0.58 ? 'fall' : 'lookSide',
      dir: 1,
      expr: blackedOut ? 'surprised' : 'happy',
      lf,
    });
    people.push({
      who: 'lan_anh',
      p: [1.2 - step * 0.4, 0, 0.55],
      act: !blackedOut ? 'talk' : t < 0.6 ? 'shrug' : 'point',
      dir: -1,
      expr: blackedOut ? 'worried' : 'happy',
      lf,
    });
    tags.push({
      tag: 'livingroom_tv',
      state: 'blackout',
      p: [0.0, 1.15, -1.65],
      half: [1.2, 0.95, 0.4],
      visible: true,
    });
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'livingroom_vn', tags};
  }

  if (name === 'b02_room') {
    const walkK = Math.min(1, t * 1.3);
    people.push({
      who: 'hung',
      p: [-0.9 + walkK * 1.6, 0, 0.2],
      act: t < 0.45 ? 'walk' : t < 0.75 ? 'point' : 'shrug',
      dir: 1,
      expr: 'worried',
      lf,
    });
    people.push({
      who: 'lan_anh',
      p: [1.5 - walkK * 0.4, 0, 0.1],
      act: t < 0.5 ? 'lookSide' : 'despair',
      dir: -1,
      expr: 'worried',
      lf,
    });
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'livingroom_vn', tags};
  }

  if (name === 'b03_avenue') {
    const ped = buildCrowdPeople({
      count: 6,
      seed: 31,
      behavior: 'gather',
      origin: [0, 0, 2.3],
      spread: [7.5, 0.9],
      tag: 'pedestrians',
    }, tSec);
    people.push({who: 'chu_bv', p: [-1.4 + t * 1.6, 0, 2.1], act: t < 0.5 ? 'wave' : 'point', dir: 1, expr: 'worried', lf});
    people.push(...ped.people);
    tags.push({tag: 'traffic_light', state: 'off', p: [2.2, 2.1, -1.4], half: [0.65, 1.9, 0.65], visible: true});
    tags.push({tag: 'convoy', state: 'jammed', p: [-0.3, 0.9, -0.4], half: [3.6, 1.0, 1.8], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'avenue_vn', tags};
  }

  if (name === 'b04_signal') {
    people.push({
      who: 'pvm_host',
      p: [-2.1 + t * 0.5, 0, 0.4],
      act: t < 0.5 ? 'point' : 'think',
      dir: 1,
      expr: 'worried',
      lf,
    });
    tags.push({tag: 'signal_map', state: 'overloaded', p: [0.55, 1.5, 0], half: [1.65, 1.05, 0.25], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'signal_room', tags};
  }

  if (name === 'b05_battery') {
    people.push({
      who: 'pvm_host',
      p: [-2.0 + t * 0.45, 0, 0.4],
      act: t < 0.5 ? 'point' : 'despair',
      dir: 1,
      expr: 'surprised',
      lf,
    });
    tags.push({tag: 'battery_bar', state: 'dropping', p: [0.45, 1.35, 0], half: [1.45, 1.25, 0.55], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'power_scale', tags};
  }

  if (name === 'b06_night') {
    const residents = buildCrowdPeople({
      count: 10,
      seed: 64,
      behavior: 'gather',
      origin: [0, 0, -0.6],
      spread: [6.8, 1.4],
      tag: 'crowd',
    }, tSec);
    people.push({who: 'bac_tu', p: [-2.2 + t * 0.8, 0, 2.2], act: t < 0.5 ? 'talk' : 'lookSide', dir: 1, expr: 'worried', lf});
    people.push({who: 'co_lan', p: [2.0 - t * 0.5, 0, 2.1], act: t < 0.5 ? 'tired' : 'shrug', dir: -1, expr: 'worried', lf});
    people.push(...residents.people);
    tags.push(...residents.tags);
    tags.push({tag: 'night_houses', state: 'dim', p: [0, 2.2, -3.2], half: [4.5, 2.0, 1.2], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'night_quarter', tags};
  }

  if (name === 'b07_store') {
    const queue = buildCrowdPeople({
      count: 14,
      seed: 78,
      behavior: 'queue',
      origin: [2.4, 0, 0.3],
      spread: [7.2, 1.4],
      dir: 1,
      speed: 0.28,
      tag: 'store_queue',
    }, tSec);
    people.push({who: 'hung', p: [-2.8 + t * 1.1, 0, 1.1], act: t < 0.5 ? 'walk' : 'lookSide', dir: 1, expr: 'surprised', lf});
    people.push(...queue.people);
    tags.push(...queue.tags);
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'store_front', tags};
  }

  // b08_cliff
  const bgQueue = buildCrowdPeople({
    count: 10,
    seed: 78,
    behavior: 'queue',
    origin: [2.2, 0, -0.7],
    spread: [6.5, 0.7],
    dir: 1,
    speed: 0.18,
    tag: 'store_queue',
  }, tSec);
  people.push({who: 'pvm_host', p: [-0.2 + t * 0.35, 0, 1.2], act: t < 0.45 ? 'point' : 'present', dir: 1, expr: 'neutral', gaze: 'cam', lf});
  people.push(...bgQueue.people);
  tags.push(...bgQueue.tags);
  return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'store_front', tags};
};
