// Stage for _template_short: demonstrates pvm_host, Crowd, expanded actions, tags & spoiler control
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

  if (name === 'street') {
    const xRun = -2.2 + t * 3.8;
    people.push({who: 'pvm_host', p: [xRun, 0, 2.2], act: 'run', dir: 1, expr: 'surprised', lf});
    tags.push({tag: 'convoy', state: 'moving', p: [0, 1.0, -1.0], half: [2.8, 0.9, 1.5], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'street', tags};
  }

  if (name === 'office') {
    const stepX = -1.2 + t * 1.4;
    people.push({who: 'pvm_host', p: [stepX, 0, 0.2], act: t < 0.5 ? 'work' : 'carry', dir: 1, expr: 'neutral', lf});
    people.push({who: 'lan_anh', p: [1.3, 0, -0.3], act: t < 0.5 ? 'exchange' : 'work', dir: -1, expr: 'neutral', lf});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'office', tags};
  }

  if (name === 'studio') {
    people.push({who: 'pvm_host', p: [-2.1 + t * 0.4, 0, 0.3], act: t < 0.5 ? 'point' : 'eureka', dir: 1, expr: 'happy', lf});
    tags.push({tag: 'trophy_chart', state: 'grown', p: [0.3, 1.5, 0], half: [1.5, 1.3, 0.6], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'studio', tags};
  }

  if (name === 'plaza') {
    const crowd = buildCrowdPeople({
      count: 10,
      seed: 77,
      behavior: 'gather',
      origin: [0, 0, -1.8],
      spread: [6.0, 2.5],
      tag: 'crowd',
    }, tSec);
    people.push({who: 'pvm_host', p: [-0.9, 0, 1.1], act: 'celebrate', dir: 1, expr: 'happy', lf});
    people.push({who: 'lan_anh', p: [0.9, 0, 1.1], act: 'cheer', dir: -1, expr: 'happy', lf});
    people.push(...crowd.people);
    tags.push(...crowd.tags);
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'plaza', tags};
  }

  // outro
  people.push({who: 'pvm_host', p: [0, 0, 0], act: t < 0.5 ? 'present' : 'wave', dir: 1, expr: 'happy', gaze: 'cam', lf});
  return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'plaza', tags};
};
