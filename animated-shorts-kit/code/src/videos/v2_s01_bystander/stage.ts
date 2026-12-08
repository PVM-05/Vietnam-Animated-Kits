// Stage for v2_s01_bystander (Short 9:16: Hiệu ứng Người ngoài cuộc — 6 beats, 5 locations)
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

  if (name === 's01_hook') {
    const passers = buildCrowdPeople({
      count: 10,
      seed: 23,
      behavior: 'queue',
      origin: [0, 0, -2.1],
      spread: [9.5, 1.2],
      dir: 1,
      speed: 0.75,
      tag: 'crowd',
    }, tSec);
    people.push({who: 'hung', p: [-0.2 + t * 0.4, 0, 1.35], act: t < 0.5 ? 'despair' : 'wave', dir: 1, expr: 'worried', lf});
    people.push(...passers.people);
    tags.push(...passers.tags);
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'street_crowd', tags};
  }

  if (name === 's02_lab') {
    people.push({who: 'hung', p: [-0.95 + t * 0.28, 0, 0.35], act: t < 0.5 ? 'lookSide' : 'shrug', dir: 1, expr: 'surprised', lf});
    people.push({who: 'bac_tu', p: [0.15, 0, 0.25], act: 'idle', dir: -1, expr: 'neutral', lf});
    people.push({who: 'lan_anh', p: [0.95, 0, 0.35], act: 'think', dir: -1, expr: 'neutral', lf});
    tags.push({tag: 'smoke_vent', state: 'smoking', p: [-0.9, 1.85, -1.9], half: [0.85, 0.75, 0.45], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'lab_1968', tags};
  }

  if (name === 's03_chart') {
    // Active pacing > 0.25m every 2.5s cleanly inside left edge of 9:16 frame
    const walkX = -1.05 + Math.sin(t * Math.PI * 2) * 0.35 + t * 0.55;
    const act = t < 0.25 ? 'point' : t < 0.5 ? 'walk' : t < 0.75 ? 'shrug' : 'present';
    people.push({who: 'pvm_host', p: [walkX, 0, 0.55], act, dir: 1, expr: 'surprised', lf});
    tags.push({tag: 'chart_75_10', state: 'dropping', p: [0.25, 1.25, 0], half: [1.35, 1.1, 0.45], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'chart_studio', tags};
  }

  if (name === 's04_brain') {
    const walkX = -1.35 + Math.sin(t * Math.PI * 1.8) * 0.42 + t * 0.55;
    const act = t < 0.33 ? 'present' : t < 0.66 ? 'walk' : 'think';
    people.push({who: 'pvm_host', p: [walkX, 0, 0.5], act, dir: 1, expr: 'neutral', lf});
    tags.push({tag: 'psych_diagram', state: 'active', p: [0.25, 1.55, 0], half: [1.45, 0.95, 0.25], visible: true});
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'psych_board', tags};
  }

  if (name === 's05_street_tip') {
    const crowd = buildCrowdPeople({
      count: 10,
      seed: 47,
      behavior: 'gather',
      origin: [0.6, 0, -1.75],
      spread: [7.6, 1.4],
      tag: 'crowd',
    }, tSec);
    people.push({who: 'pvm_host', p: [-0.8 + t * 0.45, 0, 1.25], act: 'wave', dir: 1, expr: 'worried', gaze: 'cam', lf});
    people.push(...crowd.people);
    tags.push(...crowd.tags);
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'street_tip', tags};
  }

  // s06_outro: active gesture + stepping > 0.25m every 2.5s
  const bgCrowd = buildCrowdPeople({
    count: 8,
    seed: 55,
    behavior: 'gather',
    origin: [0, 0, -1.55],
    spread: [7.2, 1.4],
    tag: 'crowd',
  }, tSec);
  const hostAct = t < 0.25 ? 'point' : t < 0.5 ? 'walk' : t < 0.75 ? 'talk' : 'present';
  const hungAct = t < 0.35 ? 'wave' : t < 0.7 ? 'walk' : 'talk';
  people.push({who: 'pvm_host', p: [-0.72 + t * 0.52, 0, 0.95], act: hostAct, dir: 1, expr: 'happy', gaze: 'cam', lf});
  people.push({who: 'hung', p: [0.85 - t * 0.38, 0, 0.95], act: hungAct, dir: -1, expr: 'surprised', lf});
  people.push(...bgCrowd.people);
  tags.push(...bgCrowd.tags);
  return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'street_tip', tags};
};
