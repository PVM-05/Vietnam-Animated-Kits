// Stage for _template_long (16:9 horizontal blocking, 5 beats across 4 locations)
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

  if (name === 'avenue') {
    people.push({who: 'pvm_host', p: [-2.4 + t * 3.5, 0, 2.0], act: 'run', dir: 1, expr: 'worried', lf});
    tags.push({tag: 'convoy', state: 'stopped', p: [0, 1.0, -1.0], half: [3.2, 1.0, 1.4], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'avenue', tags};
  }

  if (name === 'map_room') {
    people.push({who: 'pvm_host', p: [-2.2 + t * 0.4, 0, 0.4], act: t < 0.5 ? 'point' : 'think', dir: 1, expr: 'neutral', lf});
    tags.push({tag: 'route_map', state: 'tracing', p: [0.6, 1.5, 0], half: [1.6, 1.0, 0.2], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'map_room', tags};
  }

  if (name === 'warehouse') {
    people.push({who: 'pvm_host', p: [-1.8, 0, 0.3], act: t < 0.5 ? 'carry' : 'despair', dir: 1, expr: 'worried', lf});
    people.push({who: 'co_lan', p: [2.0, 0, 0.3], act: t < 0.5 ? 'work' : 'shrug', dir: -1, expr: 'worried', lf});
    tags.push({tag: 'supply_stack', state: 'dropping', p: [0.1, 1.2, -0.3], half: [1.1, 1.2, 0.6], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'warehouse', tags};
  }

  if (name === 'station_yard') {
    const crowd = buildCrowdPeople({
      count: 14,
      seed: 108,
      behavior: 'queue',
      origin: [2.5, 0, -0.8],
      spread: [8.5, 1.8],
      dir: 1,
      speed: 0.25,
      tag: 'crowd',
    }, tSec);
    people.push({who: 'pvm_host', p: [-3.2, 0, 1.2], act: 'present', dir: 1, expr: 'worried', lf});
    people.push(...crowd.people);
    tags.push(...crowd.tags);
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'station_yard', tags};
  }

  // hook_next
  people.push({who: 'pvm_host', p: [0, 0, 0], act: t < 0.5 ? 'think' : 'point', dir: 1, expr: 'neutral', gaze: 'cam', lf});
  return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'station_yard', tags};
};
