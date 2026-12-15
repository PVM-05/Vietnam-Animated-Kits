// Acceptance tests for ALL 9 Story Gate codes (S1-S9):
// Every code S1..S9 has 1 intentional FAIL test (must fail with that exact code) and 1 PASS test (must pass with 0 errors of that code).
import * as THREE from 'three';
import {checkStory, type FrameSnapshot} from './check_story';
import type {BeatsFile, TaggedEntity} from './beats_types';
import type {PersonP} from '../chars/rig';
import type {Size} from '../camera/takes_api';
import {hardCutTimes, transitionDuration, transitionTimingIssues} from '../fx/transition_timing';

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
const goodFrames = makeGoodFrames();
goodFrames[0].overlays = ['Caption', 'Dashcam', 'MapOverlay', 'TunnelVision'];
const goodRes = checkStory({format: 'short', beatsFile: GOOD_BEATS, words: BASE_WORDS, caps: BASE_CAPS, frames: goodFrames});
for (const code of ['S1_MISSING', 'S2_TINY', 'S3_STATIC', 'S4_REPEAT', 'S5_SPOILER', 'S6_CAPTION', 'S7_OVERLAY', 'S8_NO_BEAT', 'S9_TWINS']) {
  assertCode(`GOOD_${code}`, goodRes, code, false);
}

// S1 FAIL: missing 'ship' in b1
assertCode('FAIL_S1_MISSING', checkStory({
  format: 'short', beatsFile: GOOD_BEATS, words: BASE_WORDS, caps: BASE_CAPS,
  frames: makeGoodFrames().map((fr) => ({...fr, tags: fr.tags.filter((t) => t.tag !== 'ship')})),
}), 'S1_MISSING', true);

// S2 FAIL: the ship stays below the minimum projected height.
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

// S4 FAIL: one layout dominates the video.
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

console.log('\nALL 18 BASE S1-S9 ACCEPTANCE TESTS PASSED (9 FAIL caught + 9 PASS clean)!');

// =========================================================================
// P0.2 LOOPHOLE TESTS (must FAIL on old code, PASS on fixed code)
// =========================================================================
import * as cs from './check_story';
import {checkStoryAssets} from './check_assets';
import * as path from 'path';
console.log('\nRunning P0.2 loophole suite (8 checks)...');
let p02Failed = 0;
function checkP02(name: string, fn: () => void) {
  try {
    fn();
  } catch (e: any) {
    p02Failed++;
    console.log(`  FAIL  ${name}: ${e.message}`);
  }
}

// 1. approved: false -> must report S8_NO_BEAT
checkP02('P02_1_UNAPPROVED', () => {
  assertCode('P02_1_UNAPPROVED', checkStory({
    format: 'short', beatsFile: {...GOOD_BEATS, approved: false}, words: BASE_WORDS, caps: BASE_CAPS, frames: makeGoodFrames(),
  }), 'S8_NO_BEAT', true);
});

// 2. must_show: [] -> must report S8_NO_BEAT
checkP02('P02_2_EMPTY_MUST_SHOW', () => {
  const bEmpty: BeatsFile = {...GOOD_BEATS, beats: GOOD_BEATS.beats.map((b, i) => (i === 0 ? {...b, must_show: []} : b))};
  assertCode('P02_2_EMPTY_MUST_SHOW', checkStory({
    format: 'short', beatsFile: bEmpty, words: BASE_WORDS, caps: BASE_CAPS, frames: makeGoodFrames(),
  }), 'S8_NO_BEAT', true);
});

// 3. Box off to the side straddling camera plane (not in view, back corners behind camera wrap NDC) -> must NOT count as visible (S1_MISSING)
checkP02('P02_3_BEHIND_CAMERA', () => {
  assertCode('P02_3_BEHIND_CAMERA', checkStory({
    format: 'short', beatsFile: GOOD_BEATS, words: BASE_WORDS, caps: BASE_CAPS,
    frames: makeGoodFrames().map((fr) => ({
      ...fr,
      tags: fr.tags.map((t) => (t.tag === 'ship' ? {...t, p: [6.0, 1.5, 5.8], half: [1.0, 1.0, 1.0]} : t)),
    })),
  }), 'S1_MISSING', true);
});

// 4. S9 TWINS appearing ONLY on a later frame of the beat (not frame 0) -> must catch S9_TWINS
checkP02('P02_4_S9_LATER_FRAME', () => {
  assertCode('P02_4_S9_LATER_FRAME', checkStory({
    format: 'short', beatsFile: GOOD_BEATS, words: BASE_WORDS, caps: BASE_CAPS,
    frames: makeGoodFrames().map((fr) => (fr.t >= 3.25 && fr.t <= 3.75 ? {...fr, people: [{who: 'buoi', p: [-0.8, 0, 0]}, {who: 'magee', p: [0.8, 0, 0]}]} : fr)),
  }), 'S9_TWINS', true);
});

// 5. S3 STATIC with 2 cm jitter crossing the 0.25m grid boundary (x = 0.12 <-> 0.14) -> must STILL catch S3_STATIC
checkP02('P02_5_S3_JITTER_2CM', () => {
  assertCode('P02_5_S3_JITTER_2CM', checkStory({
    format: 'short', beatsFile: GOOD_BEATS, words: BASE_WORDS, caps: BASE_CAPS,
    frames: makeFrames(6, (_t, i) => ({
      loc: 'harbor', shot: 'WS',
      people: [{who: 'buoi', p: [i % 2 === 0 ? 0.12 : 0.14, 0, 0], act: 'idle'}],
      tags: [{tag: 'ship', state: 'docked', p: [0, 1.5, 0], half: [1.5, 1.1, 0.8]}],
    })),
  }), 'S3_STATIC', true);
});

// 6. end_word not matched on a 1-word/last beat -> must report S8_NO_BEAT directly
checkP02('P02_6_BAD_END_WORD', () => {
  const bBadEnd: BeatsFile = {
    format: 'short', approved: true,
    beats: [{...GOOD_BEATS.beats[0], start_word: 'Chiếc', end_word: 'KHONG_TON_TAI'}],
  };
  assertCode('P02_6_BAD_END_WORD', checkStory({
    format: 'short', beatsFile: bBadEnd, words: [['Chiếc', 0, 1.0]], caps: [[0, 0]], frames: makeGoodFrames().slice(0, 5),
  }), 'S8_NO_BEAT', true);
});

// 7. Missing location must default to 'unknown' (not camera key)
checkP02('P02_7_MISSING_LOCATION', () => {
  const fn = (cs as any).resolveFrameLocation;
  if (typeof fn !== 'function') throw new Error('resolveFrameLocation helper not exported');
  const res = fn(undefined);
  if (res !== 'unknown') throw new Error(`expected 'unknown', got '${res}'`);
  console.log('  PASS  P02_7_MISSING_LOCATION (defaults to unknown)');
});

// 8. Waiver with empty/whitespace why must be rejected
checkP02('P02_8_EMPTY_WAIVER', () => {
  const fn = (cs as any).isValidWaiver;
  if (typeof fn !== 'function') throw new Error('isValidWaiver helper not exported');
  if (fn({key: 'b1', kind: 'S1_MISSING', why: ''})) throw new Error('empty why was accepted');
  if (fn({key: 'b1', kind: 'S1_MISSING', why: '   '})) throw new Error('whitespace why was accepted');
  if (!fn({key: 'b1', kind: 'S1_MISSING', why: 'Chủ kênh duyệt ngoại lệ cảnh đêm vắng'})) throw new Error('valid why was rejected');
  console.log('  PASS  P02_8_EMPTY_WAIVER (rejects empty/whitespace why)');
});

// 9. P0.4 ASSET gate: missing .glb caught vs present .glb clean
checkP02('P04_ASSET_GATE', () => {
  const os = require('os');
  const fs = require('fs');
  const tmpStory = fs.mkdtempSync(path.join(os.tmpdir(), 'pvm-p04-'));
  try {
    const modelsDir = path.resolve(process.cwd(), 'public/models');
    const firstGlb = fs.existsSync(modelsDir) ? fs.readdirSync(modelsDir).find((f: string) => f.endsWith('.glb')) : null;
    if (!firstGlb) {
      console.log('  PASS  P04_ASSET_GATE (skipped: no local .glb in public/models)');
      return;
    }
    fs.writeFileSync(path.join(tmpStory, 'set.tsx'), `const m = '${firstGlb}';\n`);
    const fakeEmptyModels = path.resolve(process.cwd(), 'src/videos/_template_short');
    const miss = checkStoryAssets(tmpStory, fakeEmptyModels);
    if (miss.length === 0) throw new Error('expected missing .glb issues against empty models dir');
    const ok = checkStoryAssets(tmpStory, modelsDir);
    if (ok.length !== 0) throw new Error(`expected 0 missing models on local machine, got ${ok.map((x) => x.model).join(', ')}`);
    console.log(`  PASS  P04_ASSET_GATE (caught ${miss.length} missing in empty dir, 0 missing in local public/models)`);
  } finally {
    fs.rmSync(tmpStory, {recursive: true, force: true});
  }
});

checkP02('TRANSITION_TIMING', () => {
  const standard = {kind: 'dissolve', t: 1, preset: 'standard'} as const;
  if (transitionDuration(standard) !== 6 / 30 || transitionTimingIssues([standard], 4, [0, 1, 2]).length !== 0) {
    throw new Error('Điểm nối hợp lệ hoặc thời lượng mặc định không đúng.');
  }
  if (transitionTimingIssues([standard, {kind: 'wipe', t: 1.1}], 4, [0, 1]).length !== 1
    || transitionTimingIssues([{...standard, t: 2.5}], 4, [0, 1]).length !== 1
    || transitionTimingIssues([{...standard, t: 3.9}], 4, [0, 3.9]).length !== 1) {
    throw new Error('Thiếu cảnh báo chồng thời gian, lệch điểm nối hoặc vượt thời lượng.');
  }
  const cuts = hardCutTimes([0, 1, 2, 2, 3, 4], [standard, {kind: 'wipe', t: 3.9, dur: 0.2}], [3]);
  if (cuts.length !== 1 || cuts[0] !== 2) throw new Error('Đếm sai điểm cắt, điểm nối trùng hoặc chuyển cảnh.');
  console.log('  PASS  TRANSITION_TIMING');
});

if (p02Failed > 0) {
  console.error(`\nP0.2/P0.4 SUITE FAILED: ${p02Failed} tests failed!`);
  process.exit(1);
}
console.log('\nALL 28 TESTS PASSED!');
