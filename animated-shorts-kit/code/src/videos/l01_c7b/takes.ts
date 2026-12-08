import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {
  harbor_wide: [[0, 2.2, 2.8], [5.6, 2.4, 2.0]],
};
export const TAKES: Take[] = [
  {name: 'intro', keys: [K(R.intro, ['ong_bay', 'tho_vn'], 'FS', 12, 6, 44, {push: 1.06})]},
  {name: 'grid', keys: [K(R.grid, 'prop:harbor_wide', 'WS', -12, 6, 48, {push: 1.07})]},
  {name: 'lights', keys: [K(R.lights, 'ong_bay', 'MCU', -12, 4, 40, {push: 1.10})]},
  {name: 'phone', keys: [K(R.phone, 'prop:harbor_wide', 'WS', 10, 6, 48, {push: 1.07})]},
  {name: 'end', keys: [K(R.end, ['ong_bay', 'tho_vn'], 'FS', -8, 6, 45, {push: 0.96})]},
];
export const KICKS: Kick[] = [{t: R.lights + 0.2, a: 0.018, z: 0.08}];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [{t: R.lights + 0.2, a: 0.30}];
