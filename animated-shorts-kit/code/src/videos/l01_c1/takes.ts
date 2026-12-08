import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {
  tv_room: [[2.4, 1.4, -0.8], [2.4, 1.3, 1.2]],
  full_room: [[0, 1.5, 0.2], [3.6, 1.5, 1.4]],
};
export const TAKES: Take[] = [
  {name: 'hook', keys: [K(R.hook, 'prop:full_room', 'WS', 8, 6, 46, {push: 1.07, settle: [0.05, 0.35]})]},
  {name: 'blackout', keys: [K(R.blackout, ['hung', 'lan_anh'], 'FS', -10, 5, 44, {push: 1.08})]},
  {name: 'react', keys: [K(R.react, 'prop:tv_room', 'MS', -16, 4, 44, {push: 1.08})]},
  {name: 'dialog', keys: [K(R.dialog, 'hung', 'MCU', -12, 4, 40, {push: 1.08})]},
  {name: 'shock', keys: [K(R.shock, ['hung', 'lan_anh'], 'MS', 8, 5, 42, {push: 1.10})]},
  {name: 'end', keys: [K(R.end, 'prop:full_room', 'WS', -6, 6, 46, {push: 0.95})]},
];
export const KICKS: Kick[] = [{t: R.blackout + 0.2, a: 0.018, z: 0.08}, {t: R.shock + 0.2, a: 0.018, z: 0.08}];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [{t: R.blackout + 0.2, a: 0.30}];
