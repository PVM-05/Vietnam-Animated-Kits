// Native 9:16 vertical camera takes for v2_s01_bystander
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  street_focus: [[0, 0.55, 0.2], 1.5],
  lab_room: [[0, 0.65, -0.3], 1.35],
  chart_box: [[0.1, 1.25, 0], 1.18],
  psych_board: [[0.1, 1.45, 0], 1.08],
  tip_crowd: [[0, 1.1, 0.1], 1.35],
};

export const TAKES: Take[] = [
  {
    name: 's01_hook',
    why: '9:16 wide street shot showing Hung cleanly above caption zone while crowd passes behind',
    keys: [K(R.s01_hook, 'prop:street_focus', 'WS', 10, 12, 42, {push: 1.06})],
  },
  {
    name: 's02_lab',
    why: '9:16 full shot inside 1968 psychology lab framed high so Hung stays cleanly above caption zone',
    keys: [K(R.s02_lab, 'prop:lab_room', 'FS', -8, 12, 42, {push: 1.05})],
  },
  {
    name: 's03_chart',
    why: '9:16 medium shot framing 75% vs 10% 3D bar chart and host',
    keys: [
      K(R.s03_chart, 'prop:chart_box', 'MS', 6, 5, 42, {push: 1.05}),
      K(R.s03_chart + 4.5, 'prop:chart_box', 'FS', -6, 5, 40, {move: 'arc', dur: 0.9, push: 1.04}),
    ],
  },
  {
    name: 's04_brain',
    why: '9:16 medium shot on 3D Bystander Effect responsibility board',
    keys: [K(R.s04_brain, 'prop:psych_board', 'MS', -6, 5, 42, {push: 1.05})],
  },
  {
    name: 's05_street_tip',
    why: '9:16 full shot on golden afternoon street with host and crowd',
    keys: [K(R.s05_street_tip, 'prop:tip_crowd', 'FS', 8, 6, 42, {push: 1.05})],
  },
  {
    name: 's06_outro',
    why: '9:16 medium two-shot keeping both pvm_host and Hung (blue shirt) clearly visible >= 60% of beat',
    keys: [
      K(R.s06_outro, ['pvm_host', 'hung'], 'MS', -6, 5, 40, {push: 1.04}),
      K(R.s06_outro + 6.0, 'pvm_host', 'MCU', 4, 4, 38, {move: 'arc', dur: 0.9, push: 1.04}),
    ],
  },
];

export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
