import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {
  office_wide: [[0, 1.4, 0.4], [4.2, 1.5, 1.5]],
  desks: [[-2.6, 1.1, 1.4], [1.8, 1.0, 1.0]],
};
export const TAKES: Take[] = [
  {name: 'intro', keys: [K(R.intro, 'prop:office_wide', 'WS', 8, 6, 46, {push: 1.06})]},
  {name: 'backup', keys: [K(R.backup, 'prop:desks', 'MS', 14, 6, 44, {push: 1.08})]},
  {name: 'boss', keys: [K(R.boss, 'sep', 'MCU', 14, 4, 40, {push: 1.10})]},
  {name: 'bts', keys: [K(R.bts, 'hung', 'MCU', -14, 4, 40, {push: 1.10})]},
  {name: 'qr', keys: [K(R.qr, ['sep', 'hung'], 'FS', 10, 5, 44, {push: 1.06})]},
  {name: 'end', keys: [K(R.end, 'prop:office_wide', 'WS', -8, 6, 46, {push: 0.95})]},
];
export const KICKS: Kick[] = [{t: R.boss + 0.2, a: 0.016, z: 0.07}, {t: R.bts + 0.2, a: 0.018, z: 0.08}];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
