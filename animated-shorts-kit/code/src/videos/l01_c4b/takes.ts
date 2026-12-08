import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {};
export const TAKES: Take[] = [
  {name: 'intro', keys: [K(R.intro, ['sep', 'lan_anh'], 'FS', 12, 6, 44, {push: 1.07})]},
  {name: 'gen', keys: [K(R.gen, ['sep', 'lan_anh'], 'MS', -12, 5, 42, {push: 1.08})]},
  {name: 'boss', keys: [K(R.boss, 'sep', 'MCU', -14, 4, 40, {push: 1.11})]},
  {name: 'water', keys: [K(R.water, 'lan_anh', 'MCU', 14, 4, 40, {push: 1.09})]},
  {name: 'bank', keys: [K(R.bank, ['sep', 'lan_anh'], 'MS', 10, 5, 42, {push: 1.07})]},
  {name: 'end', keys: [K(R.end, ['sep', 'lan_anh'], 'FS', -8, 6, 45, {push: 0.96})]},
];
export const KICKS: Kick[] = [{t: R.boss + 0.2, a: 0.015, z: 0.06}];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
