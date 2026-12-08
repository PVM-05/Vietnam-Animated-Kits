import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {
  room_bright: [[0, 1.5, 0.2], [3.6, 1.5, 1.4]],
};
export const TAKES: Take[] = [
  {name: 'return', keys: [K(R.return, 'prop:room_bright', 'WS', 8, 6, 46, {push: 1.09})]},
  {name: 'lesson1', keys: [K(R.lesson1, 'hung', 'MCU', -12, 4, 40, {push: 1.08})]},
  {name: 'lesson2', keys: [K(R.lesson2, 'lan_anh', 'MCU', 12, 4, 40, {push: 1.08})]},
  {name: 'lesson3', keys: [K(R.lesson3, ['hung', 'lan_anh'], 'FS', -8, 5, 44, {push: 1.07})]},
  {name: 'outro', keys: [K(R.outro, 'prop:room_bright', 'WS', 6, 6, 46, {push: 0.96})]},
];
export const KICKS: Kick[] = [{t: R.return + 0.15, a: 0.016, z: 0.07}];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [{t: R.return + 0.15, a: 0.32}];
