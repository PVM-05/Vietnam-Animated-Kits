// Native 16:9 horizontal camera takes for v2_l01_c2 (Chapter 2)
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  cashier_wide: [[0.0, 1.25, -0.45], 0.96],
  atm_scene: [[-0.4, 1.1, -0.2], 1.85],
  pump_board: [[0.0, 1.45, -0.2], 1.0],
  price_scale: [[0.0, 1.32, -0.2], 0.98],
  street_outro: [[0.0, 1.15, 0.0], 1.45],
};

export const TAKES: Take[] = [
  {
    name: 'c2_01_cashier',
    why: '16:9 medium shot inside grocery counter showing Hung unable to pay for bottled water',
    keys: [K(R.c2_01_cashier, 'prop:cashier_wide', 'MS', 8, 4, 40, {push: 1.05})],
  },
  {
    name: 'c2_02_qr_dead',
    why: '16:9 full shot arcing across dead POS machine & red-crossed QR code stand',
    keys: [
      K(R.c2_02_qr_dead, 'prop:cashier_wide', 'FS', -10, 5, 42, {push: 1.04}),
      K(R.c2_02_qr_dead + 2.4, 'prop:cashier_wide', 'MCU', 6, 4, 38, {move: 'arc', dur: 0.9, push: 1.04}),
    ],
  },
  {
    name: 'c2_03_atm_queue',
    why: '16:9 wide shot along anxious 12-person queue outside dead black ATM booths',
    keys: [
      K(R.c2_03_atm_queue, 'prop:atm_scene', 'WS', 12, 8, 44, {push: 1.05}),
      K(R.c2_03_atm_queue + 4.0, 'prop:atm_scene', 'FS', -10, 7, 42, {move: 'arc', dur: 1.0, push: 1.04}),
    ],
  },
  {
    name: 'c2_04_water_pump',
    why: '16:9 medium shot on 3D high-rise water pump failure diagram and host',
    keys: [K(R.c2_04_water_pump, 'prop:pump_board', 'MS', -6, 5, 42, {push: 1.05})],
  },
  {
    name: 'c2_05_fridge_chart',
    why: '16:9 medium shot on 3D surging food/water price columns beside powerless fridge',
    keys: [K(R.c2_05_fridge_chart, 'prop:price_scale', 'MS', 6, 5, 42, {push: 1.05})],
  },
  {
    name: 'c2_06_cliff',
    why: '16:9 full shot transitioning to medium on pvm_host for Day 5 hospital cliffhanger',
    keys: [
      K(R.c2_06_cliff, 'prop:street_outro', 'FS', -8, 6, 42, {push: 1.04}),
      K(R.c2_06_cliff + 2.5, 'pvm_host', 'MS', 6, 5, 40, {move: 'arc', dur: 0.8, push: 1.04}),
    ],
  },
];

export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
