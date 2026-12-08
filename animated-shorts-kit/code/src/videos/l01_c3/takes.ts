import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {
  // Show-Don't-Tell: Wide street view of the bumper-to-bumper cars, truck & scooters!
  traffic_jam: [[0.0, 1.1, 11.4], [3.6, 1.3, 1.8]],
  night_street: [[0.0, 1.6, 8.6], [3.8, 1.6, 1.6]],
};
export const TAKES: Take[] = [
  {name: 'intro', keys: [K(R.intro, 'prop:night_street', 'WS', 14, 8, 46, {push: 1.06})]},
  {name: 'traffic', keys: [K(R.traffic, 'prop:traffic_jam', 'FS', 62, 11, 50, {push: 1.08})]},
  {name: 'gas', keys: [K(R.gas, 'prop:traffic_jam', 'FS', -58, 10, 48, {push: 1.07})]},
  {name: 'night', keys: [K(R.night, ['bac_tu', 'tho_vn'], 'FS', -10, 6, 45, {push: 1.06})]},
  {name: 'stars', keys: [K(R.stars, 'bac_tu', 'MCU', -12, 4, 40, {push: 1.09})]},
  {name: 'end', keys: [K(R.end, ['bac_tu', 'tho_vn'], 'FS', 10, 6, 45, {push: 0.95})]},
];
export const KICKS: Kick[] = [{t: R.gas + 0.2, a: 0.015, z: 0.06}];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
