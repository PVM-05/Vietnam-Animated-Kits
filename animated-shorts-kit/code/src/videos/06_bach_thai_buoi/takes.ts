// Camera takes for 06_bach_thai_buoi
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {T} from '../../engine/core/clock';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {};

export const TAKES: Take[] = [
  {
    name: 'hook',
    why: 'open on Bạch Thái Bưởi vs French rival on harbor sidewalk, push into Bạch Thái Bưởi',
    keys: [
      K(R.hook, ['buoi', 'phap'], 'FS', 12, 6, 44, {push: 1.08, settle: [0.07, 0.35]}),
      K(T('hook', 'mua'), 'buoi', 'MCU', -12, 4, 40, {move: 'arc', lead: 0.25, dur: 0.85, push: 1.1}),
    ],
  },
  {
    name: 'start',
    why: 'show Bạch Thái Bưởi launching 3 ships, arc to angry French rival',
    keys: [
      K(R.start, ['buoi', 'phap'], 'FS', 10, 6, 45, {push: 1.07}),
      K(T('start', 'Pháp'), 'phap', 'MCU', 14, 4, 40, {move: 'arc', lead: 0.25, dur: 0.85, push: 1.09}),
    ],
  },
  {
    name: 'war',
    why: 'foreign rivals giving free rides & gifts to steal passengers',
    keys: [
      K(R.war, ['phap', 'shopper2'], 'FS', 14, 6, 45, {push: 1.06}),
      K(T('war', 'quà'), 'shopper2', 'MCU', -14, 4, 40, {move: 'arc', lead: 0.2, dur: 0.75, push: 1.08}),
    ],
  },
  {
    name: 'turn',
    why: 'hero reveal: Bạch Thái Bưởi under the "Người Việt Đi Tàu Việt" banner',
    keys: [
      K(R.turn, 'buoi', 'MS', -8, 6, 44, {push: 1.08}),
      K(T('turn', 'Người'), 'buoi', 'MCU', 10, 4, 40, {move: 'arc', lead: 0.2, dur: 0.8, push: 1.12}),
    ],
  },
  {
    name: 'win',
    why: 'golden-hour Vietnamese passengers cheering at the wharf, arc right to proud Bạch Thái Bưởi',
    keys: [
      K(R.win, ['co_lan', 'tho_vn', 'bac_tu'], 'WS', 14, 8, 46, {push: 1.06}),
      K(T('win', 'phá'), 'buoi', 'MCU', 18, 4, 40, {move: 'arc', lead: 0.25, dur: 0.9, push: 1.08, track: 0, smooth: 0}),
    ],
  },
  {
    name: 'karma',
    why: 'humbled rivals vs triumphant Chúa Sông Bắc Kỳ',
    keys: [
      K(R.karma, ['phap', 'shopper2'], 'FS', 14, 6, 44, {push: 1.07}),
      K(T('karma', 'Chúa'), 'buoi', 'MCU', -12, 4, 40, {move: 'arc', lead: 0.25, dur: 0.85, push: 1.12}),
    ],
  },
];

export const KICKS: Kick[] = [
  {t: T('start', 'Pháp'), a: 0.015, z: 0.06},
  {t: T('turn', 'Người'), a: 0.018, z: 0.08},
  {t: T('karma', 'Chúa'), a: 0.018, z: 0.08},
];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [
  {t: T('turn', 'Người'), a: 0.28},
];
