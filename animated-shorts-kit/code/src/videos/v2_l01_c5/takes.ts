// Native 16:9 camera takes for v2_l01_c5 (Chapter 5)
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  hydro_view: [[0.0, 1.6, -1.2], 2.1],
  grid_view: [[0.0, 1.45, -0.2], 1.05],
  lights_street: [[0.0, 1.15, -0.2], 1.85],
  livingroom_wide: [[0.0, 1.48, -0.9], 1.02],
  outro_view: [[0.0, 1.15, 0.0], 1.45],
};

export const TAKES: Take[] = [
  {
    name: 'c5_01_hydro',
    why: '16:9 wide shot showcasing 3D hydroelectric dam Black Start and pvm_host',
    keys: [K(R.c5_01_hydro, 'prop:hydro_view', 'WS', 10, 7, 44, {push: 1.05})],
  },
  {
    name: 'c5_02_grid',
    why: '16:9 medium shot inside National Grid Control Room as transmission lines light up',
    keys: [
      K(R.c5_02_grid, 'prop:grid_view', 'MS', -6, 5, 42, {push: 1.05}),
      K(R.c5_02_grid + 3.8, 'prop:grid_view', 'FS', 8, 5, 42, {move: 'arc', dur: 1.0, push: 1.04}),
    ],
  },
  {
    name: 'c5_03_lights_on',
    why: '16:9 wide shot on Vietnamese street bursting back into bright golden life',
    keys: [
      K(R.c5_03_lights_on, 'prop:lights_street', 'WS', -10, 7, 44, {push: 1.05}),
      K(R.c5_03_lights_on + 3.2, 'prop:lights_street', 'FS', 10, 6, 42, {move: 'arc', dur: 0.9, push: 1.04}),
    ],
  },
  {
    name: 'c5_04_livingroom',
    why: '16:9 full-circle cozy living room callback with TV, fan, AC, and Wi-Fi all back ON',
    keys: [
      K(R.c5_04_livingroom, 'prop:livingroom_wide', 'MS', 6, 4, 40, {push: 1.05}),
      K(R.c5_04_livingroom + 3.8, 'prop:livingroom_wide', 'FS', -8, 4, 42, {move: 'arc', dur: 0.9, push: 1.04}),
    ],
  },
  {
    name: 'c5_05_outro',
    why: '16:9 full-to-medium shot on sunny street as pvm_host delivers channel closing question',
    keys: [
      K(R.c5_05_outro, 'prop:outro_view', 'FS', -8, 6, 42, {push: 1.04}),
      K(R.c5_05_outro + 2.5, 'pvm_host', 'MS', 6, 5, 40, {move: 'arc', dur: 0.8, push: 1.04}),
    ],
  },
];

export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
