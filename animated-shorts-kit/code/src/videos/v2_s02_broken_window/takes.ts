// Camera takes for v2_s02_broken_window — varied shot sizes, continuous motion & impact kicks
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  car_hook: [[-0.2, 0.95, 0.3], 1.55],
  car_wide: [[-0.1, 1.0, -0.2], 2.15],
  newspaper: [[0.0, 1.35, 0.1], 1.55],
  car_smash: [[-0.25, 0.95, 0.35], 1.35],
  crowd_chaos: [[0.0, 0.72, -0.5], 1.72],
  domino: [[0.0, 1.0, 0.1], 1.7],
  vn_alley: [[0.0, 1.05, -0.3], 2.05],
};

export const TAKES: Take[] = [
  {
    name: 'b01_hook',
    why: 'Frame 0 dynamic MS pushing into professor smashing car window on rich street',
    keys: [K(R.b01_hook, 'prop:car_hook', 'MS', -14, 10, 44, {push: 1.12, arc: 8})],
  },
  {
    name: 'b02_experiment',
    why: 'WS showing full affluent street row, traffic & experimental car',
    keys: [K(R.b02_experiment, 'prop:car_wide', 'WS', 12, 12, 46, {push: 1.08, arc: -6})],
  },
  {
    name: 'b03_newspaper',
    why: 'MS straight onto 1969 Newspaper3D headline with red grease-pencil circle',
    keys: [K(R.b03_newspaper, 'prop:newspaper', 'MS', -4, 12, 40, {push: 1.10})],
  },
  {
    name: 'b04_smash_turn',
    why: 'MCU dramatic push on professor hammering window',
    keys: [K(R.b04_smash_turn, 'prop:car_smash', 'MCU', 10, 8, 40, {push: 1.12, arc: -6})],
  },
  {
    name: 'b05_crowd_loot',
    why: 'MS/WS showing crowd swarming car plus CrowdStat3D rising above subtitle band',
    keys: [K(R.b05_crowd_loot, 'prop:crowd_chaos', 'MS', -10, 14, 44, {push: 1.06, arc: 8})],
  },
  {
    name: 'b06_domino',
    why: 'MS tracking DominoChain3D toppling next to pvm_host',
    keys: [K(R.b06_domino, 'prop:domino', 'MS', 8, 12, 42, {push: 1.08, arc: -10})],
  },
  {
    name: 'b07_vn_alley',
    why: 'WS establishing Vietnamese alley NGO 42 with growing trash pile and shocked neighbors',
    keys: [K(R.b07_vn_alley, 'prop:vn_alley', 'WS', -8, 10, 46, {push: 1.08, arc: 6})],
  },
  {
    name: 'b08_outro',
    why: 'MS warm shot on pvm_host showing clean NGO 42 alley behind him',
    keys: [K(R.b08_outro, 'pvm_host', 'MS', 6, 5, 42, {push: 1.07})],
  },
];

export const KICKS: Kick[] = [
  {t: (R.b01_hook ?? 0) + 0.25, a: 0.08, z: 0.04},
  {t: (R.b04_smash_turn ?? 12) + 1.1, a: 0.1, z: 0.05},
];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
