// Acceptance tests for ALL 9 Story Gate codes (S1-S9):
// Every code S1..S9 has 1 intentional FAIL test (must fail with that exact code) and 1 PASS test (must pass with 0 errors of that code).
import * as THREE from 'three';
import {checkStory, type FrameSnapshot} from './check_story';
import type {BeatsFile, TaggedEntity} from './beats_types';
import type {PersonP} from '../chars/rig';
import type {Size} from '../camera/takes_api';

function makeCam(pos: [number, number, number] = [0, 1.5, 6], look: [number, number, number] = [0, 1.2, 0], aspect = 9 / 16) {
  const c = new THREE.PerspectiveCamera(45, aspect, 0.05, 100);
  c.position.set(...pos);
  c.lookAt(...look);
  c.updateMatrixWorld(true);
  c.updateProjectionMatrix();
  return c;
}

function makeFrames(
  durSec: number,
  fn: (t: number, i: number) => {loc: string; shot: Size; people: PersonP[]; tags?: TaggedEntity[]; overlays?: string[]; signTexts?: string[]; cam?: THREE.PerspectiveCamera},
): FrameSnapshot[] {
  const out: FrameSnapshot[] = [];
  const step = 0.25;
  for (let i = 0; i <= Math.round(durSec / step); i++) {
    const t = +(i * step).toFixed(2);
    const d = fn(t, i);
    out.push({
      f: Math.round(t * 30),
      t,
      cam: d.cam ?? makeCam(),
      shotSize: d.shot,
      location: d.loc,
      people: d.people,
      tags: d.tags ?? [],
      overlays: d.overlays ?? ['Caption', 'StoryHUD', 'Watermark'],
      signTexts: d.signTexts ?? [],
    });
  }
  return out;
}

const BASE_WORDS: [string, number, number][] = [
  ['Chiếc', 0, 0.5], ['tàu', 0.5, 1.0], ['cập', 1.0, 1.5], ['bến', 1.5, 2.0],
  ['rồi', 2.0, 2.5], ['mọi', 2.5, 3.0], ['người', 3.0, 3.5], ['reo', 3.5, 4.0],
  ['hò', 4.0, 4.5], ['vang', 4.5, 5.0], ['trời.', 5.0, 6.0],
];
const BASE_CAPS: [number, number][] = [[0, 3], [4, 7], [8, 10]];

const GOOD_BEATS: BeatsFile = {
  format: 'short',
  approved: true,
  beats: [
    {id: 'b1', type: 'event', line: 'Chiếc tàu cập bến', start_word: 'Chiếc', end_word: 'bến', location: 'harbor', time: 'sáng', must_show: [{tag: 'ship', min_count: 1, state: 'docked'}], action: 'dock', shot: 'WS', camera: 'push', forbidden: ['banner'], muted_meaning: 'Tàu cập bến'},
    {id: 'b2', type: 'dialogue', line: 'rồi mọi người reo', start_word: 'rồi', end_word: 'reo', location: 'pier', time: 'trưa', must_show: [{tag: 'buoi', min_count: 1}], action: 'cheer', shot: 'MS', camera: 'arc', forbidden: [], muted_meaning: 'Mọi người reo'},
    {id: 'b3', type: 'reaction', line: 'hò vang trời.', start_word: 'hò', end_word: 'trời.', location: 'deck', time: 'chiều', must_show: [{tag: 'banner', min_count: 1}], action: 'raise', shot: 'MCU', camera: 'push', forbidden: [], muted_meaning: 'Treo khẩu hiệu'},
  ],
};

function makeGoodFrames(): FrameSnapshot[] {
  return makeFrames(6, (t) => {
    if (t <= 1.0) {
      return {
        loc: 'harbor', shot: 'WS',
        people: [{who: 'buoi', p: [-1 + t * 0.4, 0, 0], act: 'walk'}],
        tags: [{tag: 'ship', state: 'docked', p: [0, 1.5, 0], half: [1.5, 1.1, 0.8], visible: true}],
      };
    }
    if (t <= 2.0) {
      return {
        loc: 'harbor', shot: 'FS',
        people: [{who: 'buoi', p: [-0.4, 0, 0], act: 'present'}],
        tags: [{tag: 'ship', state: 'docked', p: [0, 1.5, 0], half: [1.5, 1.1, 0.8], visible: true}],
      };
    }
    if (t <= 3.0) {
      return {
        loc: 'pier', shot: 'MS',
        people: [
          {who: 'buoi', p: [-0.8, 0, 0], act: 'present'},
          {who: 'co_lan', p: [0.8, 0, 0], act: 'cheer'},
        ],
        tags: [],
      };
    }
    if (t <= 4.0) {
      return {
        loc: 'pier', shot: 'MCU',
        people: [
          {who: 'buoi', p: [-0.8, 0, 0], act: 'cheer'},
          {who: 'co_lan', p: [0.8, 0, 0], act: 'cheer'},
        ],
        tags: [],
      };
    }
    if (t <= 5.0) {
      return {
        loc: 'deck', shot: 'MS',
        people: [{who: 'buoi', p: [0, 0, 0], act: 'cheer'}],
        tags: [{tag: 'banner', p: [0, 2.0, 0], half: [1.2, 0.6, 0.1], visible: true}],
      };
    }
    return {
      loc: 'deck', shot: 'MCU',
      people: [{who: 'buoi', p: [0, 0, 0], act: 'proud'}],
      tags: [{tag: 'banner', p: [0, 2.0, 0], half: [1.2, 0.6, 0.1], visible: true}],
    };
  });
}

function assertCode(name: string, issues: ReturnType<typeof checkStory>, code: string, shouldFail: boolean) {
  const has = issues.some((i) => i.code === code);
  if (shouldFail && !has) throw new Error(`[FAIL] ${name}: expected ${code} to fail, got [${issues.map((i) => i.code).join(', ')}]`);
  if (!shouldFail && has) throw new Error(`[FAIL] ${name}: expected ${code} to pass, got: ${issues.find((i) => i.code === code)?.msg}`);
  console.log(`  PASS  ${name} (${code} ${shouldFail ? 'caught' : 'clean'})`);
}

console.log('Running S1-S9 acceptance suite (9 FAIL + 9 PASS)...');
const goodRes = checkStory({format: 'short', beatsFile: GOOD_BEATS, words: BASE_WORDS, caps: BASE_CAPS, frames: makeGoodFrames()});
for (const code of ['S1_MISSING', 'S2_TINY', 'S3_STATIC', 'S4_REPEAT', 'S5_SPOILER', 'S6_CAPTION', 'S7_OVERLAY', 'S8_NO_BEAT', 'S9_TWINS']) {
  assertCode(`GOOD_${code}`, goodRes, code, false);
}

// S1 FAIL: missing 'ship' in b1
assertCode('FAIL_S1_MISSING', checkStory({
  format: 'short', beatsFile: GOOD_BEATS, words: BASE_WORDS, caps: BASE_CAPS,
  frames: makeGoodFrames().map((fr) => ({...fr, tags: fr.tags.filter((t) => t.tag !== 'ship')})),
}), 'S1_MISSING', true);

// S2 FAIL: 'ship' tiny (height < 12%)
assertCode('FAIL_S2_TINY', checkStory({
  format: 'short', beatsFile: GOOD_BEATS, words: BASE_WORDS, caps: BASE_CAPS,
  frames: makeGoodFrames().map((fr) => ({
    ...fr, tags: fr.tags.map((t) => (t.tag === 'ship' ? {...t, p: [0, 1.5, -18], half: [0.1, 0.1, 0.1]} : t)),
  })),
}), 'S2_TINY', true);

// S3 FAIL: static > 2.5s
assertCode('FAIL_S3_STATIC', checkStory({
  format: 'short', beatsFile: GOOD_BEATS, words: BASE_WORDS, caps: BASE_CAPS,
  frames: makeFrames(6, () => ({
    loc: 'harbor', shot: 'WS', people: [{who: 'buoi', p: [0, 0, 0], act: 'idle'}],
    tags: [{tag: 'ship', state: 'docked', p: [0, 1.5, 0], half: [1.5, 1.1, 0.8]}],
  })),
}), 'S3_STATIC', true);

// S4 FAIL: repeat layout > 25% & < 3 locations
assertCode('FAIL_S4_REPEAT', checkStory({
  format: 'short', beatsFile: GOOD_BEATS, words: BASE_WORDS, caps: BASE_CAPS,
  frames: makeFrames(6, (t) => ({
    loc: 'harbor', shot: 'MS', people: [{who: 'buoi', p: [t * 0.2, 0, 0], act: 'walk'}],
    tags: [{tag: 'ship', state: 'docked', p: [0, 1.5, 0], half: [1.5, 1.1, 0.8]}],
  })),
}), 'S4_REPEAT', true);

// S5 FAIL: 'banner' visible during b1 (forbidden)
assertCode('FAIL_S5_SPOILER', checkStory({
  format: 'short', beatsFile: GOOD_BEATS, words: BASE_WORDS, caps: BASE_CAPS,
  frames: makeGoodFrames().map((fr) => (fr.t <= 2 ? {...fr, tags: [...fr.tags, {tag: 'banner', p: [0, 2, 0], half: [1, 0.5, 0.1]}]} : fr)),
}), 'S5_SPOILER', true);

// S6 FAIL: split "30" | "ngày"
assertCode('FAIL_S6_CAPTION', checkStory({
  format: 'short', beatsFile: GOOD_BEATS,
  words: [['Suốt', 0, 0.5], ['30', 0.5, 1.0], ['ngày', 1.0, 2.0], ...BASE_WORDS.slice(3)],
  caps: [[0, 1], [2, 5], [6, 10]],
  frames: makeGoodFrames(),
}), 'S6_CAPTION', true);

// S7 FAIL: unauthorized overlay badge + meta narration on 3D sign
assertCode('FAIL_S7_OVERLAY', checkStory({
  format: 'short', beatsFile: GOOD_BEATS, words: BASE_WORDS, caps: BASE_CAPS,
  frames: makeGoodFrames().map((fr) => ({...fr, overlays: ['Caption', 'TopLeftBadge'], signTexts: ['GIỜ THỨ 12 - 24 · ĐÊM KHÔNG ĐÈN']})),
}), 'S7_OVERLAY', true);

// S8 FAIL: missing beats.json
assertCode('FAIL_S8_NO_BEAT', checkStory({
  format: 'short', beatsFile: null, words: BASE_WORDS, caps: BASE_CAPS, frames: makeGoodFrames(),
}), 'S8_NO_BEAT', true);

// S9 FAIL: two visually twin characters ('magee' & 'buoi' both have part hair, fedora, suit, glasses, mustache, same scale/wide!)
assertCode('FAIL_S9_TWINS', checkStory({
  format: 'short', beatsFile: GOOD_BEATS, words: BASE_WORDS, caps: BASE_CAPS,
  frames: makeGoodFrames().map((fr) => (fr.t > 2 && fr.t <= 4 ? {...fr, people: [{who: 'buoi', p: [-0.8, 0, 0]}, {who: 'magee', p: [0.8, 0, 0]}]} : fr)),
}), 'S9_TWINS', true);

console.log('\nALL 18 S1-S9 ACCEPTANCE TESTS PASSED (9 FAIL caught + 9 PASS clean)!');
