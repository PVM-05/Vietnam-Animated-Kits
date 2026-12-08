// Camera takes for 05_sep_nho_5_phut (inside Vietnamese office at x = 12)
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {T} from '../../engine/core/clock';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {};

export const TAKES: Take[] = [
  {
    name: 'hook',
    why: 'open on Hùng & Sếp Hoàng at 5 PM, push into smug Sếp Hoàng',
    keys: [
      K(R.hook, ['hung', 'sep'], 'MCU', 4, 5, 50, {push: 1.07, settle: [0.06, 0.35]}),
      K(T('hook', 'Hùng'), 'sep', 'MCU', 12, 4, 40, {move: 'arc', lead: 0.2, dur: 0.75, push: 1.1}),
    ],
  },
  {
    name: 'five',
    why: 'Hùng nodding happily while Lan Anh waves goodbye',
    keys: [
      K(R.five, ['hung', 'lan_anh'], 'MCU', -4, 5, 50, {push: 1.07}),
      K(T('five', 'Sài'), 'hung', 'MCU', -10, 4, 40, {move: 'arc', lead: 0.2, dur: 0.75, push: 1.08}),
    ],
  },
  {
    name: 'esc1',
    why: 'minute 15: Sếp pointing, arc to worried Hùng',
    keys: [
      K(R.esc1, 'sep', 'MCU', 12, 4, 40, {push: 1.08}),
      K(T('esc1', 'sang'), 'hung', 'MCU', -12, 4, 40, {move: 'arc', lead: 0.2, dur: 0.7, push: 1.09}),
    ],
  },
  {
    name: 'esc2',
    why: 'minute 45: Sếp demanding 3 more options, arc to slumped Hùng',
    keys: [
      K(R.esc2, ['hung', 'sep'], 'MCU', 6, 5, 50, {push: 1.08}),
      K(T('esc2', 'ba'), 'hung', 'MCU', -12, 4, 40, {move: 'arc', lead: 0.2, dur: 0.7, push: 1.1}),
    ],
  },
  {
    name: 'night',
    why: '9 PM blue night mood: slow dramatic push-in on exhausted Hùng',
    keys: [
      K(R.night, 'hung', 'MS', 4, 6, 44, {push: 1.08}),
      K(T('night', 'Cà'), 'hung', 'MCU', -8, 4, 40, {move: 'dolly', lead: 0.25, dur: 0.85, push: 1.12}),
    ],
  },
  {
    name: 'punch',
    why: 'punchline: Sếp smugly picks 5 PM draft, snap-arc to furious/shocked Hùng',
    keys: [
      K(R.punch, 'sep', 'MCU', 10, 4, 40, {push: 1.08}),
      K(T('punch', '5'), 'hung', 'MCU', -10, 4, 38, {move: 'arc', lead: 0.15, dur: 0.55, push: 1.14}),
    ],
  },
];

export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
