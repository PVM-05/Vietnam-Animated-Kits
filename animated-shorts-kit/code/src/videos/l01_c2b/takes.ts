import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';
export const PROPS: Props = {
  class_wide: [[0, 1.6, 0.8], [3.8, 1.6, 1.5]],
  chalkboard: [[0, 2.0, -1.6], [2.8, 1.2, 0.6]],
};
export const TAKES: Take[] = [
  {name: 'intro', keys: [K(R.intro, 'prop:class_wide', 'WS', 8, 6, 46, {push: 1.06})]},
  {name: 'class', keys: [K(R.class, 'prop:chalkboard', 'MS', -8, 4, 44, {push: 1.08})]},
  {name: 'teacher', keys: [K(R.teacher, 'co_giao', 'MCU', -12, 4, 40, {push: 1.09})]},
  {name: 'kids', keys: [K(R.kids, 'teo', 'MCU', 12, 4, 40, {push: 1.09})]},
  {name: 'hot', keys: [K(R.hot, ['co_giao', 'teo'], 'FS', 10, 5, 44, {push: 1.06})]},
  {name: 'end', keys: [K(R.end, 'prop:class_wide', 'WS', -8, 6, 46, {push: 0.96})]},
];
export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
