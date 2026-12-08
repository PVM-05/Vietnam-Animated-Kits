import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {
  train_wide: [[0.5, 2.0, 2.8], [5.8, 2.2, 2.0]],
};
export const TAKES: Take[] = [
  {name: 'intro', keys: [K(R.intro, ['sep', 'tho_vn'], 'FS', 12, 6, 44, {push: 1.07})]},
  {name: 'blackstart', keys: [K(R.blackstart, 'prop:train_wide', 'WS', -12, 6, 46, {push: 1.08})]},
  {name: 'hydro', keys: [K(R.hydro, 'tho_vn', 'MCU', 14, 4, 40, {push: 1.09})]},
  {name: 'priority', keys: [K(R.priority, 'prop:train_wide', 'WS', 10, 6, 48, {push: 1.06})]},
  {name: 'station', keys: [K(R.station, 'sep', 'MCU', -12, 4, 40, {push: 1.11})]},
  {name: 'end', keys: [K(R.end, 'prop:train_wide', 'WS', -8, 6, 48, {push: 0.96})]},
];
export const KICKS: Kick[] = [{t: R.station + 0.2, a: 0.018, z: 0.08}];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [{t: R.station + 0.2, a: 0.28}];
