import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {
  gate_wide: [[0, 2.2, -1.2], [4.6, 2.2, 1.8]],
};
export const TAKES: Take[] = [
  {name: 'intro', keys: [K(R.intro, 'prop:gate_wide', 'WS', 10, 6, 48, {push: 1.07})]},
  {name: 'village', keys: [K(R.village, ['hung', 'mai'], 'FS', -12, 6, 44, {push: 1.07})]},
  {name: 'night', keys: [K(R.night, ['hung', 'mai'], 'MS', 10, 5, 42, {push: 1.08})]},
  {name: 'chat', keys: [K(R.chat, 'hung', 'MCU', -12, 4, 40, {push: 1.09})]},
  {name: 'health', keys: [K(R.health, ['hung', 'mai'], 'FS', 8, 5, 44, {push: 1.06})]},
  {name: 'end', keys: [K(R.end, 'prop:gate_wide', 'WS', -8, 6, 48, {push: 0.96})]},
];
export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
