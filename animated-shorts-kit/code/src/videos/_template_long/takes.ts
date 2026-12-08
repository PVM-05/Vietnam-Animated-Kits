// Camera takes for _template_long (designed natively for 16:9 horizontal framing)
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  convoy: [[0, 1.0, -1.0], 1.95],
  route_map: [[0.1, 1.4, -0.2], 1.15],
  supply_stack: [[0.1, 1.2, -0.3], 1.6],
  queue_line: [[-0.5, 0.9, -0.4], 1.45],
};

export const TAKES: Take[] = [
  {
    name: 'avenue',
    why: '16:9 wide establishing shot across stalled avenue',
    keys: [K(R.avenue, 'prop:convoy', 'WS', 16, 10, 44, {push: 1.05})],
  },
  {
    name: 'map_room',
    why: '16:9 medium shot of 3D route map and host',
    keys: [K(R.map_room, 'prop:route_map', 'MS', -6, 6, 42, {push: 1.05})],
  },
  {
    name: 'warehouse',
    why: '16:9 full shot on shrinking supply stack between two distinct characters',
    keys: [K(R.warehouse, 'prop:supply_stack', 'FS', 8, 6, 44, {push: 1.06})],
  },
  {
    name: 'station_yard',
    why: '16:9 wide shot along the full queue of 14 people',
    keys: [K(R.station_yard, 'prop:queue_line', 'WS', -14, 10, 46, {push: 1.05})],
  },
  {
    name: 'hook_next',
    why: '16:9 medium shot moving to medium close-up on pvm_host for chapter cliffhanger',
    keys: [
      K(R.hook_next, 'pvm_host', 'FS', 8, 6, 42, {push: 1.03}),
      K(R.hook_next + 1.6, 'pvm_host', 'MS', -6, 5, 40, {move: 'arc', dur: 0.7, push: 1.04}),
    ],
  },
];

export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
