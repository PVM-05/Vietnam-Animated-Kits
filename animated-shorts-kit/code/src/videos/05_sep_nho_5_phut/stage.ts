// Staging for 05_sep_nho_5_phut (Vietnamese office satire with sep, hung, lan_anh)
import {TOTAL, shotAt, W} from '../../engine/core/clock';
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
      // 5 PM: Hùng ready to leave, Sếp Hoàng smiling smugly "nhờ chút 5 phút thôi!"
      P.push({
        who: 'hung',
        p: [11.45, 0, -0.3],
        ...seq(lf, [
          [0, 'idle', 'happy'],
          [W('hook', 'Sếp'), 'lookSide', 'surprised'],
        ]),
        gaze: [12.4, 1.2, -0.25],
      });
      P.push({
        who: 'sep',
        p: [12.4, 0, -0.25],
        talk: lf >= W('hook', 'Hùng'),
        ...seq(lf, [
          [0, 'present', 'smug'],
          [W('hook', 'Hùng'), 'point', 'grin'],
        ]),
        gaze: [11.45, 1.2, -0.3],
      });
      break;
    }

    case 'five': {
      // Hùng nods cheerfully while Lan Anh waves goodbye heading home
      P.push({
        who: 'hung',
        p: [11.45, 0, -0.3],
        ...seq(lf, [
          [0, 'bounce', 'happy'],
          [W('five', 'về'), 'cheer', 'grin'],
        ]),
        gaze: 'cam',
      });
      P.push({
        who: 'lan_anh',
        p: [12.4, 0, -0.15],
        ...seq(lf, [
          [0, 'wave', 'happy'],
          [W('five', 'tầm'), 'bounce', 'grin'],
        ]),
        gaze: [11.45, 1.2, -0.3],
      });
      break;
    }

    case 'esc1': {
      // Minute 15: Sếp asks to change the background color
      P.push({
        who: 'hung',
        p: [11.45, 0, -0.3],
        sweat: true,
        ...seq(lf, [
          [0, 'think', 'worried'],
          [W('esc1', 'sang'), 'shrug', 'surprised'],
        ]),
        gaze: [12.4, 1.2, -0.25],
      });
      P.push({
        who: 'sep',
        p: [12.4, 0, -0.25],
        talk: true,
        ...seq(lf, [
          [0, 'point', 'smug'],
          [W('esc1', 'sang'), 'present', 'grin'],
        ]),
        gaze: [11.45, 1.2, -0.3],
      });
      break;
    }

    case 'esc2': {
      // Minute 45: Sếp asks for 3 more versions!
      P.push({
        who: 'hung',
        p: [11.45, 0, -0.3],
        sweat: true,
        ...seq(lf, [
          [0, 'tired', 'shock'],
          [W('esc2', 'ba'), 'slump', 'sad'],
        ]),
        gaze: [12.4, 1.2, -0.25],
      });
      P.push({
        who: 'sep',
        p: [12.4, 0, -0.25],
        talk: true,
        ...seq(lf, [
          [0, 'eureka', 'proud'],
          [W('esc2', 'chọn'), 'wink', 'grin'],
        ]),
        gaze: [11.45, 1.2, -0.3],
      });
      break;
    }

    case 'night': {
      // 9 PM overtime night mood: Hùng alone, exhausted with iced coffee
      P.push({
        who: 'hung',
        p: [11.8, 0, -0.25],
        sweat: true,
        ...seq(lf, [
          [0, 'tired', 'tired'],
          [W('night', 'gấu'), 'slump', 'sad'],
        ]),
        gaze: 'cam',
      });
      break;
    }

    case 'punch': {
      // Punchline: Sếp smugly picks the very first 5 PM version -> Hùng snaps in shock/rage!
      P.push({
        who: 'sep',
        p: [12.4, 0, -0.25],
        talk: true,
        ...seq(lf, [
          [0, 'proud', 'smug'],
          [W('punch', 'tự'), 'wink', 'grin'],
        ]),
        gaze: [11.45, 1.2, -0.3],
      });
      P.push({
        who: 'hung',
        p: [11.45, 0, -0.3],
        sweat: true,
        ...seq(lf, [
          [0, 'idle', 'shock'],
          [W('punch', '5'), 'shrug', 'rage'],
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
    clock: 5 + (f / 30) * 0.12,
    nStoryCars: K.length,
  };
}
