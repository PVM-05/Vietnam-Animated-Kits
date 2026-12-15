// 16-shot cinematic camera choreography for 07_fake_tree_benchmark (22-35 %W/s glides, low angles, Dutch tilt, settled ending)
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {T} from '../../engine/core/clock';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  deadTree: [[0.15, 0.85, -2.95], [0.6, 0.85, 0.6]],
  workshopTree: [[18.25, 0.85, -1.05], [0.6, 0.85, 0.6]],
  cutawayTree: [[18.45, 0.95, -0.95], [0.85, 0.95, 0.65]],
  enemyTree: [[-17.15, 0.85, -2.6], [0.6, 0.85, 0.6]],
};

export const TAKES: Take[] = [
  {
    name: 's01_hook_low',
    why: 'Low-angle hero open looking up at towering gnarled dead tree as scout creeps in',
    keys: [
      K(R.s01_hook_low, ['soldier_scout', 'prop:deadTree'], 'MS', 18, 2, 46, {push: 1.16, arc: -10, settle: [0.05, 0.25]}),
    ],
  },
  {
    name: 's02_hook_measure',
    why: 'Tight sweeping arc around scout measuring the trunk',
    keys: [
      K(R.s02_hook_measure, ['soldier_scout', 'prop:deadTree'], 'MS', -14, 7, 42, {push: 1.14, arc: 12}),
    ],
  },
  {
    name: 's03_officer_yell',
    why: 'Punchy push-in on angry officer yelling inside sandbag trench',
    keys: [
      K(R.s03_officer_yell, ['soldier_officer', 'soldier_scout'], 'FS', 14, 6, 44, {push: 1.14, arc: -8}),
      K(T('s03_officer_yell', 'đánh'), 'soldier_officer', 'MCU', -10, 4, 40, {move: 'arc', lead: 0.2, dur: 0.7, push: 1.12}),
    ],
  },
  {
    name: 's04_scout_deadpan',
    why: 'Deadpan reaction shot on helmeted scout',
    keys: [
      K(R.s04_scout_deadpan, 'soldier_scout', 'MCU', 12, 4, 40, {push: 1.14, arc: -10}),
    ],
  },
  {
    name: 's05_officer_tree',
    why: 'Reveal shot pulling back to show dead tree looming behind trench sandbags',
    keys: [
      K(R.s05_officer_tree, ['soldier_officer', 'soldier_scout', 'prop:deadTree'], 'FS', -12, 8, 46, {push: 1.12, arc: 10}),
    ],
  },
  {
    name: 's06_nomansland_flat',
    why: 'Sweeping low No-Man\'s-Land shot showing flat open battlefield & ruined city horizon',
    keys: [
      K(R.s06_nomansland_flat, ['soldier_scout', 'prop:deadTree'], 'FS', 20, 5, 48, {push: 1.14, arc: -16}),
      K(T('s06_nomansland_flat', 'thò'), 'soldier_scout', 'MS', -12, 4, 42, {move: 'arc', lead: 0.2, dur: 0.75, push: 1.12}),
    ],
  },
  {
    name: 's07_workshop_idea',
    why: 'Warm workshop interior: artist & sapper by real table, radio & blueprints',
    keys: [
      K(R.s07_workshop_idea, ['soldier_scout', 'prop:workshopTree', 'soldier_sapper'], 'FS', 16, 7, 52, {push: 1.14, arc: -10}),
    ],
  },
  {
    name: 's08_workshop_cast',
    why: 'Push-in on the sculpted fake tree prototype inside workshop',
    keys: [
      K(R.s08_workshop_cast, ['soldier_scout', 'prop:workshopTree'], 'MS', -14, 6, 48, {push: 1.15, arc: 12}),
    ],
  },
  {
    name: 's09_cutaway_split',
    why: '3D Cutaway Exploded View: bark shell slides open revealing riveted steel armor cylinder',
    keys: [
      K(R.s09_cutaway_split, ['soldier_scout', 'prop:cutawayTree'], 'MS', 14, 6, 46, {push: 1.14, arc: -14}),
    ],
  },
  {
    name: 's10_mirror_analogy',
    why: 'Pull-back & arc to include glowing two-way mirror analogy frame',
    keys: [
      K(R.s10_mirror_analogy, ['soldier_scout', 'prop:cutawayTree'], 'FS', -16, 7, 50, {push: 1.14, arc: 14}),
    ],
  },
  {
    name: 's11_night_artillery',
    why: 'Dutch-tilt midnight shot under artillery flashes & glowing brass lantern',
    keys: [
      K(R.s11_night_artillery, ['soldier_sapper', 'prop:deadTree', 'soldier_scout'], 'FS', 18, 6, 46, {push: 1.14, arc: -14, roll: 4.2, roll1: 2.0}),
    ],
  },
  {
    name: 's12_night_hoist',
    why: 'Low-angle midnight push as iron tree is hoisted beside felled stump',
    keys: [
      K(R.s12_night_hoist, ['soldier_sapper', 'prop:deadTree', 'soldier_scout'], 'MS', -14, 4, 44, {push: 1.15, arc: 12, roll: -2.5, roll1: 0}),
    ],
  },
  {
    name: 's13_morning_sentry',
    why: 'Morning enemy trench: helmeted sentry by sandbags & real field cannons',
    keys: [
      K(R.s13_morning_sentry, ['soldier_sentry', 'prop:enemyTree'], 'FS', 16, 8, 46, {push: 1.14, arc: -10}),
    ],
  },
  {
    name: 's14_morning_tree',
    why: 'Push across No-Man\'s-Land onto the identical dead tree stump',
    keys: [
      K(R.s14_morning_tree, ['soldier_sentry', 'prop:enemyTree'], 'MS', -10, 7, 44, {push: 1.16, arc: 10}),
    ],
  },
  {
    name: 's15_sunset_reveal',
    why: 'Golden-hour backlit cutaway reveal of scout perched inside steel tree with radio',
    keys: [
      K(R.s15_sunset_reveal, ['soldier_scout', 'prop:deadTree'], 'MS', 16, 5, 42, {push: 1.15, arc: -14}),
    ],
  },
  {
    name: 's16_sunset_payoff',
    why: 'Final golden-hour payoff: panicking enemy vs smug scout, settling cleanly at the end',
    keys: [
      K(R.s16_sunset_payoff, ['soldier_sentry', 'soldier_scout', 'prop:deadTree'], 'FS', 14, 6, 44, {push: 1.08, arc: -8}),
      K(T('s16_sunset_payoff', 'gọi'), ['soldier_scout', 'prop:deadTree'], 'MS', -6, 5, 42, {move: 'arc', lead: 0.25, dur: 0.75, push: 1.02}),
    ],
  },
];

export const KICKS: Kick[] = [
  {t: T('s09_cutaway_split', 'ống'), a: 0.016, z: 0.05},
  {t: T('s11_night_artillery', 'pháo'), a: 0.022, z: 0.07},
  {t: T('s16_sunset_payoff', 'gọi'), a: 0.018, z: 0.06},
];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [
  {t: T('s11_night_artillery', 'pháo'), a: 0.28},
];
