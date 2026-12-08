import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {
  storefront: [[0, 1.8, 5.4], [3.6, 1.7, 1.4]],
};
export const TAKES: Take[] = [
  {name: 'intro', keys: [K(R.intro, 'prop:storefront', 'WS', 10, 6, 46, {push: 1.07})]},
  {name: 'fridge', keys: [K(R.fridge, ['co_lan', 'ba_nam'], 'FS', -12, 5, 44, {push: 1.07})]},
  {name: 'shop', keys: [K(R.shop, 'co_lan', 'MCU', -14, 4, 40, {push: 1.09})]},
  {name: 'water', keys: [K(R.water, 'ba_nam', 'MCU', 14, 4, 40, {push: 1.08})]},
  {name: 'kind', keys: [K(R.kind, ['co_lan', 'ba_nam'], 'MS', 8, 5, 42, {push: 1.07})]},
  {name: 'end', keys: [K(R.end, 'prop:storefront', 'WS', -10, 6, 46, {push: 0.96})]},
];
export const KICKS: Kick[] = [{t: R.shop + 0.2, a: 0.015, z: 0.06}];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
