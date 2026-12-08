import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  arch_demo: [[0, 1.8, -1.2], 2.5],
  nature_demo: [[0, 1.3, -0.8], 2.6],
  furn_demo: [[0, 0.9, -0.6], 1.75],
};

export const TAKES: Take[] = [
  {name: 'gen_arch', why: 'showcase BuildingGen, OpeningGen, MarketStallGen, TreeGen', keys: [K(R.gen_arch, 'prop:arch_demo', 'WS', 8, 10, 46)]},
  {name: 'gen_nature', why: 'showcase TerrainGen, WaterGen, SimpleVehicleGen', keys: [K(R.gen_nature, 'prop:nature_demo', 'WS', -10, 12, 46)]},
  {name: 'gen_furn', why: 'showcase all 6 FurnitureGen kinds', keys: [K(R.gen_furn, 'prop:furn_demo', 'FS', 6, 8, 44)]},
];

export const KICKS: Kick[] = [];
export const WHIPS: Whip[] = [];
export const FLASHES: Flash[] = [];
