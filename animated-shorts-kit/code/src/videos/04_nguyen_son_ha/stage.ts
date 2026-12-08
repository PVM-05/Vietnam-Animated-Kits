// Staging for 04_nguyen_son_ha: Nguyễn Sơn Hà & Resistanco Paint (1917–1920, Hải Phòng)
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
    {p: [6.75, 0, 9.45], ry: Math.PI, col: '#2f6f73'},
    {p: [-6.75, 0, 9.45], ry: Math.PI, col: '#c8432a'},
  ];
  const Mt: MeterP[] = [];

  switch (s.name) {
    case 'hook': {
      // Young Nguyễn Sơn Hà stands bold on the street facing the smug French paint mogul
      P.push({
        who: 'sonha',
        p: [-0.7, 0, 6.6],
        ...seq(lf, [
          [0, 'present', 'proud'],
          [W('hook', 'tuyên'), 'point', 'grin'],
        ]),
        gaze: 'cam',
      });
      P.push({
        who: 'phap',
        p: [0.9, 0, 6.6],
        ...seq(lf, [
          [0, 'cross', 'smug'],
          [W('hook', 'Pháp'), 'shrug', 'smug'],
        ]),
        gaze: [-0.7, 1.2, 6.6],
      });
      break;
    }

    case 'study': {
      // Inside the warm workshop (x = 12): Nguyễn Sơn Hà studying chemistry at night & opening his own shop
      P.push({
        who: 'sonha',
        p: [11.8, 0, 0.25],
        ...seq(lf, [
          [0, 'think', 'neutral'],
          [W('study', 'đọc'), 'lookSide', 'surprised'],
          [W('study', 'nghỉ'), 'eureka', 'proud'],
          [W('study', 'xưởng'), 'present', 'happy'],
        ]),
        gaze: [11.8, 1.0, -1.1],
      });
      break;
    }

    case 'mock': {
      // Two French paint bosses laughing and mocking outside on the street
      P.push({
        who: 'phap',
        p: [-0.95, 0, 6.6],
        talk: lf >= W('mock', 'Việt') && lf < W('mock', 'chưa'),
        ...seq(lf, [
          [0, 'point', 'smug'],
          [W('mock', 'cười'), 'talk', 'grin'],
          [W('mock', 'chưa'), 'cross', 'smug'],
        ]),
        gaze: [0.85, 1.2, 6.6],
      });
      P.push({
        who: 'shopper2',
        p: [0.85, 0, 6.6],
        talk: lf >= W('mock', 'chưa'),
        ...seq(lf, [
          [0, 'bounce', 'grin'],
          [W('mock', 'chưa'), 'point', 'rage'],
        ]),
        gaze: [-0.95, 1.2, 6.6],
      });
      break;
    }

    case 'fail': {
      // Inside workshop: failed early batches, money running out
      P.push({
        who: 'sonha',
        p: [11.8, 0, 0.25],
        sweat: true,
        ...seq(lf, [
          [0, 'tired', 'worried'],
          [W('fail', 'tiền'), 'slump', 'sad'],
        ]),
        gaze: [11.8, 0.9, -1.1],
      });
      break;
    }

    case 'invent': {
      // Inside workshop: breakthrough using Vietnamese tung oil & pine resin -> Resistanco!
      P.push({
        who: 'sonha',
        p: [11.8, 0, 0.25],
        ...seq(lf, [
          [0, 'think', 'neutral'],
          [W('invent', 'trẩu'), 'eureka', 'surprised'],
          [W('invent', 'Resistanco'), 'cheer', 'grin'],
        ]),
        gaze: 'cam',
      });
      break;
    }

    case 'boom': {
      // Golden hour downtown street: thrilled Vietnamese workers & customers admiring Resistanco paint & gleaming cars
      const crowd: {who: PersonP['who']; p: V3; act: PersonP['act']; expr: PersonP['expr']}[] = [
        {who: 'tho_vn', p: [-1.4, 0, 6.35], act: 'cheer', expr: 'grin'},
        {who: 'woman', p: [-0.3, 0, 6.35], act: 'bounce', expr: 'happy'},
        {who: 'mechanic', p: [0.95, 0, 6.35], act: 'wave', expr: 'grin'},
      ];
      for (const c of crowd) {
        P.push({who: c.who, p: c.p, act: c.act, expr: c.expr, gaze: [0.2, 0.7, 5.55]});
      }
      P.push({
        who: 'sonha',
        p: [2.45, 0, 6.8],
        ...seq(lf, [
          [0, 'proud', 'proud'],
          [W('boom', '7000'), 'cheer', 'grin'],
        ]),
        gaze: 'cam',
      });
      break;
    }

    case 'twist': {
      // Golden hour: Nguyễn Sơn Hà explains the secret directly to camera with Vietnamese worker admiring
      P.push({
        who: 'sonha',
        p: [-0.55, 0, 6.5],
        talk: true,
        ...seq(lf, [
          [0, 'present', 'smug'],
          [W('twist', 'quên'), 'eureka', 'proud'],
          [W('twist', 'Việt'), 'wink', 'grin'],
        ]),
        gaze: 'cam',
      });
      P.push({
        who: 'tho_vn',
        p: [0.95, 0, 6.35],
        ...seq(lf, [
          [0, 'idle', 'happy'],
          [W('twist', 'Việt'), 'cheer', 'grin'],
        ]),
        gaze: [-0.55, 1.2, 6.5],
      });
      break;
    }

    case 'karma': {
      // Golden hour finale: humbled French bosses vs triumphant Nguyễn Sơn Hà
      P.push({
        who: 'phap',
        p: [-1.15, 0, 6.6],
        sweat: true,
        ...seq(lf, [
          [0, 'shrug', 'shock'],
          [W('karma', 'lực'), 'slump', 'sad'],
        ]),
        gaze: [1.15, 1.2, 6.4],
      });
      P.push({
        who: 'shopper2',
        p: [-0.05, 0, 6.8],
        ...seq(lf, [
          [0, 'think', 'worried'],
          [W('karma', 'tổ'), 'tired', 'sad'],
        ]),
        gaze: [1.15, 1.2, 6.4],
      });
      P.push({
        who: 'sonha',
        p: [1.15, 0, 6.4],
        ...seq(lf, [
          [0, 'cross', 'smug'],
          [W('karma', 'tổ'), 'proud', 'grin'],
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
    clock: 9 + (f / 30) * 0.18,
    nStoryCars: K.length,
  };
}
