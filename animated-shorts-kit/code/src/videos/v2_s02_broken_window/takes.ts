// Camera takes for v2_s02_broken_window v2 — dynamic <=2.5s framing shifts & exact-frame glass smash kicks!
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  car_hook: [[0.0, 0.95, 0.1], 1.5],
  hammer_cu: [[-0.05, 1.05, 0.2], 1.05],
  car_wide: [[0.0, 1.0, -0.2], 2.15],
  newspaper: [[0.0, 1.35, 0.1], 1.55],
  crowd_chaos: [[0.0, 0.72, -0.5], 1.72],
  domino: [[0.15, 1.0, 0.1], 1.65],
  vn_alley: [[0.0, 1.05, -0.3], 2.05],
};

export const TAKES: Take[] = [
  {
    name: 'b01_hook',
    why: '0s MS -> 2.7s tight MCU on 3D hammer smashing glass (3.53s) -> 4.3s fast pull-back WS to shocked crowd',
    keys: [
      K(R.b01_hook, 'prop:car_hook', 'MS', -16, 10, 44, {push: 1.08, arc: 6}),
      K(R.b01_hook + 2.7, 'prop:hammer_cu', 'MCU', 8, 8, 38, {push: 1.12}),
      K(R.b01_hook + 4.3, 'prop:car_wide', 'WS', -10, 12, 46, {push: 1.05, arc: -8}),
    ],
  },
  {
    name: 'b02_experiment',
    why: 'WS Palo Alto 1969 street -> mid-beat push-in MS onto professor & pristine car',
    keys: [
      K(R.b02_experiment, 'prop:car_wide', 'WS', 14, 12, 46, {push: 1.06, arc: -8}),
      K(R.b02_experiment + 2.8, 'prop:car_hook', 'MS', -12, 9, 42, {push: 1.08}),
    ],
  },
  {
    name: 'b03_newspaper',
    why: 'MS Newspaper3D landing -> tight push onto circled 7 NGAY headline',
    keys: [
      K(R.b03_newspaper, 'prop:newspaper', 'MS', -8, 14, 42, {push: 1.08}),
      K(R.b03_newspaper + 2.6, 'prop:newspaper', 'MCU', 4, 10, 36, {push: 1.10}),
    ],
  },
  {
    name: 'b04_smash_turn',
    why: 'MS wind-up -> tight MCU on exact 19.25s hammer glass smash -> dramatic angle shift',
    keys: [
      K(R.b04_smash_turn, 'prop:car_hook', 'MS', -10, 9, 42, {push: 1.08}),
      K(R.b04_smash_turn + 1.2, 'prop:hammer_cu', 'MCU', 12, 7, 36, {push: 1.14, arc: -8}),
      K(R.b04_smash_turn + 2.8, 'prop:car_hook', 'MS', -14, 11, 44, {push: 1.06}),
    ],
  },
  {
    name: 'b05_crowd_loot',
    why: 'MS crowd swarming wrecked car -> angled push showing CrowdStat3D rising',
    keys: [
      K(R.b05_crowd_loot, 'prop:crowd_chaos', 'MS', -12, 14, 44, {push: 1.08, arc: 8}),
      K(R.b05_crowd_loot + 2.5, 'prop:crowd_chaos', 'MS', 10, 12, 42, {push: 1.06, arc: -6}),
    ],
  },
  {
    name: 'b06_domino',
    why: 'MS tracking DominoChain3D toppling -> reverse angle following fall to final red tile',
    keys: [
      K(R.b06_domino, 'prop:domino', 'MS', -12, 12, 42, {push: 1.08, arc: 10}),
      K(R.b06_domino + 2.6, 'prop:domino', 'MS', 12, 10, 40, {push: 1.08, arc: -10}),
    ],
  },
  {
    name: 'b07_vn_alley',
    why: 'WS Vietnamese NGO 42 alley -> mid-beat push onto growing trash pile & angry neighbors',
    keys: [
      K(R.b07_vn_alley, 'prop:vn_alley', 'WS', -10, 11, 46, {push: 1.08, arc: 6}),
      K(R.b07_vn_alley + 2.8, 'prop:vn_alley', 'MS', 10, 9, 42, {push: 1.08, arc: -6}),
    ],
  },
  {
    name: 'b08_outro',
    why: 'MS clean NGO 42 -> warm push-in to pvm_host waving goodbye',
    keys: [
      K(R.b08_outro, 'pvm_host', 'MS', 8, 6, 43, {push: 1.08}),
      K(R.b08_outro + 2.2, 'pvm_host', 'MCU', -4, 4, 39, {push: 1.06}),
    ],
  },
];

// Exact-frame impact kicks locked to real CC0 glass_break.wav (3.53s and 19.25s)!
export const KICKS: Kick[] = [
  {t: 3.53, a: 0.12, z: 0.06},
  {t: 19.25, a: 0.14, z: 0.06},
];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
