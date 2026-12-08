import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {};
export const TAKES: Take[] = [
  {name: 'intro', keys: [K(R.intro, ['co_lan', 'bac_tu'], 'FS', 10, 6, 44, {push: 1.07})]},
  {name: 'barter', keys: [K(R.barter, ['co_lan', 'bac_tu'], 'MS', -10, 5, 42, {push: 1.08})]},
  {name: 'trust', keys: [K(R.trust, 'co_lan', 'MCU', -12, 4, 40, {push: 1.10})]},
  {name: 'radio', keys: [K(R.radio, 'bac_tu', 'MCU', 12, 4, 40, {push: 1.09})]},
  {name: 'end', keys: [K(R.end, ['co_lan', 'bac_tu'], 'FS', -8, 6, 45, {push: 0.96})]},
];
export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
