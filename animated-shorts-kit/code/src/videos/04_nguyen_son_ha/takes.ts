// Camera takes for 04_nguyen_son_ha (workshop interior + downtown street)
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {T} from '../../engine/core/clock';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  paint: [[0.2, 0.65, 5.55], [0.55, 0.55, 0.45]],
};

export const TAKES: Take[] = [
  {
    name: 'hook',
    why: 'open on Nguyễn Sơn Hà facing off against French paint mogul, push in on him',
    keys: [
      K(R.hook, ['sonha', 'phap'], 'FS', 12, 6, 44, {push: 1.08, settle: [0.07, 0.4]}),
      K(T('hook', 'tuyên'), 'sonha', 'MCU', -12, 4, 40, {move: 'arc', lead: 0.25, dur: 0.85, push: 1.1}),
    ],
  },
  {
    name: 'study',
    why: 'warm practical-lit workshop: studying chemistry at night and deciding to open his own workshop',
    keys: [
      K(R.study, 'sonha', 'MS', 14, 6, 44, {push: 1.07}),
      K(T('study', 'nghỉ'), 'sonha', 'MCU', -12, 4, 40, {move: 'arc', lead: 0.25, dur: 0.9, push: 1.1}),
    ],
  },
  {
    name: 'mock',
    why: 'French paint bosses laughing on the sidewalk',
    keys: [
      K(R.mock, ['phap', 'shopper2'], 'FS', 14, 6, 45, {push: 1.05, settle: [0.05, 0.35]}),
      K(T('mock', 'chưa'), 'shopper2', 'MCU', -14, 4, 40, {move: 'arc', lead: 0.2, dur: 0.65, push: 1.08}),
    ],
  },
  {
    name: 'fail',
    why: 'workshop low moment: push in gently on exhausted Nguyễn Sơn Hà',
    keys: [
      K(R.fail, 'sonha', 'MCU', 8, 5, 42, {push: 1.1}),
    ],
  },
  {
    name: 'invent',
    why: 'workshop breakthrough: arc into cheering Nguyễn Sơn Hà on Resistanco',
    keys: [
      K(R.invent, 'sonha', 'MS', -10, 6, 44, {push: 1.07}),
      K(T('invent', 'Resistanco'), 'sonha', 'MCU', 12, 4, 40, {move: 'arc', lead: 0.25, dur: 0.8, push: 1.12}),
    ],
  },
  {
    name: 'boom',
    why: 'golden-hour crowd admiring Resistanco paint & cars, arc right to proud Nguyễn Sơn Hà',
    keys: [
      K(R.boom, ['tho_vn', 'woman', 'mechanic'], 'WS', 14, 8, 46, {push: 1.06}),
      K(T('boom', '7000'), 'sonha', 'MCU', 18, 4, 40, {move: 'arc', lead: 0.25, dur: 0.9, push: 1.08, track: 0, smooth: 0}),
    ],
  },
  {
    name: 'twist',
    why: 'golden-hour psychology turn: close on Nguyễn Sơn Hà, pull to include worker',
    keys: [
      K(R.twist, 'sonha', 'MCU', 10, 4, 40, {push: 1.08}),
      K(T('twist', 'quên'), ['sonha', 'tho_vn'], 'MS', -8, 6, 42, {move: 'pullpush', lead: 0.25, dur: 0.85, push: 1.09}),
    ],
  },
  {
    name: 'karma',
    why: 'humbled French bosses on sidewalk, finish pushing in on triumphant Nguyễn Sơn Hà',
    keys: [
      K(R.karma, ['phap', 'shopper2'], 'FS', 14, 6, 44, {push: 1.07}),
      K(T('karma', 'tổ'), 'sonha', 'MCU', -12, 4, 40, {move: 'arc', lead: 0.25, dur: 0.8, push: 1.12}),
    ],
  },
];

export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
