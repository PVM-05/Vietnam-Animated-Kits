// Camera takes for 02_piggly_wiggly: continuous moves, push-ins on key words, smooth reveals (03_CAMERA_GRAMMAR.md).
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {T} from '../../engine/core/clock';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  turnstile: [[0.45, 0.55, 2.55], [0.65, 0.55, 0.65]],
  counter: [[-2.4, 0.7, 1.6], [0.85, 0.6, 0.45]],
};

export const TAKES: Take[] = [
  {
    name: 'hook',
    why: 'open on Clarence & shopper inside the aisle, push in on him for "maze"',
    keys: [
      K(R.hook, ['goldman', 'woman'], 'FS', 8, 6, 44, {push: 1.08, settle: [0.08, 0.45]}),
      K(T('hook', 'forced'), 'goldman', 'MCU', 12, 4, 40, {move: 'arc', lead: 0.25, dur: 0.85, push: 1.1}),
    ],
  },
  {
    name: 'before',
    why: 'old-style counter inside store: waiting shopper MCU inside store, then arc to clerk behind counter',
    keys: [
      K(R.before, 'shopper', 'MCU', 8, 8, 42, {push: 1.07}),
      K(T('before', 'clerk'), 'youngman', 'MCU', 38, 16, 42, {move: 'arc', lead: 0.25, dur: 0.85, push: 1.08}),
    ],
  },
  {
    name: 'ripout',
    why: 'Clarence introduces turnstile and wooden basket inside store (clear of turnstile)',
    keys: [
      K(R.ripout, ['goldman', 'woman'], 'MS', 6, 6, 46, {push: 1.07}),
      K(T('ripout', 'basket'), 'woman', 'MCU', -8, 5, 42, {move: 'arc', lead: 0.2, dur: 0.8, push: 1.08}),
    ],
  },
  {
    name: 'laugh',
    why: 'rival grocers laughing on the downtown sidewalk',
    keys: [
      K(R.laugh, ['banker', 'shopper2'], 'FS', 14, 6, 45, {push: 1.05, settle: [0.05, 0.35]}),
      K(T('laugh', 'nobody'), 'shopper2', 'MCU', -14, 4, 40, {move: 'arc', lead: 0.2, dur: 0.65, push: 1.08}),
    ],
  },
  {
    name: 'frozen',
    why: 'opening day hesitation inside entrance, push into nervous Clarence (no door leaf)',
    keys: [
      K(R.frozen, ['woman', 'grandma'], 'MS', 2, 6, 46, {push: 1.06}),
      K(T('frozen', 'aisles'), 'goldman', 'MCU', -6, 4, 42, {move: 'arc', lead: 0.25, dur: 0.85, push: 1.08}),
    ],
  },
  {
    name: 'woman',
    why: 'woman walks toward camera grabbing jam and biscuits, then arc to cheering Clarence',
    keys: [
      K(R.woman, 'woman', 'FS', 6, 6, 44, {push: 1.07}),
      K(T('woman', 'jar'), 'woman', 'MS', -8, 5, 42, {move: 'arc', lead: 0.2, dur: 0.85, push: 1.08}),
      K(T('woman', 'three'), 'goldman', 'MCU', 14, 4, 40, {move: 'arc', lead: 0.2, dur: 0.8, push: 1.08}),
    ],
  },
  {
    name: 'crowd',
    why: 'golden-hour line wrapped out the store front, arc right to proud Clarence',
    keys: [
      K(R.crowd, ['woman', 'grandma', 'youngwoman'], 'WS', 14, 8, 46, {push: 1.06}),
      K(T('crowd', 'twelve'), 'goldman', 'MCU', 18, 4, 40, {move: 'arc', lead: 0.25, dur: 0.9, push: 1.08, track: 0, smooth: 0}),
    ],
  },
  {
    name: 'twist',
    why: 'the psychology turn: close on Clarence explaining, pull to include shopper',
    keys: [
      K(R.twist, 'goldman', 'MCU', 10, 4, 40, {push: 1.08}),
      K(T('twist', 'jar'), ['goldman', 'woman'], 'MS', -8, 6, 42, {move: 'pullpush', lead: 0.25, dur: 0.85, push: 1.09}),
    ],
  },
  {
    name: 'karma',
    why: 'humbled rivals on sidewalk, finish pushing in on victorious Clarence',
    keys: [
      K(R.karma, ['banker', 'shopper2'], 'FS', 14, 6, 44, {push: 1.07}),
      K(T('karma', 'copied'), 'goldman', 'MCU', -12, 4, 40, {move: 'arc', lead: 0.25, dur: 0.8, push: 1.12}),
    ],
  },
];

export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
