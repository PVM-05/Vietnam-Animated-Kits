import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {
  ship_wide: [[0, 2.2, 2.8], [5.8, 2.4, 2.0]],
};
export const TAKES: Take[] = [
  {name: 'intro', keys: [K(R.intro, ['ong_bay', 'tho_vn'], 'FS', 12, 6, 44, {push: 1.06})]},
  {name: 'port', keys: [K(R.port, 'prop:ship_wide', 'WS', -10, 7, 48, {push: 1.07})]},
  {name: 'boat', keys: [K(R.boat, 'prop:ship_wide', 'WS', 12, 6, 46, {push: 1.08})]},
  {name: 'worker', keys: [K(R.worker, 'ong_bay', 'MCU', -12, 4, 40, {push: 1.09})]},
  {name: 'shift', keys: [K(R.shift, ['ong_bay', 'tho_vn'], 'FS', 10, 6, 44, {push: 1.07})]},
  {name: 'end', keys: [K(R.end, 'prop:ship_wide', 'WS', -8, 7, 48, {push: 0.96})]},
];
export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
