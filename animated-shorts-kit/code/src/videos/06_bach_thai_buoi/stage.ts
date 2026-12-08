// Staging for 06_bach_thai_buoi: Bạch Thái Bưởi — Chúa Sông Bắc Kỳ (1909–1919)
import {TOTAL, shotAt, W, type V3} from '../../engine/core/clock';
import {autoGaze} from '../../engine/core/staging';
import {PersonP, seq} from '../../engine/chars/rig';
import type {CarP, MeterP, Things} from '../../engine/kits/downtown/street';
import type {CartP} from '../../engine/kits/grocery/store';

export {TOTAL, shotAt};
export type Stage = {
  people: PersonP[];
  carts: CartP[];
  extra: string[];
  cars: CarP[];
  meters: MeterP[];
  things: Things;
  clock: number;
  nStoryCars: number;
};

export function stage(f: number): Stage {
  const s = shotAt(f);
  const lf = s.lf;
  const P: PersonP[] = [];
  const K: CarP[] = [
    {p: [6.75, 0, 9.45], ry: Math.PI, col: '#2c3c54'},
    {p: [-6.75, 0, 9.45], ry: Math.PI, col: '#a8443a'},
  ];
  const Mt: MeterP[] = [];

  switch (s.name) {
    case 'hook': {
      P.push({
        who: 'buoi',
        p: [-0.75, 0, 6.65],
        ...seq(lf, [
          [0, 'proud', 'smug'],
          [W('hook', 'mua'), 'point', 'grin'],
        ]),
        gaze: 'cam',
      });
      P.push({
        who: 'phap',
        p: [0.95, 0, 6.65],
        ...seq(lf, [
          [0, 'cross', 'smug'],
          [W('hook', 'mua'), 'shrug', 'shock'],
        ]),
        gaze: [-0.75, 1.2, 6.65],
      });
      break;
    }

    case 'start': {
      P.push({
        who: 'buoi',
        p: [-0.8, 0, 6.55],
        ...seq(lf, [
          [0, 'present', 'happy'],
          [W('start', 'liên'), 'lookSide', 'worried'],
        ]),
        gaze: [0.85, 1.2, 6.55],
      });
      P.push({
        who: 'phap',
        p: [0.85, 0, 6.55],
        ...seq(lf, [
          [0, 'cross', 'smug'],
          [W('start', 'bức'), 'point', 'rage'],
        ]),
        gaze: [-0.8, 1.2, 6.55],
      });
      break;
    }

    case 'war': {
      P.push({
        who: 'phap',
        p: [-0.95, 0, 6.6],
        talk: true,
        ...seq(lf, [
          [0, 'present', 'grin'],
          [W('war', 'quà'), 'point', 'smug'],
        ]),
        gaze: [0.9, 1.2, 6.6],
      });
      P.push({
        who: 'shopper2',
        p: [0.9, 0, 6.6],
        talk: true,
        ...seq(lf, [
          [0, 'bounce', 'grin'],
          [W('war', 'cướp'), 'cheer', 'smug'],
        ]),
        gaze: [-0.95, 1.2, 6.6],
      });
      break;
    }

    case 'turn': {
      P.push({
        who: 'buoi',
        p: [0.1, 0, 6.6],
        talk: true,
        ...seq(lf, [
          [0, 'eureka', 'proud'],
          [W('turn', 'Trưng'), 'present', 'happy'],
          [W('turn', 'Người'), 'cheer', 'grin'],
        ]),
        gaze: 'cam',
      });
      break;
    }

    case 'win': {
      const passengers: {who: PersonP['who']; p: V3; act: PersonP['act']; expr: PersonP['expr']}[] = [
        {who: 'co_lan', p: [-1.45, 0, 6.4], act: 'cheer', expr: 'grin'},
        {who: 'tho_vn', p: [-0.3, 0, 6.45], act: 'wave', expr: 'happy'},
        {who: 'bac_tu', p: [0.95, 0, 6.4], act: 'bounce', expr: 'grin'},
      ];
      for (const c of passengers) {
        P.push({who: c.who, p: c.p, act: c.act, expr: c.expr, gaze: [3.15, 1.2, 6.8]});
      }
      P.push({
        who: 'buoi',
        p: [3.15, 0, 6.8],
        ...seq(lf, [
          [0, 'proud', 'proud'],
          [W('win', 'phá'), 'cheer', 'grin'],
        ]),
        gaze: 'cam',
      });
      break;
    }

    case 'karma': {
      P.push({
        who: 'phap',
        p: [-1.15, 0, 6.65],
        sweat: true,
        ...seq(lf, [
          [0, 'shrug', 'shock'],
          [W('karma', 'Bình'), 'slump', 'sad'],
        ]),
        gaze: [1.15, 1.2, 6.45],
      });
      P.push({
        who: 'shopper2',
        p: [-0.05, 0, 6.8],
        ...seq(lf, [
          [0, 'think', 'worried'],
          [W('karma', 'Chúa'), 'tired', 'sad'],
        ]),
        gaze: [1.15, 1.2, 6.45],
      });
      P.push({
        who: 'buoi',
        p: [1.15, 0, 6.45],
        ...seq(lf, [
          [0, 'present', 'proud'],
          [W('karma', 'Chúa'), 'cheer', 'grin'],
        ]),
        gaze: 'cam',
      });
      break;
    }
  }

  autoGaze(P, Mt);
  return {
    people: P,
    carts: [],
    extra: [],
    cars: K,
    meters: Mt,
    things: {},
    clock: 8 + (f / 30) * 0.16,
    nStoryCars: K.length,
  };
}
