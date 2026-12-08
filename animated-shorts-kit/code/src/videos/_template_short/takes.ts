// Camera takes for _template_short ("kể gì chiếu nấy": frames props/crowds/locations, not constant MCU)
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  convoy: [[0, 0.9, -1.0], 2.2],
  trophy_chart: [[0.3, 1.4, 0], 1.6],
  plaza_crowd: [[0, 0.9, -0.5], 1.7],
};

export const TAKES: Take[] = [
  {
    name: 'street',
    why: 'wide shot on moving traffic convoy',
    keys: [K(R.street, 'prop:convoy', 'WS', 14, 12, 46, {push: 1.06})],
  },
  {
    name: 'office',
    why: 'full shot of pvm_host and lan_anh working in office',
    keys: [K(R.office, ['pvm_host', 'lan_anh'], 'FS', -10, 6, 44, {push: 1.06})],
  },
  {
    name: 'studio',
    why: 'medium shot straight onto 3D comparison columns',
    keys: [K(R.studio, 'prop:trophy_chart', 'MS', 6, 8, 42, {push: 1.05})],
  },
  {
    name: 'plaza',
    why: 'wide shot showing full crowd celebrating with hosts',
    keys: [K(R.plaza, 'prop:plaza_crowd', 'WS', -12, 10, 48, {push: 1.06})],
  },
  {
    name: 'outro',
    why: 'medium close-up on pvm_host addressing audience with signature sign-off',
    keys: [K(R.outro, 'pvm_host', 'MCU', 6, 4, 40, {push: 1.08})],
  },
];

export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
