import {stationSolids} from '../../engine/kits/station/station';
type Box = [number, number, number, number, number, number, string];
export const SOLIDS: Box[] = [...stationSolids()];
export const LOGIC_SOLIDS: Box[] = [...stationSolids()];
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [];
