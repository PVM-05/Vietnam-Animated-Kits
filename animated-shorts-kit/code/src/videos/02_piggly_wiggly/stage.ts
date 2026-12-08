// Staging for 02_piggly_wiggly: Clarence Saunders & the first self-service grocery store (1916).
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

const cl = (x: number, a: number, b: number) => Math.min(b, Math.max(a, x));
const lerp = (a: number, b: number, t: number) => a + (b - a) * cl(t, 0, 1);

export function stage(f: number): Stage {
  const s = shotAt(f);
  const lf = s.lf;
  const P: PersonP[] = [];
  const K: CarP[] = [
    {p: [6.75, 0, 9.45], ry: Math.PI, col: '#2f4f6a'},
    {p: [-6.75, 0, 9.45], ry: Math.PI, col: '#a8443a'},
  ];
  const Mt: MeterP[] = [];

  switch (s.name) {
    case 'hook': {
      // Clarence Saunders proudly presenting the new one-way aisle while a shopper looks amazed
      P.push({
        who: 'goldman',
        p: [-0.45, 0, 1.3],
        ...seq(lf, [
          [0, 'present', 'smug'],
          [W('hook', 'forced'), 'point', 'proud'],
          [W('hook', 'maze'), 'proud', 'grin'],
        ]),
        gaze: 'cam',
      });
      P.push({
        who: 'woman',
        p: [0.55, 0, 0.2],
        basket: true,
        ...seq(lf, [
          [0, 'lookSide', 'surprised'],
          [W('hook', 'maze'), 'shrug', 'worried'],
        ]),
        gaze: [-0.45, 1.2, 1.3],
      });
      break;
    }

    case 'before': {
      // Old-style grocery: clerk behind counter, shoppers waiting in front (clean side-view from inside store, az ~68)
      P.push({
        who: 'youngman',
        p: [-1.75, 0, 0.8],
        ...seq(lf, [
          [0, 'idle', 'neutral'],
          [W('before', 'handed'), 'talk', 'happy'],
          [W('before', 'waited'), 'think', 'tired'],
        ]),
        gaze: [-2.2, 1.1, 2.55],
      });
      P.push({
        who: 'shopper',
        p: [0.55, 0, 1.35],
        ...seq(lf, [
          [0, 'idle', 'tired'],
          [W('before', 'handed'), 'point', 'neutral'],
          [W('before', 'waited'), 'cross', 'tired'],
        ]),
        gaze: [-1.75, 1.2, 0.8],
      });
      P.push({
        who: 'grandma',
        p: [-2.45, 0, 3.45],
        ...seq(lf, [
          [0, 'tired', 'tired'],
          [W('before', 'waited'), 'slump', 'sad'],
        ]),
        gaze: [-2.2, 1.1, 2.55],
      });
      break;
    }

    case 'ripout': {
      // Clarence welcomes shopper with a wooden basket past the turnstile (well clear of turnstile post at z=2.95)
      P.push({
        who: 'goldman',
        p: [-0.6, 0, 1.5],
        ...seq(lf, [
          [0, 'eureka', 'proud'],
          [W('ripout', 'turnstile'), 'present', 'happy'],
          [W('ripout', 'basket'), 'point', 'grin'],
          [W('ripout', 'laughing'), 'lookSide', 'worried'],
        ]),
        gaze: [0.45, 1.0, 1.6],
      });
      P.push({
        who: 'woman',
        p: [0.45, 0, 1.6],
        basket: true,
        ...seq(lf, [
          [0, 'idle', 'surprised'],
          [W('ripout', 'basket'), 'bounce', 'happy'],
        ]),
        gaze: [-0.6, 1.2, 1.5],
      });
      break;
    }

    case 'laugh': {
      // Rival grocers outside on the sidewalk mocking him
      P.push({
        who: 'banker',
        p: [-0.95, 0, 6.6],
        talk: lf >= W('laugh', 'rob') && lf < W('laugh', 'nobody'),
        ...seq(lf, [
          [0, 'point', 'smug'],
          [W('laugh', 'rob'), 'talk', 'grin'],
          [W('laugh', 'nobody'), 'cross', 'smug'],
        ]),
        gaze: [0.85, 1.2, 6.6],
      });
      P.push({
        who: 'shopper2',
        p: [0.85, 0, 6.6],
        talk: lf >= W('laugh', 'nobody'),
        ...seq(lf, [
          [0, 'bounce', 'grin'],
          [W('laugh', 'nobody'), 'point', 'rage'],
        ]),
        gaze: [-0.95, 1.2, 6.6],
      });
      break;
    }

    case 'frozen': {
      // Opening day: shoppers frozen inside aisle on the right, Clarence on the left slightly closer (zero occlusion/door leaf)
      P.push({
        who: 'woman',
        p: [0.2, 0, 0.4],
        basket: true,
        ...seq(lf, [
          [0, 'idle', 'worried'],
          [W('frozen', 'staring'), 'lookSide', 'surprised'],
        ]),
        gaze: [0, 1.2, -5.0],
      });
      P.push({
        who: 'grandma',
        p: [0.9, 0, -0.4],
        basket: true,
        ...seq(lf, [
          [0, 'shrug', 'worried'],
          [W('frozen', 'aisles'), 'think', 'surprised'],
        ]),
        gaze: [0, 1.2, -5.0],
      });
      P.push({
        who: 'goldman',
        p: [-0.65, 0, 1.0],
        ...seq(lf, [
          [0, 'think', 'worried'],
          [W('frozen', 'frozen'), 'slump', 'sad'],
        ]),
        sweat: true,
        gaze: [0.2, 1.1, 0.4],
      });
      break;
    }

    case 'woman': {
      // One woman walks TOWARD camera down the aisle so we see her joyful face & wooden basket!
      const prog = cl(lf / 150, 0, 1);
      const wz = lerp(-3.6, -0.6, prog);
      P.push({
        who: 'woman',
        p: [-0.35, 0, wz],
        basket: true,
        ...seq(lf, [
          [0, 'walk', 'happy'],
          [W('woman', 'jar'), 'present', 'grin'],
          [W('woman', 'biscuits'), 'bounce', 'grin'],
          [W('woman', 'three'), 'cheer', 'grin'],
        ]),
        gaze: 'cam',
      });
      P.push({
        who: 'goldman',
        p: [0.6, 0, -1.8],
        ...seq(lf, [
          [0, 'lookSide', 'surprised'],
          [W('woman', 'biscuits'), 'eureka', 'happy'],
          [W('woman', 'three'), 'cheer', 'grin'],
        ]),
        gaze: [-0.35, 1.1, wz],
      });
      break;
    }

    case 'crowd': {
      // Closing time golden hour: line of happy shoppers with baskets wrapped outside the door
      const line: {who: PersonP['who']; p: V3; act: PersonP['act']; expr: PersonP['expr']}[] = [
        {who: 'woman', p: [-0.4, 0, 6.1], act: 'cheer', expr: 'grin'},
        {who: 'grandma', p: [-1.45, 0, 6.3], act: 'bounce', expr: 'happy'},
        {who: 'shopper', p: [-2.55, 0, 6.45], act: 'talk', expr: 'happy'},
        {who: 'youngwoman', p: [0.7, 0, 6.2], act: 'wave', expr: 'grin'},
        {who: 'man', p: [1.75, 0, 6.35], act: 'idle', expr: 'happy'},
      ];
      for (const c of line) {
        P.push({who: c.who, p: c.p, act: c.act, expr: c.expr, basket: true, gaze: [0, 1.2, 4.1]});
      }
      P.push({
        who: 'goldman',
        p: [2.85, 0, 6.85],
        ...seq(lf, [
          [0, 'proud', 'proud'],
          [W('crowd', 'twelve'), 'cheer', 'grin'],
        ]),
        gaze: 'cam',
      });
      break;
    }

    case 'twist': {
      // Clarence explains the psychology in the golden-lit aisle while woman enjoys her basket
      P.push({
        who: 'goldman',
        p: [-0.45, 0, -0.8],
        talk: true,
        ...seq(lf, [
          [0, 'present', 'smug'],
          [W('twist', 'jar'), 'eureka', 'proud'],
          [W('twist', 'head'), 'wink', 'grin'],
        ]),
        gaze: 'cam',
      });
      P.push({
        who: 'woman',
        p: [0.5, 0, -2.2],
        basket: true,
        ...seq(lf, [
          [0, 'idle', 'happy'],
          [W('twist', 'jar'), 'bounce', 'grin'],
        ]),
        gaze: [-0.45, 1.2, -0.8],
      });
      break;
    }

    case 'karma': {
      // Rivals shocked and humbled on the sidewalk while Clarence stands victorious
      P.push({
        who: 'banker',
        p: [-1.15, 0, 6.6],
        ...seq(lf, [
          [0, 'shrug', 'shock'],
          [W('karma', 'ripped'), 'slump', 'sad'],
        ]),
        sweat: true,
        gaze: [0.95, 1.2, 6.4],
      });
      P.push({
        who: 'shopper2',
        p: [-0.05, 0, 6.8],
        ...seq(lf, [
          [0, 'think', 'worried'],
          [W('karma', 'copied'), 'tired', 'sad'],
        ]),
        gaze: [0.95, 1.2, 6.4],
      });
      P.push({
        who: 'goldman',
        p: [1.15, 0, 6.4],
        ...seq(lf, [
          [0, 'cross', 'smug'],
          [W('karma', 'copied'), 'proud', 'grin'],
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
