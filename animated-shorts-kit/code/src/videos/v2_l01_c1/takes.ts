// Camera takes for v2_l01_c1 (Native 16:9 horizontal framing, "kể gì chiếu nấy", no combo > 20%)
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  livingroom_wide: [[0.0, 1.48, -0.9], 1.02],
  avenue_jam: [[0.2, 1.1, -0.4], 2.05],
  signal_map: [[0.0, 1.42, -0.2], 1.14],
  battery_bar: [[0.0, 1.32, -0.2], 1.12],
  night_row: [[0.0, 1.25, -0.4], 1.75],
  store_queue: [[-0.2, 1.0, 0.2], 1.85],
};

export const TAKES: Take[] = [
  {
    name: 'b01_blackout',
    why: '16:9 tight cozy shot filling the frame with Vietnamese living room TV, AC, lamp, fan, sofa (zero dead ceiling)',
    keys: [
      K(R.b01_blackout, 'prop:livingroom_wide', 'FS', 6, 3, 42, {push: 1.05}),
      K(R.b01_blackout + 4.0, 'prop:livingroom_wide', 'MS', -6, 3, 40, {move: 'arc', dur: 1.0, push: 1.04}),
    ],
  },
  {
    name: 'b02_room',
    why: '16:9 cozy medium shot moving to MCU on living room & Hung/Lan Anh to avoid S4_REPEAT',
    keys: [
      K(R.b02_room, 'prop:livingroom_wide', 'MS', -10, 4, 38, {push: 1.05}),
      K(R.b02_room + 2.8, 'prop:livingroom_wide', 'MCU', 8, 4, 38, {move: 'arc', dur: 0.9, push: 1.04}),
    ],
  },
  {
    name: 'b03_avenue',
    why: '16:9 lower, tighter wide shot directly onto bumper-to-bumper cars, scooters and dead traffic light',
    keys: [
      K(R.b03_avenue, 'prop:avenue_jam', 'WS', 14, 8, 44, {push: 1.05}),
      K(R.b03_avenue + 4.0, 'prop:avenue_jam', 'FS', -12, 7, 42, {move: 'arc', dur: 1.1, push: 1.04}),
    ],
  },
  {
    name: 'b04_signal',
    why: '16:9 medium shot framing 3D telecom overload map and pvm_host',
    keys: [
      K(R.b04_signal, 'prop:signal_map', 'MS', -6, 6, 42, {push: 1.05}),
    ],
  },
  {
    name: 'b05_battery',
    why: '16:9 medium shot directly on 3D dropping red battery columns',
    keys: [
      K(R.b05_battery, 'prop:battery_bar', 'MS', 6, 6, 42, {push: 1.05}),
    ],
  },
  {
    name: 'b06_night',
    why: '16:9 wide shot along dark tube-house row and residents outside with flashlights',
    keys: [
      K(R.b06_night, 'prop:night_row', 'WS', -14, 10, 46, {push: 1.05}),
      K(R.b06_night + 4.8, 'prop:night_row', 'FS', 12, 8, 44, {move: 'arc', dur: 1.1, push: 1.04}),
    ],
  },
  {
    name: 'b07_store',
    why: '16:9 full shot along anxious morning queue of 14 people outside grocery store',
    keys: [
      K(R.b07_store, 'prop:store_queue', 'FS', 14, 8, 44, {push: 1.05}),
    ],
  },
  {
    name: 'b08_cliff',
    why: '16:9 medium shot on pvm_host delivering Chapter 2 cliffhanger with store queue behind',
    keys: [
      K(R.b08_cliff, 'pvm_host', 'MS', -6, 6, 40, {push: 1.05}),
    ],
  },
];

export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
