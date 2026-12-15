// 16-shot cinematic staging for 07_fake_tree_benchmark using WW1 helmeted military cast
import {TOTAL, shotAt, W, cl} from '../../engine/core/clock';
import {autoGaze} from '../../engine/core/staging';
import {PersonP, seq} from '../../engine/chars/rig';
import type {CarP, MeterP, Things} from '../../engine/kits/downtown/street';
import type {CartP} from '../../engine/kits/grocery/store';
import type {TaggedEntity} from '../../engine/check/beats_types';

type Shot = ReturnType<typeof shotAt>;
export {TOTAL, shotAt};
export type Stage = {
  shot: Shot;
  tags: TaggedEntity[];
  location: string;
  people: PersonP[];
  carts: CartP[];
  extra: string[];
  cars: CarP[];
  meters: MeterP[];
  things: Things;
  clock: number;
  nStoryCars: number;
};

const lerp = (a: number, b: number, t: number) => a + (b - a) * cl(t, 0, 1);

const LOCATIONS: Record<string, string> = {
  s01_hook_low: 'nomansland-tree',
  s02_hook_measure: 'nomansland-tree',
  s03_officer_yell: 'allied-trench',
  s04_scout_deadpan: 'allied-trench',
  s05_officer_tree: 'allied-trench',
  s06_nomansland_flat: 'nomansland-wide',
  s07_workshop_idea: 'military-workshop',
  s08_workshop_cast: 'military-workshop',
  s09_cutaway_split: 'cutaway-workshop',
  s10_mirror_analogy: 'cutaway-workshop',
  s11_night_artillery: 'midnight-nomansland',
  s12_night_hoist: 'midnight-nomansland',
  s13_morning_sentry: 'enemy-trench',
  s14_morning_tree: 'enemy-trench',
  s15_sunset_reveal: 'sunset-observation-tree',
  s16_sunset_payoff: 'sunset-observation-tree',
};

function stageForShot(f: number, s: Shot, lf = s.lf): Stage {
  const P: PersonP[] = [];
  const tags: TaggedEntity[] = [];

  switch (s.name) {
    case 's01_hook_low': {
      const px = lerp(-1.45, -0.82, cl(lf / 55, 0, 1));
      P.push({
        who: 'soldier_scout',
        p: [px, 0, -2.05],
        ...seq(lf, [
          [0, 'walk', 'worried'],
          [W('s01_hook_low', 'chiến'), 'lookSide', 'neutral'],
        ]),
        gaze: [0.15, 1.4, -2.95],
      });
      tags.push({tag: 'dead_tree', p: [0.15, 1.35, -2.95], half: [0.55, 1.35, 0.55]});
      break;
    }

    case 's02_hook_measure': {
      const px = lerp(-0.82, -0.58, cl(lf / 65, 0, 1));
      P.push({
        who: 'soldier_scout',
        p: [px, 0, -2.15],
        ...seq(lf, [
          [0, 'think', 'neutral'],
          [W('s02_hook_measure', 'gốc'), 'point', 'surprised'],
        ]),
        gaze: [0.15, 1.3, -2.95],
      });
      tags.push({tag: 'dead_tree', p: [0.15, 1.35, -2.95], half: [0.55, 1.35, 0.55]});
      break;
    }

    case 's03_officer_yell': {
      P.push({
        who: 'soldier_officer',
        p: [-0.72, 0, 1.45],
        talk: true,
        ...seq(lf, [
          [0, 'point', 'rage'],
          [W('s03_officer_yell', 'đánh'), 'shrug', 'angry'],
          [W('s03_officer_yell', 'mộc'), 'cross', 'smug'],
        ]),
        gaze: [0.75, 1.2, 1.45],
      });
      P.push({
        who: 'soldier_scout',
        p: [0.75, 0, 1.45],
        ...seq(lf, [
          [0, 'idle', 'neutral'],
          [W('s03_officer_yell', 'mộc'), 'present', 'smug'],
        ]),
        gaze: [-0.72, 1.2, 1.45],
      });
      break;
    }

    case 's04_scout_deadpan': {
      P.push({
        who: 'soldier_scout',
        p: [0.75, 0, 1.45],
        ...seq(lf, [
          [0, 'present', 'smug'],
          [W('s04_scout_deadpan', 'biết'), 'eureka', 'proud'],
        ]),
        gaze: 'cam',
      });
      P.push({
        who: 'soldier_officer',
        p: [-0.72, 0, 1.45],
        ...seq(lf, [
          [0, 'cross', 'smug'],
          [W('s04_scout_deadpan', 'cây'), 'lookSide', 'worried'],
        ]),
        gaze: [0.75, 1.2, 1.45],
      });
      break;
    }

    case 's05_officer_tree': {
      P.push({
        who: 'soldier_officer',
        p: [-0.72, 0, 1.45],
        ...seq(lf, [
          [0, 'think', 'worried'],
          [W('s05_officer_tree', 'phòng'), 'shrug', 'surprised'],
        ]),
        gaze: [0.15, 1.4, -2.95],
      });
      P.push({
        who: 'soldier_scout',
        p: [0.75, 0, 1.45],
        ...seq(lf, [
          [0, 'point', 'proud'],
          [W('s05_officer_tree', 'phòng'), 'cheer', 'grin'],
        ]),
        gaze: [0.15, 1.4, -2.95],
      });
      tags.push({tag: 'dead_tree', p: [0.15, 1.35, -2.95], half: [0.55, 1.35, 0.55]});
      break;
    }

    case 's06_nomansland_flat': {
      const px = lerp(-1.2, -0.65, cl(lf / 140, 0, 1));
      P.push({
        who: 'soldier_scout',
        p: [px, 0, -1.95],
        sweat: true,
        ...seq(lf, [
          [0, 'lookSide', 'worried'],
          [W('s06_nomansland_flat', 'nấp'), 'shrug', 'sad'],
          [W('s06_nomansland_flat', 'thò'), 'tired', 'shock'],
          [W('s06_nomansland_flat', 'đạn'), 'slump', 'worried'],
        ]),
        gaze: [0.15, 1.2, -5.0],
      });
      tags.push({tag: 'dead_tree', p: [0.15, 1.35, -2.95], half: [0.55, 1.35, 0.55]});
      break;
    }

    case 's07_workshop_idea': {
      P.push({
        who: 'soldier_scout',
        p: [17.0, 0, -0.35],
        ...seq(lf, [
          [0, 'think', 'neutral'],
          [W('s07_workshop_idea', 'nảy'), 'eureka', 'surprised'],
        ]),
        gaze: [18.25, 1.35, -1.05],
      });
      P.push({
        who: 'soldier_sapper',
        p: [19.2, 0, -0.55],
        ...seq(lf, [
          [0, 'idle', 'neutral'],
          [W('s07_workshop_idea', 'điên'), 'lookSide', 'happy'],
        ]),
        gaze: [17.0, 1.2, -0.35],
      });
      tags.push({tag: 'fake_tree', p: [18.25, 1.35, -1.05], half: [0.55, 1.35, 0.55]});
      break;
    }

    case 's08_workshop_cast': {
      P.push({
        who: 'soldier_scout',
        p: [17.0, 0, -0.35],
        ...seq(lf, [
          [0, 'present', 'proud'],
          [W('s08_workshop_cast', 'giống'), 'point', 'grin'],
        ]),
        gaze: [18.25, 1.35, -1.05],
      });
      P.push({
        who: 'soldier_sapper',
        p: [19.2, 0, -0.55],
        ...seq(lf, [
          [0, 'point', 'happy'],
          [W('s08_workshop_cast', 'vết'), 'cheer', 'grin'],
        ]),
        gaze: [18.25, 1.35, -1.05],
      });
      tags.push({tag: 'fake_tree', p: [18.25, 1.35, -1.05], half: [0.55, 1.35, 0.55]});
      break;
    }

    case 's09_cutaway_split': {
      P.push({
        who: 'soldier_scout',
        p: [16.95, 0, -0.25],
        talk: true,
        ...seq(lf, [
          [0, 'present', 'proud'],
          [W('s09_cutaway_split', 'rỗng'), 'point', 'happy'],
          [W('s09_cutaway_split', 'ống'), 'eureka', 'grin'],
        ]),
        gaze: [18.25, 1.35, -1.05],
      });
      tags.push({tag: 'steel_tube', p: [18.25, 1.35, -1.05], half: [0.45, 1.3, 0.45]});
      break;
    }

    case 's10_mirror_analogy': {
      P.push({
        who: 'soldier_scout',
        p: [17.0, 0, -0.2],
        talk: true,
        ...seq(lf, [
          [0, 'present', 'smug'],
          [W('s10_mirror_analogy', 'gương'), 'point', 'proud'],
          [W('s10_mirror_analogy', 'bước'), 'lookSide', 'happy'],
          [W('s10_mirror_analogy', 'chẳng'), 'wink', 'grin'],
        ]),
        gaze: 'cam',
      });
      tags.push({tag: 'steel_tube', p: [18.25, 1.35, -1.05], half: [0.45, 1.3, 0.45]});
      break;
    }

    case 's11_night_artillery': {
      const mx = lerp(-1.35, -0.78, cl(lf / 140, 0, 1));
      P.push({
        who: 'soldier_sapper',
        p: [mx, 0, -2.05],
        sweat: true,
        ...seq(lf, [
          [0, 'walk', 'worried'],
          [W('s11_night_artillery', 'pháo'), 'tired', 'shock'],
          [W('s11_night_artillery', 'đốn'), 'point', 'rage'],
        ]),
        gaze: [0.15, 1.2, -2.95],
      });
      P.push({
        who: 'soldier_scout',
        p: [1.05, 0, -2.05],
        ...seq(lf, [
          [0, 'lookSide', 'worried'],
          [W('s11_night_artillery', 'cưa'), 'point', 'neutral'],
        ]),
        gaze: [0.15, 1.2, -2.95],
      });
      tags.push({tag: 'fake_tree', p: [0.15, 1.35, -2.95], half: [0.55, 1.35, 0.55]});
      break;
    }

    case 's12_night_hoist': {
      const mx = lerp(-0.78, -0.55, cl(lf / 110, 0, 1));
      P.push({
        who: 'soldier_sapper',
        p: [mx, 0, -2.05],
        sweat: true,
        ...seq(lf, [
          [0, 'present', 'worried'],
          [W('s12_night_hoist', 'đúng'), 'bounce', 'happy'],
          [W('s12_night_hoist', 'hửng'), 'cheer', 'proud'],
        ]),
        gaze: [0.15, 1.3, -2.95],
      });
      P.push({
        who: 'soldier_scout',
        p: [1.05, 0, -2.05],
        ...seq(lf, [
          [0, 'eureka', 'proud'],
          [W('s12_night_hoist', 'trước'), 'present', 'grin'],
        ]),
        gaze: [0.15, 1.3, -2.95],
      });
      tags.push({tag: 'fake_tree', p: [0.15, 1.35, -2.95], half: [0.55, 1.35, 0.55]});
      break;
    }

    case 's13_morning_sentry': {
      P.push({
        who: 'soldier_sentry',
        p: [-18.35, 0, -0.35],
        ...seq(lf, [
          [0, 'lookSide', 'neutral'],
          [W('s13_morning_sentry', 'ống'), 'think', 'smug'],
        ]),
        gaze: [-17.15, 1.3, -2.6],
      });
      tags.push({tag: 'dead_tree', p: [-17.15, 1.25, -2.6], half: [0.55, 1.25, 0.55]});
      break;
    }

    case 's14_morning_tree': {
      P.push({
        who: 'soldier_sentry',
        p: [-18.35, 0, -0.35],
        ...seq(lf, [
          [0, 'think', 'smug'],
          [W('s14_morning_tree', 'khô'), 'shrug', 'smug'],
        ]),
        gaze: [-17.15, 1.3, -2.6],
      });
      tags.push({tag: 'dead_tree', p: [-17.15, 1.25, -2.6], half: [0.55, 1.25, 0.55]});
      break;
    }

    case 's15_sunset_reveal': {
      P.push({
        who: 'soldier_scout',
        p: [0.15, 0, -2.15],
        ...seq(lf, [
          [0, 'present', 'smug'],
          [W('s15_sunset_reveal', 'ngồi'), 'eureka', 'proud'],
          [W('s15_sunset_reveal', 'đếm'), 'point', 'grin'],
          [W('s15_sunset_reveal', 'khe'), 'wink', 'smug'],
        ]),
        gaze: 'cam',
      });
      tags.push({tag: 'fake_tree', p: [0.15, 1.35, -2.95], half: [0.6, 1.35, 0.6]});
      break;
    }

    case 's16_sunset_payoff': {
      P.push({
        who: 'soldier_sentry',
        p: [-1.25, 0, -1.95],
        sweat: true,
        ...seq(lf, [
          [0, 'shrug', 'shock'],
          [W('s16_sunset_payoff', 'địch'), 'slump', 'rage'],
          [W('s16_sunset_payoff', 'gọi'), 'tired', 'shock'],
        ]),
        gaze: [0.15, 1.4, -2.15],
      });
      P.push({
        who: 'soldier_scout',
        p: [0.15, 0, -2.15],
        ...seq(lf, [
          [0, 'wink', 'smug'],
          [W('s16_sunset_payoff', 'cây'), 'proud', 'grin'],
          [W('s16_sunset_payoff', 'gọi'), 'cheer', 'grin'],
        ]),
        gaze: 'cam',
      });
      tags.push({tag: 'fake_tree', p: [0.15, 1.35, -2.95], half: [0.6, 1.35, 0.6]});
      break;
    }
  }

  autoGaze(P, []);
  return {
    shot: s,
    tags,
    location: LOCATIONS[s.name] ?? 'nomansland-tree',
    people: P,
    carts: [],
    extra: [],
    cars: [],
    meters: [],
    things: {},
    clock: 9 + (f / 30) * 0.14,
    nStoryCars: 0,
  };
}

export function stage(f: number): Stage {
  return stageForShot(f, shotAt(f));
}

export function stageForDissolve(lastFrame: number, elapsedFrames: number): Stage {
  const shot = shotAt(lastFrame);
  return stageForShot(lastFrame + elapsedFrames, shot, shot.lf + elapsedFrames);
}
