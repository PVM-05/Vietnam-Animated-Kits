// Native 16:9 camera takes for v2_l01_c3 (Chapter 3)
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  hospital_wide: [[0.0, 0.75, -0.8], 1.75],
  gen_room: [[0.0, 1.15, -0.45], 1.05],
  highway_jam: [[0.0, 0.65, -0.4], 1.95],
  supply_scale: [[0.0, 1.32, -0.2], 1.0],
  rain_outro: [[0.0, 1.15, 0.0], 1.45],
};

export const TAKES: Take[] = [
  {
    name: 'c3_01_hospital',
    why: '16:9 wide shot on rainy Vietnamese hospital gate and worried crowd',
    keys: [K(R.c3_01_hospital, 'prop:hospital_wide', 'WS', 12, 8, 44, {push: 1.05})],
  },
  {
    name: 'c3_02_generator',
    why: '16:9 medium shot inside generator room with low-fuel diesel generator',
    keys: [
      K(R.c3_02_generator, 'prop:gen_room', 'MS', -8, 5, 40, {push: 1.05}),
      K(R.c3_02_generator + 3.2, 'prop:gen_room', 'FS', 8, 5, 42, {move: 'arc', dur: 0.9, push: 1.04}),
    ],
  },
  {
    name: 'c3_03_highway',
    why: '16:9 wide shot across rain-soaked jammed highway exodus',
    keys: [
      K(R.c3_03_highway, 'prop:highway_jam', 'WS', -12, 8, 44, {push: 1.05}),
      K(R.c3_03_highway + 4.0, 'prop:highway_jam', 'FS', 10, 7, 42, {move: 'arc', dur: 1.0, push: 1.04}),
    ],
  },
  {
    name: 'c3_04_supply_chart',
    why: '16:9 medium-to-full shot on 80% supply drop 3D bar chart and host',
    keys: [
      K(R.c3_04_supply_chart, 'prop:supply_scale', 'MS', 6, 5, 42, {push: 1.05}),
      K(R.c3_04_supply_chart + 3.2, 'prop:supply_scale', 'FS', -8, 5, 42, {move: 'arc', dur: 0.9, push: 1.04}),
    ],
  },
  {
    name: 'c3_05_cliff',
    why: '16:9 full-to-medium shot on pvm_host in rainy night street opening Chapter 4',
    keys: [
      K(R.c3_05_cliff, 'prop:rain_outro', 'FS', -8, 6, 42, {push: 1.04}),
      K(R.c3_05_cliff + 2.6, 'pvm_host', 'MS', 6, 5, 40, {move: 'arc', dur: 0.8, push: 1.04}),
    ],
  },
];

export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
