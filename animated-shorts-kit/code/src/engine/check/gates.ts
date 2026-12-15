// ENGINE GATES: release requires zero hard failures (or approved, documented waivers).
//   npx tsx --tsconfig src/videos/<id>/tsconfig.json src/engine/check/gates.ts        (render.command runs it first)
// Gates
//   LOGIC     people through people / cars / buildings / meters / tables (check_logic: PP PCAR CC PS PM PT)
//   FLOOR     a standing person, cart or car not on the floor (sunk or floating); a carried basket below the floor
//   CAMIN     camera inside set geometry, a car or a cart, or under the floor (check_framing)
//   CAMFACE   camera closer than 0.5 m to any character's head that is in view (camera inside / grazing a face)
//   CROP      the subject's face cut by the frame (unless the setup is marked ecu)
//   OCCL      the subject hidden behind set geometry / a car / a person for >= 5 frames
//   FGBLOCK   a non-subject in the foreground covering the subject
// Soft warnings include framing advice, S2 subject scale, and S4 composition variety.
import * as fs from 'fs';
import * as path from 'path';
import * as THREE from 'three';
import {TOTAL, alignDissolveCues, shotStartTimes} from '../core/clock';
import {stage, velocities} from '../core/staging';
import {camAt, applyRenderedCamera, oldF, charPts, setupAt, ASPECT, CUTS, WHIPS} from '../camera/camera';
import {check} from './check_framing';
import {logic} from './check_logic';
import {checkStory, isValidWaiver, resolveFrameLocation, type FrameSnapshot} from './check_story';
import {checkStoryAssets, scanSignTexts} from './check_assets';
import type {BeatsFile} from './beats_types';
import {WORDS, CAPS} from '@story/timeline';
import * as storySet from '@story/set';
import * as storyLook from '@story/look';
import {hardCutTimes, transitionTimingIssues, type TransitionCue} from '../fx/transition_timing';
import {GATE_WAIVERS} from '@story/solids';

const HARD = [
  'LOGIC', 'FLOOR', 'CAMIN', 'CAMFACE', 'CROP', 'OCCL', 'FGBLOCK', 'ASSET', 'TRANSITION', 'HARD_CUTS',
  'S1_MISSING', 'S3_STATIC', 'S5_SPOILER', 'S6_CAPTION', 'S7_OVERLAY', 'S8_NO_BEAT', 'S9_TWINS',
];
type G = {kind: string; key: string; f: number; msg: string};
const out: G[] = [];
const cues = alignDissolveCues((storySet as {TRANSITIONS?: readonly TransitionCue[]}).TRANSITIONS ?? []);
const joins = [...shotStartTimes(), ...CUTS].filter(t => t > 0 && t < TOTAL / 30);
for (const issue of transitionTimingIssues(cues, TOTAL / 30, joins)) {
  out.push({kind: 'TRANSITION', key: 'timing', f: Math.round(issue.t * 30), msg: issue.message});
}

// ---- LOGIC ----
for (const i of logic()) out.push({kind: 'LOGIC', key: i.shot, f: i.f, msg: i.msg});

// ---- FLOOR + CAMFACE (every real frame) ----
const cam = new THREE.PerspectiveCamera(40, ASPECT, 0.05, 80);
for (let fr = 0; fr < TOTAL; fr++) {
  const rt = fr / 30, f = oldF(rt), st = stage(f), vel = velocities(f, st), c = camAt(rt); applyRenderedCamera(cam, c, f);
  st.people.forEach((p, i) => {
    if (!p.inCar && !p.sit && Math.abs(p.p[1]) > 0.02) out.push({kind: 'FLOOR', key: c.key, f: fr, msg: `${p.who} ${p.p[1] > 0 ? 'floating' : 'sunk'} y=${p.p[1].toFixed(2)}`});
    if (p.bg && Math.abs(p.p[0] - c.p.x) > 32) return;
    const q = charPts(p, f, c.p, vel[i]);
    if (q.basket && q.basket.y < -0.04) out.push({kind: 'FLOOR', key: c.key, f: fr, msg: `${p.who} basket sinks into the floor (bottom y=${q.basket.y.toFixed(2)})`});   // q.basket = basket bottom; <= 4 cm graze is invisible
    const d = q.head.distanceTo(c.p), n = q.head.clone().project(cam);
    if (d < 0.5 && n.z < 1 && Math.abs(n.x) < 1.3 && Math.abs(n.y) < 1.3) out.push({kind: 'CAMFACE', key: c.key, f: fr, msg: `camera ${d.toFixed(2)} m from ${p.who}'s head`});
  });
  st.carts.forEach((k, j) => { if (Math.abs(k.p[1]) > 0.02) out.push({kind: 'FLOOR', key: c.key, f: fr, msg: `cart ${j} y=${k.p[1].toFixed(2)}`}); });
  st.cars.forEach((k, j) => { if (Math.abs(k.p[1]) > 0.02) out.push({kind: 'FLOOR', key: c.key, f: fr, msg: `car ${j} y=${k.p[1].toFixed(2)}`}); });
}

// ---- framing (every 2nd real frame) ----
for (const i of check(2, 0, TOTAL)) out.push({kind: i.kind, key: i.key, f: i.f, msg: i.msg});

// ---- STORY GATES S1-S9 (ENABLED BY DEFAULT; only PVM_STRICT_STORY=0 disables for legacy published videos) ----
let storyDir = '';
try { storyDir = path.dirname(require.resolve('@story/timeline')); } catch {
  const tsconfigArg = process.argv.find((a) => a.endsWith('tsconfig.json')) ?? '';
  storyDir = tsconfigArg ? path.dirname(path.resolve(tsconfigArg)) : '';
}
const beatsPath = storyDir ? path.join(storyDir, 'beats.json') : '';
// ---- HARD ASSET GATE (always checks referenced .glb files exist in public/models/) ----
for (const ai of checkStoryAssets(storyDir)) {
  out.push({kind: 'ASSET', key: ai.model, f: 0, msg: ai.msg});
}
const hasBeats = !!beatsPath && fs.existsSync(beatsPath);
const storyEnabled = process.env.PVM_STRICT_STORY !== '0';
const edit = storyLook as {PVM_RICKS_LOOK?: boolean; PVM_EDIT_PACE?: 'oct' | 'climax'};
const beatsFile: BeatsFile | null = hasBeats && (storyEnabled || edit.PVM_RICKS_LOOK)
  ? JSON.parse(fs.readFileSync(beatsPath, 'utf-8')) : null;
const format = beatsFile?.format ?? (process.env.PVM_FORMAT === 'long' ? 'long' : 'short');
if (format === 'short' && edit.PVM_RICKS_LOOK) {
  const cuts = hardCutTimes(joins, cues, WHIPS.map(whip => whip.t));
  const limit = edit.PVM_EDIT_PACE === 'climax' ? 7 : 2;
  if (cuts.length > limit) {
    out.push({kind: 'HARD_CUTS', key: 'pace', f: Math.round(cuts[limit] * 30), msg: `${cuts.length} hard cut, vượt mức ${limit}. Xem lại các điểm nối hoặc dùng hòa mờ.`});
  }
}
if (!storyEnabled) {
  console.warn('================================================================================');
  console.warn('WARNING: PVM_STRICT_STORY=0 — STORY GATES (S1-S9) ARE DISABLED (LEGACY ONLY)!');
  console.warn('         NEVER use PVM_STRICT_STORY=0 for new videos.');
  console.warn('================================================================================');
} else {
  const autoSigns = scanSignTexts(storyDir);
  const snaps: FrameSnapshot[] = [];
  for (let fr = 0; fr < TOTAL; fr += 3) {
    const rt = fr / 30, f = oldF(rt), st: any = stage(f), c = camAt(rt);
    const sCam = new THREE.PerspectiveCamera(c.fov, ASPECT, 0.05, 80);
    applyRenderedCamera(sCam, c, f);
    const su = setupAt(rt);
    snaps.push({
      f: fr,
      t: rt,
      cam: sCam,
      shotSize: su.s.size,
      location: resolveFrameLocation(st.location),
      people: st.people,
      tags: st.tags ?? [],
      overlays: st.overlays ?? ['Caption', 'StoryHUD', 'Watermark'],
      signTexts: [...(st.signTexts ?? []), ...autoSigns],
    });
  }
  for (const si of checkStory({format, beatsFile, words: WORDS, caps: CAPS, frames: snaps})) {
    out.push({
      kind: si.code,
      key: si.beatId,
      f: Math.round(si.timeSec * 30),
      msg: `[${si.timeSec}s] ${si.msg} | Gợi ý: ${si.fixHint}`,
    });
  }
}

// ---- report ----
const waived = (g: G) => GATE_WAIVERS.some((w) => w.key === g.key && w.kind === g.kind && isValidWaiver(w));
const groups = new Map<string, G[]>();
for (const g of out) { const k = `${g.kind} ${g.key}`; if (!groups.has(k)) groups.set(k, []); groups.get(k)!.push(g); }
let hard = 0, soft = 0, wv = 0;
const lines: string[] = [];
for (const [k, l] of groups) {
  const g = l[0], isHard = HARD.includes(g.kind), w = isHard && waived(g);
  if (isHard && !w) hard += l.length; else if (w) wv += l.length; else soft += l.length;
  lines.push(`${isHard ? (w ? 'WAIVED' : 'FAIL  ') : 'warn  '} ${k.padEnd(22)} x${String(l.length).padStart(3)}  f${l[0].f}-${l[l.length - 1].f}  ${g.msg}`);
}
lines.sort();
console.log(lines.join('\n'));
console.log(`\nGATES: ${hard === 0 ? 'PASS' : 'FAIL'}  hard=${hard}  waived=${wv}  warnings=${soft}`);
process.exit(hard === 0 ? 0 : 1);
