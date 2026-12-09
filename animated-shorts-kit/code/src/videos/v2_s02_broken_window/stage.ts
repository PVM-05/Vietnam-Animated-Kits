// Stage for v2_s02_broken_window — Philip Zimbardo 1969 Broken Windows Experiment & VN Alley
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

  // b01_hook: Professor steps up holding 3D sledgehammer, smashes window at exact 4.47s (f=134), crowd snaps shocked!
  if (name === 'b01_hook') {
    const afterImpact = f >= 134;
    const crowd = buildCrowdPeople(
      {count: 8, seed: 19, behavior: 'gather', origin: [0.2, 0, -2.3], spread: [4.2, 1.0], tag: 'crowd'},
      tSec,
    );
    const profX = -0.82 + Math.min(1, t * 1.9) * 0.55;
    people.push({
      who: 'sep',
      p: [profX, 0, 0.72],
      act: !afterImpact ? (t < 0.4 ? 'walk' : 'flex') : 'push',
      dir: 1,
      expr: !afterImpact ? 'angry' : 'surprised',
      lf,
    });
    people.push(...crowd.people.map((cp) => ({...cp, expr: f >= 138 ? 'surprised' : cp.expr})));
    tags.push(
      {tag: 'professor', state: 'smashing', p: [profX, 0.9, 0.72], half: [0.5, 0.9, 0.5], visible: true},
      {tag: 'car', state: 'broken_window', p: [0.45, 0.75, -0.35], half: [1.3, 0.75, 0.75], visible: true},
      ...crowd.tags,
    );
    if (f >= 130 && f <= 150) extra.push('speedlines');
    return {people, carts: [], cars: [], meters: [], things: {smashT: t}, extra, location: 'palo_alto_street', tags};
  }

  // b02_experiment: 1969 setup on clean avenue (professor clearly in front of car)
  if (name === 'b02_experiment') {
    const px = -1.25 + t * 0.6;
    people.push({
      who: 'sep',
      p: [px, 0, 0.95],
      act: t < 0.5 ? 'present' : 'point',
      dir: 1,
      expr: 'neutral',
      lf,
    });
    people.push({who: 'hung', p: [2.2 - t * 1.1, 0, -2.0], act: 'walk', dir: -1, expr: 'neutral', lf});
    tags.push(
      {tag: 'professor', state: 'presenting', p: [px, 0.9, 0.95], half: [0.5, 0.9, 0.5], visible: true},
      {tag: 'car', state: 'pristine', p: [0.45, 0.75, -0.35], half: [1.3, 0.75, 0.75], visible: true},
      {tag: 'street_row', state: 'clean', p: [0, 2.5, -5.8], half: [8.0, 2.5, 1.5], visible: true},
    );
    return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'palo_alto_avenue', tags};
  }

  // b03_newspaper: 1969 Newspaper3D headline "7 NGAY NGUYEN VEN"
  if (name === 'b03_newspaper') {
    const px = -1.85 + t * 0.55;
    people.push({
      who: 'sep',
      p: [px, 0, -0.4],
      act: t < 0.4 ? 'walk' : t < 0.75 ? 'think' : 'point',
      dir: 1,
      expr: t < 0.5 ? 'neutral' : 'surprised',
      lf,
    });
    tags.push(
      {tag: 'newspaper', state: 'circled', p: [0.2, 1.3, 0.1], half: [1.1, 1.1, 0.5], visible: true},
      {tag: 'professor', state: 'reading', p: [px, 0.9, -0.4], half: [0.5, 0.9, 0.5], visible: true},
    );
    return {people, carts: [], cars: [], meters: [], things: {newsT: t}, extra, location: 'archive_desk', tags};
  }

  // b04_smash_turn: The twist — Zimbardo swings 3D sledgehammer into car window at exact 22.83s (f=685)
  if (name === 'b04_smash_turn') {
    const afterImpact = f >= 685;
    const px = -0.58 + Math.min(1, t * 2.1) * 0.32;
    people.push({
      who: 'sep',
      p: [px, 0, 0.72],
      act: !afterImpact ? 'flex' : 'push',
      dir: 1,
      expr: !afterImpact ? 'angry' : 'surprised',
      lf,
    });
    tags.push(
      {tag: 'professor', state: 'hammering', p: [px, 0.9, 0.72], half: [0.5, 0.9, 0.5], visible: true},
      {tag: 'car', state: 'smashed', p: [0.45, 0.75, -0.35], half: [1.3, 0.75, 0.75], visible: true},
    );
    if (f >= 681 && f <= 704) extra.push('speedlines');
    return {people, carts: [], cars: [], meters: [], things: {smashT: t}, extra, location: 'palo_alto_street', tags};
  }

  // b05_crowd_loot: Active mob bashing car, removing tires & carrying loot off!
  if (name === 'b05_crowd_loot') {
    const crowd = buildCrowdPeople(
      {count: 10, seed: 69, behavior: 'gather', origin: [0.1, 0, -1.95], spread: [3.8, 0.8], tag: 'crowd'},
      tSec,
    );
    const hx = -0.95 + Math.sin(t * Math.PI * 3) * 0.25;
    const lx = 1.45 - t * 0.65 + (t > 0.45 ? (t - 0.45) * 2.8 : 0);
    people.push({who: 'hung', p: [hx, 0, 0.85], act: t < 0.5 ? 'work' : 'push', dir: 1, expr: 'angry', lf});
    people.push({who: 'lan_anh', p: [lx, 0, 0.92], act: t < 0.45 ? 'pull' : 'carry', dir: t < 0.45 ? -1 : 1, expr: 'angry', lf});
    people.push(...crowd.people.map((cp, ci) => ({...cp, act: (ci % 2 === 0 ? 'work' : 'push') as PersonP['act'], expr: 'angry' as PersonP['expr']})));
    tags.push(
      {tag: 'car', state: 'wrecked', p: [0.45, 0.85, -0.35], half: [1.3, 0.85, 0.75], visible: true},
      {tag: 'crowd_stat', state: 'rising', p: [0, 2.55, -1.6], half: [1.8, 0.9, 0.8], visible: true},
      ...crowd.tags,
    );
    return {people, carts: [], cars: [], meters: [], things: {statT: t}, extra, location: 'palo_alto_chaos', tags};
  }

  // b06_domino: DominoChain3D toppling sequentially beside pvm_host
  if (name === 'b06_domino') {
    const px = -1.85 + t * 0.58;
    people.push({
      who: 'pvm_host',
      p: [px, 0, 0.3],
      act: t < 0.35 ? 'walk' : t < 0.7 ? 'point' : 'eureka',
      dir: 1,
      expr: t < 0.5 ? 'neutral' : 'happy',
      lf,
    });
    tags.push(
      {tag: 'domino_chain', state: 'falling', p: [0.35, 1.0, 0.1], half: [2.2, 0.8, 0.6], visible: true},
      {tag: 'pvm_host', state: 'explaining', p: [px, 0.9, 0.3], half: [0.5, 0.9, 0.5], visible: true},
    );
    return {people, carts: [], cars: [], meters: [], things: {dominoT: t}, extra, location: 'psychology_studio', tags};
  }

  // b07_vn_alley: Vietnamese neighborhood alley (NGO 42) — 1 trash bag turns into a pile
  if (name === 'b07_vn_alley') {
    const crowd = buildCrowdPeople(
      {count: 6, seed: 42, behavior: 'gather', origin: [0.1, 0, -2.0], spread: [3.8, 0.9], tag: 'crowd'},
      tSec,
    );
    const cx = -1.75 + t * 1.05;
    const bx = 1.8 - t * 0.95;
    people.push({who: 'co_lan', p: [cx, 0, 0.6], act: t < 0.33 ? 'walk' : t < 0.66 ? 'point' : 'shrug', dir: 1, expr: 'angry', lf});
    people.push({who: 'bac_tu', p: [bx, 0, 0.75], act: t < 0.33 ? 'walk' : t < 0.66 ? 'shrug' : 'point', dir: -1, expr: 'surprised', lf});
    people.push(...crowd.people);
    tags.push(
      {tag: 'vn_alley', state: 'littered', p: [0, 1.8, -4.6], half: [2.0, 1.8, 1.2], visible: true},
      {tag: 'trash_pile', state: 'growing', p: [0.0, 0.55, -0.1], half: [1.1, 0.55, 0.8], visible: true},
      ...crowd.tags,
    );
    return {people, carts: [], cars: [], meters: [], things: {trashT: t}, extra, location: 'vn_alley_dirty', tags};
  }

  // b08_outro: Clean NGO 42 + pvm_host signature closing line
  people.push({
    who: 'pvm_host',
    p: [0, 0, 0.6],
    act: t < 0.5 ? 'present' : 'wave',
    dir: 1,
    expr: 'happy',
    gaze: 'cam',
    lf,
  });
  tags.push(
    {tag: 'pvm_host', state: 'closing', p: [0, 0.9, 0.6], half: [0.5, 0.9, 0.5], visible: true},
    {tag: 'vn_alley', state: 'clean', p: [0, 1.8, -4.6], half: [2.0, 1.8, 1.2], visible: true},
  );
  return {people, carts: [], cars: [], meters: [], things: {}, extra, location: 'vn_alley_clean', tags};
};
