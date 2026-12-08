// Native 16:9 camera takes for v2_l01_c4 (Chapter 4)
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  barter_wide: [[0.0, 1.15, -0.3], 1.85],
  cook_yard: [[0.0, 1.05, 0.0], 1.35],
  radio_table: [[0.0, 1.25, -0.55], 0.98],
  community_spot: [[0.0, 1.1, 0.1], 1.4],
  starry_sky: [[0.0, 1.45, -0.2], 1.65],
};

export const TAKES: Take[] = [
  {
    name: 'c4_01_barter',
    why: '16:9 wide shot across golden afternoon Vietnamese barter street market',
    keys: [K(R.c4_01_barter, 'prop:barter_wide', 'WS', 12, 8, 44, {push: 1.05})],
  },
  {
    name: 'c4_02_cook',
    why: '16:9 full shot on neighbors cooking around warm courtyard fire',
    keys: [
      K(R.c4_02_cook, 'prop:cook_yard', 'FS', -10, 6, 42, {push: 1.05}),
      K(R.c4_02_cook + 3.2, 'prop:cook_yard', 'MS', 8, 5, 40, {move: 'arc', dur: 0.9, push: 1.04}),
    ],
  },
  {
    name: 'c4_03_radio',
    why: '16:9 medium shot inside candlelit living room listening to battery radio',
    keys: [
      K(R.c4_03_radio, 'prop:radio_table', 'MS', -8, 4, 38, {push: 1.05}),
      K(R.c4_03_radio + 3.5, 'prop:radio_table', 'MCU', 8, 4, 38, {move: 'arc', dur: 0.9, push: 1.04}),
    ],
  },
  {
    name: 'c4_04_community',
    why: '16:9 full-to-medium shot on neighbors sharing water jugs and caring for elders',
    keys: [
      K(R.c4_04_community, 'prop:community_spot', 'FS', 10, 6, 42, {push: 1.05}),
      K(R.c4_04_community + 3.5, 'prop:community_spot', 'MS', -8, 5, 40, {move: 'arc', dur: 0.9, push: 1.04}),
    ],
  },
  {
    name: 'c4_05_starry',
    why: '16:9 wide shot looking across dark street & starry night sky opening Chapter 5',
    keys: [
      K(R.c4_05_starry, 'prop:starry_sky', 'WS', -10, 7, 44, {push: 1.05}),
      K(R.c4_05_starry + 3.5, 'pvm_host', 'MS', 6, 5, 40, {move: 'arc', dur: 0.9, push: 1.04}),
    ],
  },
];

export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
