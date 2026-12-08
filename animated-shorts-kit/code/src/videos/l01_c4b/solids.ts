import {officeSolids} from '../../engine/kits/office/office';
type Box = [number, number, number, number, number, number, string];
export const SOLIDS: Box[] = [...officeSolids()];
export const LOGIC_SOLIDS: Box[] = [...officeSolids()];
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [];
