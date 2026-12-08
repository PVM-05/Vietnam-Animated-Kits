// Stage for v2_l01_c2 (Long 16:9 Chapter 2: Cơn Sốt Tiền Mặt & Nước Sạch — 6 beats, 5 locations)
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

  if (name === 'c2_01_cashier') {
    people.push({who: 'hung', p: [-0.85 + t * 0.3, 0, 0.55], act: t < 0.5 ? 'shrug' : 'point', dir: 1, expr: 'worried', lf});
    // Shopkeeper Lan Anh stands BEHIND the wooden cashier counter (z=-1.05 vs counter z=-0.45, H=2!)
    people.push({who: 'lan_anh', p: [0.55 - t * 0.15, 0, -1.05], act: t < 0.5 ? 'talk' : 'despair', dir: -1, expr: 'worried', lf});
    tags.push({tag: 'cashier_counter', state: 'blocked', p: [0.0, 0.75, -0.45], half: [1.35, 0.7, 0.45], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'grocery_cashier', tags};
  }

  if (name === 'c2_02_qr_dead') {
    people.push({who: 'hung', p: [-0.95 + t * 0.28, 0, 0.55], act: t < 0.5 ? 'lookSide' : 'despair', dir: 1, expr: 'surprised', lf});
    people.push({who: 'lan_anh', p: [0.5 - t * 0.15, 0, -1.05], act: t < 0.5 ? 'point' : 'shrug', dir: -1, expr: 'worried', lf});
    tags.push({tag: 'qr_stand', state: 'dead', p: [0.0, 1.15, -0.35], half: [0.65, 0.55, 0.35], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'grocery_cashier', tags};
  }

  if (name === 'c2_03_atm_queue') {
    const queue = buildCrowdPeople({
      count: 12,
      seed: 91,
      behavior: 'queue',
      origin: [2.4, 0, 0.2],
      spread: [7.0, 1.2],
      dir: -1,
      speed: 0.22,
      tag: 'atm_queue',
    }, tSec);
    people.push({who: 'hung', p: [-2.6 + t * 0.7, 0, 0.9], act: t < 0.5 ? 'walk' : 'despair', dir: 1, expr: 'worried', lf});
    people.push(...queue.people);
    tags.push(...queue.tags);
    tags.push({tag: 'atm_booth', state: 'blackout', p: [-3.4, 1.4, -1.6], half: [1.3, 1.3, 0.7], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'atm_street', tags};
  }

  if (name === 'c2_04_water_pump') {
    people.push({who: 'pvm_host', p: [-2.0 + t * 0.45, 0, 0.45], act: t < 0.5 ? 'point' : 'think', dir: 1, expr: 'worried', lf});
    tags.push({tag: 'water_tower_diagram', state: 'dry_above_5', p: [0.5, 1.5, 0], half: [1.65, 1.05, 0.3], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'pump_room', tags};
  }

  if (name === 'c2_05_fridge_chart') {
    people.push({who: 'pvm_host', p: [-1.95 + t * 0.45, 0, 0.45], act: t < 0.5 ? 'present' : 'shrug', dir: 1, expr: 'surprised', lf});
    tags.push({tag: 'price_chart', state: 'spiking', p: [0.45, 1.3, 0], half: [1.45, 1.2, 0.5], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'kitchen_price', tags};
  }

  // c2_06_cliff
  const crowd = buildCrowdPeople({
    count: 10,
    seed: 102,
    behavior: 'gather',
    origin: [0.2, 0, -0.9],
    spread: [6.8, 1.1],
    tag: 'crowd',
  }, tSec);
  people.push({who: 'pvm_host', p: [-0.3 + t * 0.35, 0, 0.72], act: t < 0.5 ? 'talk' : 'present', dir: 1, expr: 'worried', gaze: 'cam', lf});
  people.push(...crowd.people);
  tags.push(...crowd.tags);
  return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'afternoon_street', tags};
};
